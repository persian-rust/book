# Persian Rust Book synchronization checkpoint

English source: local main at 5c23042f85595490ad9f7412c4c6f57fe0b330d5.
Historical comparison base: 3e9dc46aa563ca0c53ec826c41b05f10c5915925.
Rust edition: 2024. The text assumes Rust 1.99.1 or later. The Persian toolchain
pin was explicitly authorized and now matches the English pin, 1.99.
The live upstream tip remains unverified.

| Scope | Full semantic comparison | Content updates | Persian language review | Technical validation |
| --- | --- | --- | --- | --- |
| Chapter 1 | Complete across all four pages | Synchronized and proofread | Complete | Static and Linux example smoke tests passed. Full rendering and platform-specific validation blocked. |
| Chapter 2 | Complete, all sections | Prose synchronized, missing anchors and comments restored, and listing dependency and diagnostic snapshots aligned | Complete | 36 fenced blocks, six listing metadata entries, 19 link definitions and include targets checked. Dependency-free input example passed on Linux with installed stable. Full guessing-game run blocked by dependency cache. |
| Chapter 3 | Complete, all six pages | Synchronized §§3.2–3.5 and refreshed the statement/expression diagnostic | Complete | Static fences, includes, listing numbers and references passed. Four additional intended compile failures, three runnable samples and an array bounds panic verified. mdBook render blocked. |
| Chapter 4 | Complete, all four pages | Synchronized the rest of §4.1, §4.2 and §4.3. Refreshed six compiler diagnostics and repaired outbound anchors. | Complete | 53 fences, nine numbered listings, seven images, includes, and local references verified. Six runnable and six compile-fail examples verified with stable. mdBook render blocked. |
| Chapter 5 | Complete, all four pages | Synchronized the rest of §5.1, §5.2 and §5.3. Restored the standard stream note, corrected the rectangle explanation and refreshed two diagnostic snapshots. | Complete | 34 fences, 16 numbered listings, include markers and local references checked. Six runnable and three compile-fail examples passed with stable. mdBook render blocked. |
| Chapter 6 | Complete, all four pages | Synchronized enum variants, Option, match, if let and let...else. Refreshed two diagnostics. | Complete | 36 exact fences, nine numbered listings, include markers and local references checked. Ten example runs and two compile failures reproduced with installed stable. mdBook render blocked. |
| Chapter 7 | Complete, all six pages | Synchronized paths, visibility, imports, re-exports, and module files. Refreshed three diagnostics and aligned one example. | Complete | 35 exact fences, listing numbers, include contents and local references verified. Eleven library builds, three expected failures and a separate re-export client passed. |
| Chapter 8 | Complete, all four pages | Synchronized vectors, UTF-8 strings and hash maps, and refreshed three diagnostics. | Complete | 44 exact fences, 25 listing numbers, include contents and local fragments passed. 22 numbered examples ran, two compile errors and bounds/UTF-8 panics verified. |
| Chapter 9 | Complete, all four pages | Synchronized recoverable errors, propagation, and guidelines for panicking. Refreshed diagnostics and restored anchors. | Complete | 27 exact fences, listings, includes and local anchors checked. 12 additional examples verified with stable and E0277 reproduced. |
| Chapter 10 | Complete, all four pages | Synchronized generics, traits, lifetimes and the summary. Refreshed two lifetime diagnostics. | Complete | 66 exact fences checked across the chapter. §10.3: eight runnable cases and five expected failures verified with stable. |
| Chapter 11 | Complete, all four pages | Synchronized test writing, execution, organization and summary. Updated nine output snapshots and the Result test excerpt. | Complete | 53 fences and all includes and local links passed. 31 offline Cargo runs verified. |
| Chapter 12 | Complete, all seven pages | Synchronized minigrep, search and TDD, environment variables, output streams and summary | Complete | §§12.4–12.6: 27 exact fences, all includes and links checked. TDD and CLI tests passed. |
| Chapter 13 | Complete, all five pages | Synchronized closures, iterators, minigrep refactor, performance and summary. Refreshed three snapshots. | Complete | 34 exact fences, listings, includes and anchors passed. Stable tests and intended failures reproduced. |
| Chapter 14 | Complete, all six pages | Synchronized Cargo profiles, documentation, publishing, workspaces, installation and extensions | Complete | 38 exact fences, listing includes and figure paths checked. Offline profile builds, doctest, documentation, workspace, packaging, installation and extension checks passed. |
| Chapter 15 | Complete, all seven pages | Synchronized smart pointers, cleanup, interior mutability, cycles and summary | Complete | 50 exact fences, all referenced content and local anchors checked. Stable example runs and expected failures verified. |
| Chapter 16 | Complete, all five pages | Synchronized threads, channels, shared state, Send/Sync and summary | Complete | 29 exact fences, listings, includes and anchors checked. Stable example runs and expected failures reproduced. |
| Chapter 17 | Complete, all seven pages | Synchronized async/await, tasks, futures, streams and summary | Complete | 48 fences verified. Final checks compiled 20 published stages and reproduced five intentional errors. Selected runtime checks passed. |
| Chapter 18 | Complete, all four pages | Synchronized OOP, trait objects, state pattern and type-driven transitions | Complete | 23 fences verified. Offline stable Cargo checks and runtime assertions passed as applicable. |
| Chapter 19 | Complete, all four pages | Synchronized pattern positions, refutability, syntax and summary | Complete | 43 fences and include targets verified. Stable edition 2024 examples, diagnostics and warnings checked. |
| Chapter 20 | Complete, all six pages | Synchronized unsafe Rust, advanced traits/types, closures and macros | Complete | 83 fences plus includes, listings and references verified. Applicable stable runs, compile failures, FFI and HelloMacro checked. |
| Chapter 21 | Complete, all four pages | Synchronized HTTP, thread pools, job dispatch, and graceful shutdown | Complete | 49 fences verified. Five intentional compile errors and bounded loopback, execution, and shutdown checks passed. |
| Title page and foreword | Complete | Edition details and credits aligned | Complete | Built, local targets verified. |
| Introduction | Complete | Restored the chapter map, current print edition, and Ferris descriptions | Complete | Built, asset and reference targets verified. |
| Appendices A–D | Complete | Keywords, operator tables, derivable traits and tools aligned | Complete | Built and checked code, tool behavior, and intentional failures. |
| Appendices E–F | Complete | Editions and translations aligned | Complete | Mixed-edition linking and translation URL parity verified. |
| Appendix G | Complete | Release channels, instability, Rustup and RFCs aligned | Complete | Nine exact fences and reference targets verified. |

Synchronization and final validation are recorded below.

## Chapter 1 section evidence

