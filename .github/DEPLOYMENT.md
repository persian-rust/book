# Persian Rust Book deployment

Source: `persian-rust/book` on `main`. Output: the root of
`persian-rust/persian-book` on `master`. Production:
<https://rustbook.drunkleen.com>.

## One-time setup

1. In the destination repository, verify **Settings → Pages** publishes from
   **Deploy from a branch → master → / (root)**, with the existing custom
   domain `rustbook.drunkleen.com`. This workflow does not change Pages
   settings. If the site uses a different publishing arrangement, verify it
   handles pushes to `master` before enabling deployment.
2. Create a fine-grained PAT owned by an account authorized to publish to the
   destination. Set resource owner to `persian-rust`, select only
   `persian-book`, and grant **Contents: Read and write**. The account must
   be eligible to trigger the destination's Pages build and have permission
   to push to `master` under existing rules. Complete any organization
   token approval. Rotate the token before it expires.
3. In the source repository, create an Actions environment named
   `production` and add the token as its environment secret
   `BOOK_DEPLOY_TOKEN`. Restrict the environment to the default branch.
   Use required reviewers only if deployments should require approval on
   every run.
4. After authorization for the initial publication, set the source
   repository Actions variable `BOOK_DEPLOY_ENABLED` to `true`. Setting
   it to any other value pauses publication while leaving builds available.

## Run and verify

After a successful push-triggered CI run on `main`, the workflow checks out
that exact SHA and builds with Rust 1.99, mdBook 0.4.45 and the source
commit's `mdbook-trpl` preprocessors using their checked-in lockfile. The
write token is available only in the publishing job. Older source SHAs
cannot be published once `main` advances. Destination pushes are serialized
and use normal fast-forward updates.

For a manual preview, select **Actions → Deploy Persian Rust Book → Run
workflow**, choose `main`, enter its full SHA with a successful push CI run,
and leave `publish` unchecked. Approve an initial publish separately and
dispatch again with `publish` checked. The same validation and stale-SHA
checks apply to both automatic and manual runs.

Check the destination commit message for the source SHA, wait for the
destination's Pages deployment, and verify the corresponding content on
the production URL. A no-change run creates no destination commit.

The deployment keeps a manifest of generated files and deletes omitted
files that it previously managed. On the first run, it recognizes the older
root chapter pages and known mdBook filenames, and adopts matching build
files in existing mdBook asset directories. Other unmatched destination
files are kept and conflicts with unmanaged paths fail publication. Review
the first-run changes for obsolete assets in existing directories, since
files with no matching build path there are preserved conservatively.
GitHub metadata, dotfiles, `CNAME`, and `.nojekyll` are never synchronized.
