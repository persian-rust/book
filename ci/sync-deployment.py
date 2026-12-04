"""Synchronize mdBook output while retaining destination-managed files."""

import argparse
import filecmp
import json
from pathlib import Path
import re
import shutil
import subprocess


MANIFEST = ".mdbook-generated.json"
ASSET_DIRS = {"FontAwesome", "css", "fonts", "img", "theme"}
LEGACY_ASSETS = {
    "404.html", "ayu-highlight.css", "book.js", "clipboard.min.js",
    "elasticlunr.min.js", "favicon.png", "favicon.svg", "ferris.css",
    "ferris.js", "foreword.html", "highlight.css", "highlight.js",
    "index.html", "mark.min.js", "print.html", "searcher.js",
    "searchindex.js", "searchindex.json", "title-page.html",
    "toc.html", "toc.js", "tomorrow-night.css",
}


def generated_path(relative):
    return (
        relative.parts
        and not any(part.startswith(".") for part in relative.parts)
        and relative.parts[0] != "CNAME"
    )


def legacy_path(relative, generated):
    if not generated_path(relative):
        return False
    if len(relative.parts) > 1:
        return relative.parts[0] in ASSET_DIRS and relative in generated
    return relative.name in LEGACY_ASSETS or re.fullmatch(
        r"(?:ch[0-9]{2}-[0-9]{2}-.+|appendix-[0-9]{2}(?:-.+)?)\.html",
        relative.name,
    ) is not None


def filesystem_path(root, relative):
    path = root
    for part in relative.parts:
        path /= part
        if path.is_symlink():
            raise ValueError(f"Refusing to traverse a symlink: {path}")
    return path


def synchronize(source, destination):
    if source == destination or source in destination.parents or destination in source.parents:
        raise ValueError("Build and destination directories must be separate")
    for required in ("index.html", "print.html"):
        if not (source / required).is_file() or not (source / required).stat().st_size:
            raise ValueError(f"Missing generated page: {required}")
    if filesystem_path(destination, Path("CNAME")).read_text().strip() != "rustbook.drunkleen.com":
        raise ValueError("Production CNAME is missing or unexpected")
    if not filesystem_path(destination, Path(".nojekyll")).is_file():
        raise ValueError("Production .nojekyll is missing")

    generated = set()
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        if not generated_path(relative):
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in build: {path}")
        if path.is_file():
            generated.add(relative)

    manifest = filesystem_path(destination, Path(MANIFEST))
    if manifest.exists():
        entries = json.loads(manifest.read_text())
        if not isinstance(entries, list) or not all(isinstance(item, str) for item in entries):
            raise ValueError("Invalid generated-file manifest")
        owned = {Path(item) for item in entries}
        if any(path.is_absolute() or not generated_path(path) for path in owned):
            raise ValueError("Unsafe path in generated-file manifest")
    else:
        tracked = subprocess.check_output(
            ["git", "-C", destination, "ls-files", "-z"], text=True
        ).split("\0")
        owned = {Path(item) for item in tracked if item and legacy_path(Path(item), generated)}

    updates = []
    removals = []
    for relative in sorted(generated):
        target = filesystem_path(destination, relative)
        if target.exists() and (relative not in owned or not target.is_file()):
            raise ValueError(f"Build output conflicts with destination-managed path: {relative}")
        if not target.exists() or not filecmp.cmp(source / relative, target, shallow=False):
            updates.append(relative)
    for relative in sorted(owned - generated):
        target = filesystem_path(destination, relative)
        if target.exists():
            if not target.is_file():
                raise ValueError(f"Expected a generated file at: {relative}")
            removals.append(relative)

    if not updates and not removals:
        return
    for relative in removals:
        (destination / relative).unlink()
    for relative in updates:
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / relative, target)
    manifest.write_text(json.dumps(sorted(path.as_posix() for path in generated), indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    synchronize(args.source.resolve(), args.destination.resolve())