| Source page | Paragraph-level comparison and language review | Technical evidence |
| --- | --- | --- |
| ch01-00-getting-started.md | Reviewed the introduction and all three learning goals. Restored the exact literal Hello, world! output. | All three goals match the source. |
| ch01-01-installation.md | Reviewed installer options, command notation, Linux/macOS and Windows setup, troubleshooting, updates/removal, local docs, IDEs, and offline preparation. Corrected commit hash/date terminology and restored the dependency maintenance comment. | 11 fenced blocks and five reference destinations match upstream. Added explicit installation and troubleshooting anchors used by the book. |
| ch01-02-hello-world.md | Reviewed the IDE note, project paths, both platform command sequences, main and macro anatomy, compiler outputs, and the ahead-of-time explanation. Corrected the Windows command and the underscore terminology. | 11 fenced blocks and three reference destinations match upstream. Listing 1-1 compiled with installed stable rustc and printed the exact expected text on Linux. |
| ch01-03-hello-cargo.md | Reviewed Cargo roles, generated files and Git options, TOML and edition terminology, all build modes, conventions, and the summary. Restored the installation, editions, TOML, and Cargo reference definitions. | 10 fenced blocks and four reference destinations match upstream. cargo new, check, build, run, and release build passed offline with installed stable on Linux. |

Chapter 1 static validation also confirmed both numbered listing metadata pairs,
all internal reference destinations and explicit referenced anchors, and no
Arabic yeh/kaf in the four pages. BLOCKED: rendered mdBook/RTL checks, live
external-link checks, Windows/macOS execution, and the offline dependency
download exercise. The smoke tests used installed stable rather than the
unavailable pinned toolchain.

Static checks passed for whitespace, migrated rand manifest and lockfile syntax,
and the updated Chapter 17 includes. The checkout has no mdBook executable.
Rustup could not activate 1.99 because its directory is read-only. The installed
stable compiler reports 1.99.0. Offline Cargo checks with stable could not obtain
chacha20 for rand or futures for trpl. Render, example execution, and full
link/anchor validation remain pending.


## Chapter 2 section evidence

- Introduction through “Storing Values with Variables”: completed in the prior
  execution. Preserved the review, adding the inbound section anchor.
- “Receiving User Input” through “Testing the First Part”: matched each
  paragraph, including append behavior, mutable references, the two Result
  variants, byte counts, placeholders, and the sample run.
- “Generating a Secret Number”: reviewed crate roles, SemVer bounds,
  reproducible builds, update behavior, current rand API, and troubleshooting.
  Fixed listing 2-3’s remaining 0.9.2 manifest and preserved the upstream
  diagnostic and example output. Added compatibility anchors.
- “Comparing the Guess” through the summary: reviewed Ordering, matching and
  type inference, shadowing, trim and parse behavior, looping, and invalid
  input. Restored inbound anchors and aligned compiler output, preserving
  the deliberate compile failure. Kept public standard-library links for the
  standalone Persian deployment.

## Chapter 3 section evidence

- Chapter introduction: every paragraph and the keywords note compared and
  proofread, with the Appendix A reference preserved.
- §3.1: reviewed immutability, mutable bindings, constant declarations and
  scope, and shadowing including a change of type. Restored all four references
  and compatibility anchors. All 10 fenced blocks match upstream.
- §3.2 introduction: reviewed type categories, static typing, type
  inference, and explicit type annotations. Both fenced blocks and the
  included diagnostic match upstream.


### Chapter 3 continuation

- §3.2 “Scalar Types” through “Invalid Array Element Access”: paragraph-level
  review and proofreading complete. Preserved table values, overflow methods,
  Unicode boundaries, tuple and array behavior, arithmetic, and intentional
  bounds panic. Added compatibility anchors and corrected the inbound link to
  Chapter 8 with an anchor on its existing heading.
- §3.3 “Functions”: paragraph-level review and proofreading complete.
  Corrected statement/expression, parameters/arguments, and unit return
  terminology. Preserved all 17 fenced blocks and refreshed the intentional
  statement error snapshot.
- §3.4 “Comments”: paragraph-level review and proofreading complete. Localized
  one comment-only example while preserving code fences and comment syntax.
- §3.5 “Control Flow” and chapter summary: paragraph-level review and
  proofreading complete. Verified branch typing, return values and loop
  labels, iteration behavior, and all three exercises.
- Static checks covered 60 fences in §§3.2–3.5, numbering, include targets and
  marker pairs, and reference destinations. On Linux with installed stable,
  three runnable samples passed, four intentional compile failures reproduced,
  and the invalid array example panicked at the expected bounds check.
  BLOCKED: mdBook rendering and RTL browser validation.

## Chapter 4 section evidence

- Chapter introduction and §4.1 through “Variable Scope”: compared and
  proofread the introduction, ownership overview, stack/heap note, three
  ownership rules, and variable scope. Preserved Listing 4-1 and its named
  snippet.


### Chapter 4 continuation

- §4.1 “The String Type” through “Return Values and Scope”: compared and
  proofread allocation, cleanup, ownership transfer, Copy, clone, functions,
  and return values. Preserved diagrams and translated their descriptions.
- §4.2: compared and proofread reference validity, borrowing, the last use
  of a borrow, data races, dangling references, and lifetimes.
- §4.3 and summary: compared and proofread slices, byte indices and UTF-8
  boundaries, stale indices, and deref coercion. Described as_bytes as yielding
  a byte slice, consistent with its signature.
- Terminology for later chapters: مالکیت (ownership), قرض گرفتن (borrowing),
  ارجاع (reference), انتقال مالکیت (move), کپی (copy), کپی صریح با clone
  (explicit clone), طول عمر (lifetime), دامنه (scope), and برش (slice).
- All 53 Chapter 4 fences match upstream. Six diagnostic snapshots now match
  upstream. The example directory and the seven referenced SVGs match upstream.
  Six successful runs and six intended compile failures verified with
  installed stable on Linux. BLOCKED: mdBook rendering and RTL browser checks.

## Chapter 5 section evidence

- Chapter introduction and §5.1 opening through Listing 5-4 compared and
  proofread. Restored distinctions between a type and an instance, field
  declaration and initialization, and field access and assignment.
- §5.1 “Using the Field Init Shorthand” through “Ownership of Struct Data”:
  compared and reviewed field shorthand, update syntax and partial moves,
  tuple and unit-like structs, and lifetime requirements. Matched the quoted
  snippets and compiler diagnostics to upstream.
- §5.2: compared and reviewed the rectangle program, tuple and struct
  refactoring, Display versus Debug, derive, and dbg! ownership and output
  streams. Restored the stderr/stdout note and corrected the explanation of
  why exchanging width and height matters for drawing.
- §5.3: compared and reviewed method syntax, receiver borrowing/ownership,
  automatic referencing and dereferencing, can_hold, associated functions,
  multiple implementation blocks, and the summary. Preserved hidden code in
  the quoted receiver example.
- Terms: ساختار (struct), فیلد (field), نمونه (instance), متد (method),
  تابع وابسته (associated function), بلوک پیاده‌سازی (implementation block).
- All 34 fences match upstream, including blockquoted examples. Checked
  listing numbering, includes and local references. Six executable samples
  passed, and three intentional errors were reproduced with installed stable.
  Listing 5-14 was checked with the preceding Rectangle definition.
  BLOCKED: mdBook rendering and RTL browser validation.

## Chapter 6 section evidence

- Chapter introduction and §6.1 through the initial IpAddrKind definition:
  compared and proofread the explanation of enumerating possible variants
  and the IPv4/IPv6 example. Preserved the exact upstream code include.
- §6.1 from “Enum Values” onward: compared and reviewed variant namespaces,
  payloads and constructors, methods, Option and both variants, prelude,
  generic parameters, and the full null example and quotation.
- §6.2: compared and reviewed pattern order, arm results, bindings, matching
  Option, exhaustiveness, and the distinction between binding a catch-all
  and using the nonbinding underscore pattern. Restored Listing 6-5 markup.
- §6.3 and summary: compared and reviewed if let and let...else, preserving
  outer-scope bindings and clarifying that the else arm must diverge, as it
  does via return in the example.
- Terms: نوع شمارشی (enum), گونه (variant), تطبیق الگو (pattern matching),
  بازو (arm), الگوی همه‌پذیر (catch-all), پوشش کامل (exhaustiveness).
- All 36 fences match upstream. Include markers and local references passed.
  Ten examples ran and the two deliberate failures produced E0277 and E0004.
  BLOCKED: mdBook rendering and RTL browser validation.

## Chapter 7 section evidence

- Chapter introduction: compared and proofread code organization, public
  interfaces, implementation privacy, nested scopes, and the module system.
- §7.1: compared and proofread crate kinds, crate roots, package limits and
  Cargo's file conventions. Restored the Chapter 1 Program Basics link.
- §7.2: compared and proofread the module cheat sheet and restaurant module
  tree. Preserved all file paths, both listing numbers, and exact includes.
  Backyard ran and the restaurant library compiled with installed stable.
- §7.3: compared and proofread absolute and relative paths, crate/self/super,
  privacy across parent and child modules, public API design, and visibility
  distinctions between struct fields and enum variants.
- §7.4: compared and proofread import scope, parent-module convention, aliases,
  re-exports, external packages, nested self imports, and glob imports.
  Restored old/new cross-reference fragments and the rand maintenance note.
- §7.5: compared and proofread how mod finds files, modern and legacy file
  layouts, and why changing the file layout leaves the module tree and pub use
  path intact. Preserved both listing stages and the alternate-path note.
- Terms: مسیر مطلق (absolute path), مسیر نسبی (relative path), سطح دسترسی
  (visibility), دامنه (scope), بازصادر کردن (re-exporting), and درخت
  ماژول‌ها (module tree).
- All 35 fences match the source. All include contents, listing numbers and
  local references passed static checks. Eleven library examples compiled.
  Three deliberate failures produced E0603/E0433. A separate Rust client built
  and ran against the final split-module example via the re-exported path.
  BLOCKED: full mdBook rendering, browser RTL checks, and offline execution
  of rand-dependent examples.

## Chapter 8 section evidence

- Chapter introduction: compared and proofread the two explanatory passages,
  the three collection definitions, and the closing outline. Used بردار
  (vector), رشته (string), and نگاشت هش (hash map).
- §8.1: compared and proofread vector construction, insertion, indexing and
  get, borrowing when a push can reallocate, mutable iteration, enum-backed
  elements, and cleanup. Preserved intentional panic and compile-fail markers.
- §8.2: compared and proofread String and str ownership, construction and
  concatenation, deref coercion, indexing, UTF-8 boundaries, Unicode scalar
  values and grapheme clusters, and chars/bytes iteration. Restored upstream
  compatibility anchors and aligned two diagnostic snapshots.
- §8.3 and summary: compared and proofread HashMap lookup, copying and moving
  keys/values, Entry and or_insert, counts based on the old value, the hashing
  explanation, and all exercises. Repaired the lifetime section link.
- Static checks passed for all 44 fences, numbered listings, code includes,
  and local references. With installed stable, 22 numbered examples ran, the
  two intended compile failures produced E0502/E0277, and invalid vector
  indexing and invalid UTF-8 slicing both panicked as expected. Also checked
  valid slice content, scalar and byte outputs, and unordered word counts.
- Terms: بردار, رشته, برش رشته‌ای, نگاشت هش, مدخل (entry), مقدار نرده‌ای
  یونیکد (Unicode scalar value), خوشهٔ نویسه‌ای (grapheme cluster).
  BLOCKED: rendered mdBook and RTL browser validation.

## Chapter 9 section evidence

- Introduction and §9.1: compared and proofread recoverable/unrecoverable
  errors, both panic initiators, unwind/abort behavior, bounds checks and
  reading backtraces. Preserved the release profile snippet and upstream
  illustrative backtrace. Updated two console snapshots and verified both
  panics with RUST_BACKTRACE enabled using installed stable.
- §9.2: compared and proofread all paragraphs, the nested match and closure
  alternative, unwrap/expect, From conversions, Result and Option propagation,
  and main exit codes. Refreshed 9-4 and 9-10 diagnostics. Clarified read-only
  File::open mode. Restored compatibility anchors.
- §9.3 and summary: compared and proofread all paragraphs, including prototypes
  and tests, the guaranteed IP parse, contracts and invariants, and Guess field
  privacy and validation. Restored the missing Chapter 18 link anchor.
- Static checks passed for 27 exact fences and all numbered listings, include
  paths and markers, and local reference anchors. The range-check example has
  the same code with a different import order. Stable verified 12 additional
  dependency-free examples, with missing-file panics, file creation and success
  paths exercised where applicable. Listing 9-10 failed with E0277 as intended.
  BLOCKED: mdBook render and rand-dependent example runs.

## Chapter 10 section evidence

- Introduction and “Removing Duplication by Extracting a Function”: compared
  all paragraphs and proofread the generics, traits and lifetimes overview and
  the largest-number walkthrough. Checked the three exact fences, includes and
  anchor markers. Listings 10-1–10-3 built and ran on installed stable with the
  expected maxima (100 and, in the two-list examples, 6000).
- §10.1: compared and proofread the introduction and all five subsections.
  Verified generic type declaration and UpperCamelCase, the PartialOrd
  requirement, same-type and independently typed struct fields, Option and
  Result variants, impl-level versus method-level parameters, f32-specific
  methods, and the compile-time monomorphization walkthrough. Added source
  anchors. All 15 fenced blocks, eight numbered listings and referenced
  examples and outputs match the source. Six listings ran with stable.
  Listings 10-5 and 10-7 failed with E0369 and E0308 as intended.
- §10.2: compared and proofread all paragraphs and subsections, including
  trait declarations and the orphan rule, required and default methods,
  parameter and return-position impl Trait, where clauses, conditional methods,
  and blanket implementations. Standardized صفت، قید صفت، پیاده‌سازی فراگیر.
  Checked 21 exact fences, four numbered listings, include markers and both
  local link targets. Three binaries ran in separate offline target directories,
  six library sources compiled, the where-clause snippet compiled with its
  surrounding imports, and mixed return types produced the intended E0308.
- §10.3 and summary: compared and proofread the introduction, all ten
  lifetime subsections, the combined generics example and the summary.
  Distinguished scope from usable reference lifetime, clarified the common
  lifetime in longest and the linkage of the three elision rules, and
  preserved the distinction between 'static validity and actual use.
  Restored old and current compatibility anchors and aligned diagnostic
  snapshots 10-16 and 10-23 with upstream.
- §10.3 checks: 27 exact fences, 10 listing numbers, all includes and marker
  pairs, upstream anchors and both local cross-references passed. Eight
  stable example runs passed, including listing 10-19 combined with 10-21.
  Five failure cases reproduced E0597, E0106 or E0515 as intended.
  Full mdBook rendering remains blocked.

## Chapter 11 section evidence

- Introduction: compared all five paragraphs and proofread the distinction
  between proving correctness and testing behavior, the add_two example,
  and the chapter overview. Standardized آزمون، آزمون واحد، آزمون یکپارچگی.
  This page contains no listings or links.
- §11.1: compared and proofread the test function structure, assertions,
  custom failure messages, expected panics and Result-returning tests.
  Restored the full cfg(test) module in the Result excerpt and updated seven
  upstream output snapshots. Restored the Chapter 14 doc-test link target.
- §11.2: compared and proofread parallel and serial execution, output
  capture, test name filtering, and ignored tests. Updated two output snapshots
  and clarified the Cargo filter position.
- §11.3 and summary: compared and proofread unit test layout, conditional
  compilation, private functions, integration test targets and shared helper
  modules, and the library/binary split.
- Verified 53 exact fences, numbered listings, include contents and marker
  pairs, and local links and anchors. Verified 31 Cargo runs with installed
  stable in temporary copies, including intentional assertion and panic
  failures, expected substrings, output capture, filtering, ignored tests, and
  standalone versus shared integration modules. mdBook rendering remains blocked.

## Chapter 12 section evidence

- Introduction: compared and proofread the command-line project overview,
  grep arguments, environment configuration, stdout/stderr redirection,
  ripgrep comparison and prerequisite concepts. Verified all seven local links.
- §12.1: compared and proofread both subsections and the Unicode note.
  Clarified the Cargo argument separator, the query/path order, collection
  type inference, args versus args_os, and the program-name slot.
- §12.2: compared and proofread sample-file setup, read_to_string and its
  success result, temporary output and the transition to refactoring.
- Verified ten exact fences, four numbered listings, all referenced files
  and include markers, and both local links for §§12.1–12.2. Stable builds
  and runs checked argument collection, missing-argument panic, poem output
  and missing-file failure. mdBook rendering remains blocked.
- §12.3 opening through “Extracting the Argument Parser”: compared and
  translated the opening four problems, separation of responsibilities,
  and the parse_config extraction. Clarified that the missing-argument
  panic comes from indexing and that expect supplies a fixed explanation
  alongside the underlying error. Verified listing 12-5 against upstream,
  checked both include regions, and ran it successfully with the poem on
  installed stable.
- §12.3 remainder: compared and proofread configuration grouping and
  cloning, Config::new and Config::build, argument errors and exit status,
  run and Result propagation, and extraction of search into the library.
  Restored the Chapter 9 error-guidelines anchor and refreshed snapshots
  12-7, 12-8 and 12-12.
- §12.3 validation: all 15 fences, ten listing numbers, referenced files,
  marker pairs and local link destinations checked. Six numbered examples
  ran on stable, 12-9 produced E0599 as intended, and 12-12 reproduced
  the unused Result warning. Three offline Cargo checks passed, including
  the scaffold with unimplemented! in search. mdBook rendering remains blocked.
- §12.4: compared and proofread every paragraph and example on the
  red–green–refactor cycle, search lifetimes, lines/contains/push, and
  the three search outcomes. Restored the Chapter 3 for-loop anchor.
  Refreshed snapshots 12-16 and 12-19.
- §12.5: compared and proofread the case-sensitive regression test,
  case-insensitive search, shadowing, Unicode limits, env::var and
  is_ok, PowerShell commands, and the precedence exercise.
- §12.6 and summary: compared and proofread output redirection,
  println!/eprintln!, both error paths, and the chapter recap.
- Checked all 27 fences in §§12.4–12.6, numbered listings, include
  contents and markers, and local references. Offline Cargo reproduced
  six intended failure stages and four successful test runs. CLI builds
  verified one, multiple and zero matches, unset/nonempty/empty IGNORE_CASE,
  and stdout/stderr separation with status 1 for both CLI errors.
  Full mdBook rendering remains blocked.

## Chapter 13 section evidence

- Introduction: compared and proofread the explanation of functions as
  values, the chapter outline, and prior functional-language influences.
  Standardized بستار and پیمایشگر. The page contains no code or links.
- §13.1 opening, “Capturing the Environment” and “Inferring and
  Annotating Closure Types”: compared every paragraph and proofread the
  giveaway, Option fallback, capture of self, and type inference examples.
  Restored compatibility anchors and refreshed diagnostic 13-3.
- Verified six exact fences, source and diagnostic includes and marker
  pairs. Listings 13-1 and 13-2 ran on installed stable, and 13-3 produced
  the expected E0308. Full mdBook rendering remains blocked.
- §13.1 remainder: compared and proofread immutable and mutable capture,
  move into a thread, and ownership transfer out of a closure. Clarified
  FnOnce, FnMut and Fn, Option::unwrap_or_else and sort_by_key. The sort
  explanation avoids promising a single key call per element.
- Static checks passed for all 17 fences, nine listing numbers, upstream
  anchors and referenced files. Listings 13-4–13-7 and 13-9 ran on stable,
  and 13-8 reproduced E0507. Refreshed the 13-8 snapshot.
- After each fully reviewed chapter, validate and update this checkpoint,
  check and stage authorized changes, commit with the chapter number, and
  push to the configured upstream. Report any push failure without changing
  history or remote configuration. Include pending Chapter 12 work in the
  Chapter 13 commit.
- §13.2: compared and proofread Iterator/Item/next, borrowing and owned
  iteration, sum, map/collect laziness and filter with a captured shoe size.
  Refreshed the listing 13-14 warning.
- §13.3: compared and proofread moving argument Strings into Config without
  cloning, iterator trait bounds, and search filtering and lazy output.
- §13.4 and summary: compared the benchmark and proofread the discussion of
  loop optimization and zero-cost abstractions. Benchmark numbers retained
  from upstream; no new performance claims from local measurements.
- Chapter 13 static checks: 34 exact fences plus listings, includes,
  marker pairs and local anchors. Listings 13-10–13-16 built and ran with
  stable, including the lazy warning. Offline Cargo accepted 13-20 and
  13-22 and reproduced E0308 and E0599 for 13-18 and 13-19.
  Full mdBook rendering remains blocked.
- Chapter 13 and pending Chapter 12 work committed as
  3ad4b96d92db69d4e84c1b511396f22b13126f0d. Push to origin/main failed
  before reaching the remote because SSH rejected permissions or ownership
  on /etc/ssh/ssh_config.d/20-omarchy-keepalive.conf.

## Chapter 14 section evidence

- Introduction: compared both paragraphs and all five topics. Revised the
  terminology for workspaces, release profiles and executables, retaining
  the RTL markup and link destinations.
- Remote verification of 3ad4b96d92db69d4e84c1b511396f22b13126f0d
  remains unverified. git ls-remote failed during SSH configuration parsing
  under the sandbox UID mapping. Translation continued.
- §14.1: compared and proofread all paragraphs and three blocks.
  Verified default dev, release and overridden dev profiles in a temporary
  offline Cargo project using installed stable.
- §14.2 opening through “Commonly Used Sections”: compared and proofread
  registry and publishing overview, documentation comments, cargo doc,
  and Examples/Panics/Errors/Safety guidance. Removed a committed conflict
  marker in this reviewed range. Matched listing 14-1 to upstream and
  verified the figure exists and offline rustdoc produces add_one HTML.
- §14.2 from “Documentation Comments as Tests” through “Exporting a
  Convenient Public API”: compared and proofread doctests, inner versus outer
  documentation comments, public paths, and re-exports of local and dependency
  items. Resolved committed conflict markers in this range and retained the
  centered figures and compatibility anchors.
- Seven exact fenced blocks, six listing includes and their markers, and
  four figure paths checked for the reviewed §14.2 material. Offline Cargo
  generated documentation for 14-1, 14-2, 14-3 and 14-5. The 14-1 doctest passed.
- §14.2 remainder: compared and proofread account setup, token storage,
  package metadata and SPDX, publishing and version bumps, and yanking.
  Verified the packaging workflow with a local example. No registry operations.
- §§14.3–14.5 and summary: compared and proofread workspace membership,
  resolver and dependency behavior, installation roots and binary targets,
  and custom subcommands. Offline workspace run and selected tests passed.
  Local packaging, install and custom command checks passed in temporary
  directories. Registry-dependent validation and mdBook rendering remain blocked.
- Chapter 14 static validation: 38 exact fences, listing numbers, includes,
  source anchors and figures matched. No merge markers remain on these pages.
- Chapter 14 committed as cee477a034a65ad9598be9fb33afbda40f7089aa.
  Push to origin/main failed during SSH configuration parsing under the
  sandbox UID mapping. The local commit is preserved.

## Chapter 15 section evidence

- Introduction: compared and proofread pointer and reference semantics,
  ownership, reference counting, Deref/Drop, the standard-library overview,
  interior mutability and memory leaks. This page contains no listings.
- §15.1: compared and proofread heap allocation and ownership transfer,
  recursive cons lists, enum layout and pointer indirection. Preserved
  figure styling, restored source anchors and linked to the existing
  Chapter 18 compatibility anchor. Updated diagnostic 15-3.
- Eight fenced blocks, includes and both figure paths verified. Listings
  15-1 and 15-5 ran with installed stable. Listings 15-2 and 15-3
  produced E0072 as intended.
- §15.2: compared and proofread the explicit dereference examples, MyBox,
  Target, and the shared and mutable dereference coercion rules.
  Restored compatibility anchors and aligned both error snapshots.
- §15.3: compared and proofread automatic cleanup, dropping local bindings
  in reverse order, and early cleanup with std::mem::drop. Matched the
  three example sources and snapshots to upstream.
- Verified 17 exact fences, include markers and local reference targets.
  Nine listings built and ran with stable, including both cleanup order
  checks. Listings 15-9 and 15-15 failed with E0614 and E0040 as intended.
- §15.4: compared and proofread shared ownership, the Box move error,
  Rc::clone versus deep copying, strong counts and automatic decrements.
  Restored anchors, verified the Weak cross-reference and figure, and aligned
  diagnostic 15-17. Five exact fences and their source includes checked.
  Listings 15-18 and 15-19 ran and logged counts 1, 2, 3, 2 as applicable.
  Listing 15-17 failed with E0382 as intended.
- §15.5 through the opening of “Using Interior Mutability”: compared and
  proofread the introduction, the runtime borrow rules, the Box/Rc/RefCell
  comparison, and the immutable binding example. Clarified that RefCell is
  unsuitable for shared concurrent access and that an incompatible borrow
  panics. Both includes match upstream and installed stable reproduced E0596.
- §15.5 remainder: compared and proofread the mock messenger, the
  Ref/RefMut guards and runtime borrow lifetimes, and Rc<RefCell<i32>>
  shared mutation. Refreshed the 15-21 and 15-23 diagnostic snapshots.
- Verified ten fences and all source includes, markers and the Chapter 5
  cross-reference. Listings 15-20 and 15-22 built in test mode; the mock
  test passed. 15-21 reproduced E0596, 15-23 compiled and panicked on the
  second mutable borrow (stable wording: “RefCell already borrowed”), and
  15-24 printed the shared value 15 through all three lists.
- §15.6 and summary: compared and proofread strong ownership cycles,
  value destruction versus freeing the allocation retained by Weak,
  upgrade returning Option<Rc<T>>, and parent-child relationships.
  Restored the missing listing 15-25 include markers.
- Chapter-wide static validation checked all 50 exact fences, numbered
  listings, includes, markers, figures and local cross-reference anchors.
  Listings 15-25–15-29 built and ran with stable. Verified the cycle counts,
  the None-to-Some transition, the Weak debug output, and final parent
  destruction and leaf counts. mdBook rendering remains blocked.
- Chapter 15 committed as f225ede94e599658be21f457a6fac1ac4ee05bbf.
  Push to origin/main failed during SSH configuration parsing under the
  sandbox UID mapping. The commit remains local.

## Chapter 16 section evidence

- Introduction: compared and proofread the distinction between concurrency
  and parallelism, the scope of Rust's compile-time guarantees, Erlang's
  example, and all four chapter topics. Standardized هم‌روندی and ریسه.
- §16.1: compared and proofread every paragraph on processes and threads,
  scheduling, spawn, JoinHandle and join placement, and move capture.
  Restored compatibility anchors and aligned the moved-value snapshot.
- Verified 12 fences, includes and the Chapter 13 capture link. Four programs
  ran on stable, including both join-order examples. Listings 16-3 and 16-4
  reproduced E0373 and the move-plus-drop variant reproduced E0382.
- §16.2: compared and proofread channel creation, Sender and Receiver,
  send ownership, recv versus try_recv, draining queued messages, and
  multiple producers. Refreshed the 16-9 move diagnostic and restored
  compatibility anchors.
- Verified ten exact fences, six listing numbers, includes and markers.
  Four examples built; three receiver examples ran. The multiple-producer
  check asserts message completeness and each sender's order without
  imposing a total order. Listings 16-6 and 16-9 reproduced E0282 and E0382.
- §§16.3–16.4 and summary: compared and proofread shared-state access,
  MutexGuard and automatic release, poisoning, Rc versus Arc, deadlocks,
  and Send/Sync. Refreshed the 16-13 and 16-14 diagnostics.
- All 29 Chapter 16 fences, listing numbers, includes, markers and local
  anchors checked. Listings 16-12 and 16-15 each ran five times and gave
  the expected results. 16-13 and 16-14 reproduced E0382 and E0277.
  Full mdBook rendering remains blocked.
- Chapter 16 committed as c440471b6b2d763d2456486a943aea31355cd41d.
  Push to origin/main failed during SSH configuration parsing under the
  sandbox UID mapping. The commit remains local.

## Chapter 17 section evidence

- Opening through the transition to parallelism and concurrency: compared
  and proofread all paragraphs on async runtimes, video export and download,
  CPU-bound versus I/O-bound work, and blocking calls. Recheck previously revised sections
  for completeness before committing the chapter.
- §17.0 “Parallelism and Concurrency”: compared and proofread all
  paragraphs, including task switching, dependencies and serial work,
  single-core versus multicore execution, and async runtime behavior.
  Localized all three captions and alt descriptions. Verified the same
  three centered figure paths and matched the figure markup.
- §17.1 opening and “Our First Async Program” through setup: compared and
  proofread futures, polling, async suspension points, trpl re-exports and
  the two-URL example's goal. The setup fence matches upstream and all three
  link definitions are present. Runtime validation remains blocked by the
  previously recorded dependency restrictions.
- §17.1 “Defining the page_title Function”: compared and proofread all
  paragraphs and the transformed-function walkthrough. Clarified HTTP
  headers versus the body, lazy polling and iterator adapters, title
  extraction with Option::map, postfix await, and the captured URL
  reference in async move. All three fences match upstream. Verified
  both listing include marker pairs and all three local references.
  Async dependency-based checks remain blocked.
- §17.1 remainder: compared and proofread runtime setup, block_on,
  suspension and state machines, the async main diagnostic, and racing
  the two URL futures with Either. Updated 17-4 and 17-5 to use block_on
  and 17-5 to use select, matching the current source.
- Verified all 11 §17.1 fences, five listing numbers, six included sources
  with markers, and four local references. A standalone async main reproduced
  E0752 on installed stable. The full async examples were not executed
  because runtime dependencies remain unavailable.
- §17.2 opening and “Creating a New Task with spawn_task”: compared
  and proofread task spawning, the join handle, runtime shutdown and
  joining two futures. Clarified that fair polling does not guarantee
  one exact output order. Listings 17-6–17-8 now use upstream block_on.
- Verified six fences, three listing numbers, three included sources
  and their marker pairs, and both Chapter 16 anchors. Examples
  17-6–17-8 were not executed because async dependencies remain unavailable.
- §17.2 remainder: compared and proofread async channel setup, recv
  suspension, sequential blocks, join, channel shutdown via async move,
  and multiple producers with join!. Aligned sources 17-9–17-13.
- All 12 fences, eight listing numbers, include targets and markers,
  and six local cross-references passed static checks. Listings 17-9–17-13
  were not executed because async dependencies remain unavailable. 17-10
  and 17-11 are intentional nontermination examples.
- §17.3 fully revalidated paragraph by paragraph, through “Building Our
  Own Async Abstractions.” Standardized the terminology for futures,
  threads, and starvation. Clarified blocking on the same thread,
  cooperative suspension, and completion versus timeout.
- All ten fences, seven numbered listings, source bytes and include
  markers, and the async-program link matched. Listings 17-14–17-20 were
  not run due to unavailable async dependencies; 17-18 and 17-19 are
  intentionally incomplete. git diff --check passed.
- §17.4 fully revalidated paragraph by paragraph. Clarified that next
  produces a future for a stream element, standardized پیمایشگر, and
  proofread the Stream/StreamExt distinction and the E0599 explanation.
- All three fences, two listing numbers, source bytes and markers, and
  both local cross-references matched. Listings 17-21 and 17-22 were not
  built or run because async dependencies remain unavailable. The E0599
  snapshot was checked against upstream, not reproduced locally.
- §17.5 opening and “The Future Trait”: compared and proofread Output,
  poll, Context, Ready/Pending, and scheduling versus the illustrative
  polling loop. Restored the message-passing reference and upstream
  heading anchor. All four fences match upstream and the local link resolves.
  The two illustrative polling snippets are marked ignore.
- §17.5 “The Pin Type and the Unpin Trait” and “The Stream Trait”:
  completed the source comparison and final Persian prose pass. Clarified
  the address guarantee for the pointee, self-referential state, and how
  Stream and StreamExt relate to Future. Verified the 17-23 E0277 snapshot
  against upstream; the diagnostic was not reproduced locally.
- §17.6 and summary: revalidated paragraph by paragraph. Standardized
  thread terminology and checked the examples and guidance for choosing
  async, threads, or both.
- Chapter 17 content review complete. Chapter-wide static validation
  verified all 48 fenced blocks against upstream, numbered listings, include
  targets and markers, figures, and local references. git diff --check passed.
  Async listings 17-01 through 17-24 were not executed because dependencies
  were unavailable. Intentional compile failures, ignored snippets, and
  nonterminating examples were not executed.
- Next pending review: Chapter 18 opening, “Object-Oriented Programming
  Features of Rust.”

## Chapter 18 section evidence

- Introduction and §18.1: verified against the pinned source, including the quotation, both listings and include markers. Persian prose reviewed. Examples not executed.
- §18.2: compared and proofread all paragraphs on extensible collections,
  trait-object pointers, homogeneous generics, duck typing and dynamic dispatch.
  Refreshed diagnostic 18-10 and restored the Chapter 20 Sized anchor.
  Nine fences, listing metadata, includes, markers and local references checked.
  Listing 18-9 compiled and ran offline with stable 1.99.0. Listing 18-10
  reproduced E0277. Pinned rustup channel 1.99 was unavailable.
- §18.3 opening and “Attempting Traditional Object-Oriented Style”: compared
  and proofread the state pattern, four workflow requirements and listing 18-11
  walkthrough. Verified the exact fence and its included source and markers.
  Listing 18-11 is an intentionally incomplete scaffold and was not executed.
- §18.3 remainder and summary: compared and proofread Post and State,
  Option::take, content delegation, state-pattern trade-offs, exercises,
  and type-enforced transitions. Preserved the Chapter 20 Sized anchor
  and restored the macros anchor referenced by the state-pattern exercise.
- Chapter-wide validation: all 23 fences, listing numbers, includes, markers
  and internal reference anchors verified. Offline Cargo checked the
  applicable library scaffolds and ran 18-9, 18-18 and 18-21. Reproduced
  the intentional errors in 18-10, 18-11 and 18-17. A temporary client
  confirmed DraftPost rejects content and approve at compile time.
  Used rustc 1.99.0 (b940084d7 2026-09-28), installed stable.
- Chapter 18 committed as 842b17868d1ee828918a61a0bdd9d12f31bc52e2.
  Sandboxed SSH failed with exit 128. Normal push outside the sandbox
  succeeded and origin/main points to that commit.

## Chapter 19 section evidence

- Introduction: compared each paragraph and all five list items, preserved
  the RTL list and verified the three inline patterns.
- §19.1: compared and proofread every paragraph on match, let, if let,
  while let, for and parameter patterns. Preserved both HTML syntax
  illustrations. Corrected the inherited upstream let-chain restriction
  for edition 2024 and distinguished its branch behavior from the example.
- §19.2: compared and proofread refutability, let...else and match coverage.
  Clarified that exhaustive matches can consist entirely of refutable
  patterns and refreshed diagnostic snapshots 19-8 and 19-10.
- All 16 fences, ten listing numbers, include targets and markers, and
  the ignoring-values anchor checked. Stable rustc 1.99.0 (b940084d7)
  built and ran eight listings and a temporary 2024 let-chain, reproduced
  E0308 and E0005, and emitted the expected irrefutability warning.
- §19.3 and summary: compared and proofread literals, name shadowing,
  alternatives, inclusive ranges, nested destructuring, ignoring values,
  guards and @ bindings. Preserved compatibility anchors and clarified
  guarded arms in exhaustiveness checks. Recorded both output lines of 19-27.
- Chapter-wide check: 43 fences, numbered listings, includes and marker
  targets match the source. Stable rustc 1.99.0 ran numbered and unnumbered
  §19.3 examples, reproduced E0382 and the ambiguous rest-pattern error,
  and verified the expected unused-variable warning.
- Chapter 19 committed as 0877c96357350946342e71ab45143ec1da3975af.
  Sandbox SSH rejected its system configuration. Normal push outside the
  sandbox succeeded and origin/main points to the commit.

## Chapter 20 section evidence

- Introduction: compared and proofread the opening, five topic descriptions,
  and transition. No executable examples or external references on this page.
- §20.1 through “Creating a Safe Abstraction over Unsafe Code”: compared
  and proofread conservative analysis, safety contracts, raw borrows and
  dereferencing, unsafe calls and explicit blocks, and disjoint slices.
  Clarified the 2024 lint and the empty suffix at mid == len.
- Ten exact fences, referenced bytes and include markers checked in this
  range. On stable rustc 1.99.0 (b940084d7) in edition 2024, 20-1, 20-3,
  20-4 and 20-6 ran successfully. 20-2 and 20-7 were compile-only.
  20-5 produced E0499; temporary checks reproduced E0133 and
  unsafe_op_in_unsafe_fn. No undefined-behavior example was run.
- §20.1 remainder: compared and proofread FFI, ABI, symbol export, static
  storage and borrowing, unsafe traits, unions, Miri and safety guidance.
  Corrected the upstream C abs claim for INT_MIN while retaining the -3
  demonstration. Matched the Miri diagnostic to the source without running it.
- All 17 §20.1 fences, numbered listings, includes, markers and local targets
  checked. Stable 1.99.0 ran 20-8 through 20-12, and a temporary C client
  called the Rust shared-library export. A compile-only check reproduced
  static_mut_refs. No intentional undefined behavior was executed.
- §20.2 through associated types: compared and proofread the Iterator and
  Counter examples and their distinction from generic trait parameters.
  Three exact fences and includes verified; all three sources compiled.
- §20.2 remainder: compared and proofread default type parameters, Add,
  fully qualified calls, supertraits and newtype wrappers. Refreshed E0790
  and E0277 snapshots. Stable edition 2024 checks reproduced both errors,
  and runnable examples verified the method choices and formatted output.
- §20.3: compared and proofread newtypes and aliases, Result aliases, never,
  DSTs and ?Sized. Preserved the Chapter 18 Sized anchor and the prior
  correction that ! is a type with no values. Clarified that dyn Trait,
  not a trait declaration itself, is the DST. Verified both compile failures
  and other applicable examples. The infinite loop was compile-only.
- §§20.2–20.3: 40 exact fences, listing numbers, includes, markers and
  local reference anchors verified.
- §20.4: compared and proofread function pointers, named functions in map,
  tuple-variant constructors, closure return types and boxed trait objects.
  Corrected the 20-30 caption to name ToString::to_string and redirected the
  Pin/Unpin link to §17.5. Eight fences and local references checked;
  20-28–20-34 validated with stable 1.99.0, including E0308 in 20-33.
- §20.5 and summary: compared and proofread macro expansion, repetition,
  TokenStream and all three procedural forms, and the complete two-crate
  HelloMacro workflow. Corrected the upstream listing number, local macro
  scope explanation, unnecessary panic claim, derive applicability,
  and Cargo.toml include end line (11, not 12).
- Chapter-wide static validation covered 83 fences (one corrected include
  range), numbered listings, includes, markers and local reference targets.
  Edition 2024 stable checks passed for vec! with zero and three inputs,
  the manual HelloMacro client, and the locked procedural HelloMacro
  client after downloading dependencies outside the sandbox. Both clients
  printed the expected greeting. Illustrative placeholders were not run.
- Chapter 20 committed as 9400239c2559094049e93e642923e96623d74625.
  Sandboxed SSH failed; the normal push outside the sandbox succeeded.
  origin/main points to that commit. The incomplete 20-40 macro scaffold
  reproduced E0425 once dependencies were available.

## Chapter 21 section evidence

- Introduction: compared and proofread the project overview, all five
  steps, the figure caption and alt text, and the rationale for manually
  building a synchronous HTTP server. Removed duplicated prose and figure;
  retained the RTL list wrapper and used the upstream ordered list.
- §21.1: compared and proofread from the opening through refactoring.
  Clarified TCP byte streams, the blank line terminating HTTP headers,
  and byte counts in Content-Length. Preserved all 15 upstream fences
  and verified include paths and markers. Listing sources and HTML match
  upstream. Listings 21-01 and 21-02 compiled with Rust stable 1.99.0
  (b940084d7, 2026-09-28), edition 2024, with expected unused-code warnings.
- §21.2: compared and proofread the opening, slow request, throughput,
  one thread per request, and finite number of threads. Restored the
  API-first design paragraph and removed the repeated DoS explanation.
  Verified the three upstream fences, include targets and markers.
- Loopback tests for 21-03, 21-05–07 and 21-09–11 passed outside the
  sandbox with bounded socket and process timeouts and cleanup. Verified
  HTTP 200, HTML body and HTTP 404 where applicable, serial blocking
  in 21-10 and concurrent completion in 21-11. The sandbox denied bind.
- §21.2 remainder: compared and proofread the compiler-driven API,
  size validation, thread handles, worker setup, channels, Arc/Mutex
  ownership, dispatch, and temporary guard lifetime. Clarified that
  hello adds a library target alongside its binary, recv takes &self
  but Receiver is not Sync, and Rust 2024 if-let failure drops
  scrutinee temporaries before entering else.
- §21.3 and summary: compared and proofread Drop, the move error,
  Vec::drain, Option::take, channel disconnection after queued messages,
  worker joining, the sample trace, extension ideas, and closing text.
- Chapter-wide static review verified 49 exact fences, listing numbers,
  include targets and markers, explicit compatibility anchors, local
  cross-references, and the introductory image target. Example sources,
  manifests and HTML match upstream. Four diagnostic captures retain
  their existing local path/format differences.
- Stable 1.99.0 offline Cargo checks passed for the referenced positive
  stages and reproduced E0433, E0599 (two stages), E0382 and E0507 in
  the five negative stages. Two unreferenced scaffolds (no-listing-05
  and no-listing-06) are outside the published walkthrough; the former
  failed with E0599 during exploratory checking.
- The final library rejected a zero-size pool, ran two groups of four
  concurrent jobs exactly once, and disconnected and joined all four
  workers. Bounded loopback tests outside the sandbox confirmed exact
  404 responses and successful HTML responses for 21-20, 21-21, 21-25
  and the final example. The slow request blocked the other request
  only in 21-21. The last two servers exited successfully after two
  jobs, logged all four worker disconnects and joins, and refused a
  third connection after exit.
- Chapter 21 content review is complete.


## Front matter and appendices

- Chapter 21 commit 189c9c2d709dc6dfbf154775bac63e49d2e244f5 was pushed
  to origin/main and verified with ls-remote outside the SSH sandbox.
- Title page, foreword, and introduction: compared all paragraphs
  against the pinned source and proofread all three pages. Restored
  the third-edition publisher link, let...else in the chapter overview,
  and Persian Ferris alt text. Documented both source repositories.
  Retained the technically current rust-analyzer name where upstream
  refers to the former Rust Language Server.
- Verified all three Ferris images, local title-page targets, and ordered
  TOC destination parity. Kept the custom Persian TOC groupings.
- Next unreviewed content: appendix landing page, `src/appendix-00.md`,
  then Appendix A, “Keywords.”
- Front matter commit 693ff090 was pushed to origin/main.
- Appendix introduction and Appendix A: compared and proofread the
  introduction, current and reserved keyword lists, and raw identifiers.
  Verified the exact keyword order and all three fences. On stable
  1.99.0 the raw identifier assertion ran successfully and the bare
  keyword produced the expected parser error.
- mdBook 0.4.45 and the repository preprocessors were installed under
  /tmp. A complete HTML build succeeded. The generated Chapter 21 page
  has lang=fa and dir=rtl and references the protected custom CSS.
  Browser-level layout review remains pending. A preliminary crawl of
  137 HTML files found three unresolved targets: the local unstable-book
  test link, the Chapter 4 clone anchor, and the Appendix G unstable
  features anchor. No conflict markers were found in current src Markdown.
- Async recheck: stable locked offline Cargo checks passed for 17-03–06,
  17-20 and 17-29 after fetching dependencies for 17-04 and 17-06.
  Other listings still encountered uncached locked dependency versions.
  These were compile checks; async examples were not executed.
- Appendix B: compared the introduction and all 116 rows in ten tables.
  Restored upstream column structure, preserved syntax examples and trait
  names, and standardized operator and type terminology. Corrected the
  upstream PartialOrd attribution for range syntax and documented the
  edition-dependent meaning of a leading ::. Rust 1.99.0 compiled both
  range forms and confirmed the absolute-path distinction between 2015
  and 2024. The full mdBook build succeeded and all ten tables rendered
  with the expected row and column counts.
- Appendix C: compared and proofread all six trait groups, verified
  links to Chapters 4, 5 and 20, and repaired the broken Clone anchor
  reference. Corrected generalizations about Clone, Copy, derived enum
  ordering and equality, and Default on enums; used rand's current
  random_range name. Stable 1.99.0 executed representative assertions
  for derived equality, ordering, cloning, hashing and defaults.
- Appendix D: compared and proofread rustfmt, cargo fix, Clippy and
  rust-analyzer. Preserved all fenced examples and corrected the outdated
  literal in the unused-mut diagnostic (42 instead of 0). Stable tools
  verified rustfmt, the unused_mut warning, the exact cargo fix edit,
  the intentional Clippy approx_constant error, and the warning-free
  corrected code. IDE installation was not performed.
- Appendix E: compared and proofread every paragraph and retained the
  RTL list. Standardized the terminology for editions, named
  cargo fix --edition, and corrected the upstream claim that edition
  effects are limited to parsing. Stable 1.99.0 compiled and ran mixed
  Rust 2015/2024 client and library examples in both directions.
- Appendix F: compared and proofread the introduction and every entry.
  Preserved upstream URL order and all translation destinations, and
  localized the alternate Spanish label and the Persian entries.
- Appendix G: compared and proofread stability, release trains,
  maintenance, unstable features, Rustup and the RFC process. Verified
  all nine exact upstream fences and restored the unstable-features
  anchor. Rustup listed the installed toolchains; installation of a
  nightly toolchain and a persistent override were not performed.
- All main chapters, front matter and Appendices A–G have been
  reviewed. See the final validation below.


## Final book-wide validation

- Coverage: all 112 upstream Markdown filenames, including SUMMARY.md,
  have Persian counterparts. All 111 ordered TOC destinations match.
  The main book has 21 chapters with 79 section pages, three front
  matter pages, and eight appendix pages. Semantic coverage is based on
  the section evidence throughout this checkpoint. The final automated
  pass also found no obvious English prose paragraphs left in the
  current Markdown using a heuristic that excluded fenced code and
  comments, and no unresolved merge markers. This scan does not
  establish semantic equivalence or replace the earlier manual reviews.
- mdBook 0.4.45 and the repository's preprocessors built the complete
  Persian book. A crawl of 137 top-level rendered HTML files found no
  unresolved local page, image, asset or fragment references. Checked
  707 Markdown include targets, 358 marker pairs and eight explicit
  numeric include ranges. The Chapter 11 benchmark link now uses the
  published Rust documentation. Appendix C and Appendix G references
  resolve to their local anchors.
- Headless Chromium screenshots of §21.2 and Appendix B verified RTL
  prose, navigation and table layout, LTR Rust blocks and appendix
  operators, and legible inline HTTP paths after content-level direction
  fixes. Other pages were checked in the generated HTML, without
  individual visual inspection. The TOC labels for Chapter 21 and the
  appendices were aligned with terminology in the revised pages.
- Async recheck supersedes earlier dependency blocks. All 25 published
  Cargo stages were rebuilt for compile validation with distinct
  compiler metadata. Twenty compiled and the intended failures in
  17-03, 17-18, 17-19, 17-21 and 17-23 reproduced E0752, E0425,
  E0308, E0599 and E0277 respectively. Examples 17-06, 17-08, 17-13,
  17-20 and 17-22 ran successfully and produced the expected task,
  channel, timeout or stream output. The additional 17-42 example
  printed 1 through 10 and exited. Network-dependent async examples
  were compile-checked but not executed. Other examples outside this
  runtime sample were not rerun. Unreferenced scaffolds 17-27, 17-28,
  17-30 and 17-37 also fail to compile; they are outside the walkthrough.
- The complete guessing game in 02-06 built with locked rand 0.10.1 and
  passed a bounded input run that skipped invalid input and reached the
  win branch. Rust checks used installed stable 1.99.0. Only stable was
  installed in this environment, so exact pinned-channel and platform-
  specific validation were not performed.
- All changed paths since the Chapter 20 baseline are Markdown.
  The protected configuration, CSS, JS, themes, fonts and toolchain
  pin were preserved, and the English worktree stayed clean at the
  checkpoint revision. No external package publishing was performed.

## CI repair after synchronization

- GitHub Actions run 21 (46978297398) failed in doctests and spellcheck;
  both package suites passed. The checkout selected Rust 1.99.1 to build
  trpl, but mdBook starts rustdoc in a temporary directory, where rustup
  fell back to the workflow's Rust 1.85.1 default. Reproduced all 20
  E0514 errors locally. The approved workflow correction selects Rust
  1.99 explicitly for both cargo and the mdBook process tree. The test
  job now reports both compiler and rustdoc versions.
- Reproduced the Aspell failure with CI's Aspell 0.60.8.2 and English
  dictionary. Added the 18 reported valid tokens: Rust identifiers and
  established compatibility fragments, the HTML href attribute, ETAPS,
  Rumbul, and tokens from URL and Cargo wording. The spelling script and
  its settings were unchanged.
- Running the remaining lint steps exposed 14 duplicate IDs in the
  generated print page. Gave chapter summary anchors chapter-specific
  IDs and retained the unambiguous upstream lifetime anchors. The
  ambiguous old fragment aliases were removed from the lifetime page;
  no book-internal links used them or the old summary IDs.
- The corrected full doctest run passed using Rust 1.99.1 and mdBook
  0.4.45. Both package commands passed (37 tools tests and 50 preprocessor
  tests; one pre-existing ignored tools test). ShellCheck 0.11.0, Aspell,
  local-path lint, reference validation, mdBook build, and the upstream
  link checker all passed. The link checker checked 4,707 links with zero
  errors. git diff --check passed.
