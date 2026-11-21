<a id="cargo-workspaces"></a>

## فضاهای کاری کارگو

در فصل ۱۲ بسته‌ای ساختیم که یک کریت اجرایی و یک کریت کتابخانه‌ای داشت. با گسترش پروژه شاید کریت کتابخانه‌ای آن‌قدر بزرگ شود که بخواهید بسته را به چند کریت کتابخانه‌ای تقسیم کنید. کارگو با قابلیتی به نام *فضای کاری* (workspace) به مدیریت چند بستهٔ مرتبط که هم‌زمان توسعه می‌یابند کمک می‌کند.

<a id="creating-a-workspace"></a>

### ساخت فضای کاری

فضای کاری مجموعه‌ای از بسته‌هاست که فایل _Cargo.lock_ و پوشهٔ خروجی مشترک دارند. پروژه‌ای با کد ساده می‌سازیم تا تمرکزمان بر ساختار فضای کاری باشد. برای چیدن فضای کاری راه‌های مختلفی هست. اینجا یکی از شکل‌های رایج را می‌بینیم که یک برنامهٔ اجرایی و دو کتابخانه دارد. برنامهٔ اجرایی کار اصلی را انجام می‌دهد و به هر دو کتابخانه وابسته است. یکی تابع `add_one` و دیگری تابع `add_two` را فراهم می‌کند. هر سه کریت عضو یک فضای کاری‌اند. ابتدا پوشهٔ فضای کاری را می‌سازیم:

```console
$ mkdir add
$ cd add
```

سپس در پوشهٔ _add_، فایل _Cargo.toml_ را برای پیکربندی کل فضای کاری می‌سازیم. این فایل بخش `[package]` ندارد و با `[workspace]` آغاز می‌شود که اعضای فضای کاری را در آن مشخص می‌کنیم. برای استفاده از نسخهٔ تازه‌تر الگوریتم حل وابستگی کارگو، مقدار `resolver` را روی `"3"` می‌گذاریم:

<span class="filename">نام فایل: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-01-workspace/add/Cargo.toml}}
```

سپس با `cargo new` در پوشهٔ _add_ کریت اجرایی `adder` را می‌سازیم:

```console
$ cargo new adder
     Created binary (application) `adder` package
      Adding `adder` as member of workspace at `file:///projects/add`
```

وقتی `cargo new` را در فضای کاری اجرا می‌کنیم، کارگو بستهٔ تازه را خودکار به کلید `members` در بخش `[workspace]` فایل _Cargo.toml_ فضای کاری اضافه می‌کند:

```toml
{{#include ../listings/ch14-more-about-cargo/output-only-01-adder-crate/add/Cargo.toml}}
```

اکنون می‌توانیم با `cargo build` فضای کاری را بسازیم. ساختار پوشهٔ _add_ باید چنین باشد:

```text
├── Cargo.lock
├── Cargo.toml
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

فرآورده‌های کامپایل در یک پوشهٔ _target_ در ریشهٔ فضای کاری قرار می‌گیرند. بستهٔ `adder` پوشهٔ _target_ جداگانه ندارد. حتی اگر `cargo build` را از درون پوشهٔ _adder_ اجرا کنیم، خروجی در _add/target_ قرار می‌گیرد. کریت‌های فضای کاری ممکن است به یکدیگر وابسته باشند. اگر هر کریت پوشهٔ خروجی جداگانه‌ای داشت، برای قرار دادن خروجی وابستگی‌هایش در آن پوشه باید کریت‌های دیگر را دوباره کامپایل می‌کرد. پوشهٔ مشترک از ساختِ دوبارهٔ غیرضروری جلوگیری می‌کند.

<a id="creating-the-second-package-in-the-workspace"></a>

### ساخت بستهٔ دوم در فضای کاری

اکنون بستهٔ دیگری به نام `add_one` به فضای کاری اضافه می‌کنیم. کریت کتابخانه‌ای آن را چنین بسازید:

```console
$ cargo new add_one --lib
     Created library `add_one` package
      Adding `add_one` as member of workspace at `file:///projects/add`
```

مسیر _add_one_ اکنون در فهرست `members` فایل _Cargo.toml_ ریشه قرار دارد:

<span class="filename">نام فایل: Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/Cargo.toml}}
```

پوشهٔ _add_ اکنون باید چنین باشد:

```text
├── Cargo.lock
├── Cargo.toml
├── add_one
│   ├── Cargo.toml
│   └── src
│       └── lib.rs
├── adder
│   ├── Cargo.toml
│   └── src
│       └── main.rs
└── target
```

در _add_one/src/lib.rs_ تابع `add_one` را اضافه می‌کنیم:

<span class="filename">نام فایل: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/add_one/src/lib.rs}}
```

حالا بستهٔ اجرایی `adder` می‌تواند به بستهٔ کتابخانه‌ای `add_one` وابسته شود. ابتدا وابستگی مسیری به `add_one` را در _adder/Cargo.toml_ می‌نویسیم:

<span class="filename">نام فایل: adder/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-02-workspace-with-two-crates/add/adder/Cargo.toml:6:7}}
```

عضویت در فضای کاری به‌خودی‌خود وابستگی ایجاد نمی‌کند. رابطهٔ وابستگی بسته‌ها را باید صریح بنویسیم.

سپس از تابع `add_one` در کریت `adder` استفاده می‌کنیم. فایل _adder/src/main.rs_ را باز کنید و مانند قطعه‌کد ۱۴-۷ فراخوانی تابع `add_one` را به `main` اضافه کنید.

<Listing number="14-7" file-name="adder/src/main.rs" caption="استفاده از کریت کتابخانه‌ای add_one در کریت adder">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-07/add/adder/src/main.rs}}
```

</Listing>

با `cargo build` از ریشهٔ _add_ فضای کاری را می‌سازیم:

```console
$ cargo build
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.22s
```

برای اجرای برنامه از پوشهٔ _add_ می‌توانیم با گزینهٔ `-p` در `cargo run` نام بستهٔ مورد نظر را مشخص کنیم:

```console
$ cargo run -p adder
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running `target/debug/adder`
Hello, world! 10 plus one is 11!
```

این فرمان کد _adder/src/main.rs_ را اجرا می‌کند که به کریت `add_one` وابسته است.

<a id="depending-on-an-external-package-in-a-workspace"></a>
<a id="depending-on-an-external-package"></a>

### وابستگی به بسته‌ای بیرون از فضای کاری

فضای کاری یک فایل _Cargo.lock_ در ریشه دارد. کارگو وابستگی‌های همهٔ اعضا را با هم حل می‌کند. اگر `rand` را با الزام‌های سازگار به _adder/Cargo.toml_ و _add_one/Cargo.toml_ اضافه کنیم، کارگو یک نسخه از `rand` را برای هر دو انتخاب و در فایل قفل مشترک ثبت می‌کند. اشتراک نسخه به سازگاری اعضا کمک می‌کند. ابتدا `rand` را به بخش `[dependencies]` فایل _add_one/Cargo.toml_ اضافه می‌کنیم تا در کریت `add_one` در دسترس باشد:

<span class="filename">نام فایل: add_one/Cargo.toml</span>

```toml
{{#include ../listings/ch14-more-about-cargo/no-listing-03-workspace-with-external-dependency/add/add_one/Cargo.toml:6:7}}
```

حالا می‌توانیم `use rand;` را به _add_one/src/lib.rs_ اضافه کنیم. با اجرای `cargo build` در _add_، کارگو `rand` را دریافت و کامپایل می‌کند. چون از نام واردشده استفاده نمی‌کنیم، کامپایلر یک هشدار می‌دهد:

```console
$ cargo build
    Updating crates.io index
  Downloaded rand v0.10.1
   --snip--
   Compiling rand v0.10.1
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
warning: unused import: `rand`
 --> add_one/src/lib.rs:1:5
  |
1 | use rand;
  |     ^^^^
  |
  = note: `#[warn(unused_imports)]` (part of `#[warn(unused)]`) on by default

warning: `add_one` (lib) generated 1 warning (run `cargo fix --lib -p add_one` to apply 1 suggestion)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.95s
```

اکنون _Cargo.lock_ ریشه، وابستگی `add_one` به `rand` را ثبت کرده است. برای استفاده از `rand` در بسته‌های دیگر همین فضای کاری باید آن را در فایل _Cargo.toml_ هر بسته هم اعلان کنیم. مثلاً اگر `use rand;` را در _adder/src/main.rs_ بنویسیم، خطا می‌گیریم:

```console
$ cargo build
  --snip--
   Compiling adder v0.1.0 (file:///projects/add/adder)
error[E0432]: unresolved import `rand`
 --> adder/src/main.rs:2:5
  |
2 | use rand;
  |     ^^^^ no external crate `rand`
```

برای رفع خطا، `rand` را به وابستگی‌های _Cargo.toml_ بستهٔ `adder` اضافه کنید. با ساخت `adder`، فایل _Cargo.lock_ وابستگی تازه را برای آن ثبت می‌کند و نسخهٔ دیگری از `rand` دریافت نمی‌شود. تا وقتی الزام‌های نسخه سازگار باشند، کارگو همان نسخه را برای همهٔ اعضای وابسته انتخاب می‌کند. این کار در فضا صرفه‌جویی می‌کند و به سازگاری کریت‌ها کمک می‌کند.

اگر اعضا نسخه‌های ناسازگاری از وابستگی مشترکی بخواهند، کارگو نیاز هر یک را جداگانه برآورده می‌کند و می‌کوشد تا حد امکان نسخه‌های کمتری به کار ببرد.

<a id="adding-a-test-to-a-workspace"></a>

### افزودن آزمون به فضای کاری

در کریت `add_one` آزمونی برای تابع `add_one::add_one` اضافه می‌کنیم:

<span class="filename">نام فایل: add_one/src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch14-more-about-cargo/no-listing-04-workspace-with-tests/add/add_one/src/lib.rs}}
```

حالا `cargo test` را در ریشهٔ _add_ اجرا کنید. در فضای کاری با این ساختار، آزمون‌های همهٔ اعضا اجرا می‌شوند:

```console
$ cargo test
   Compiling add_one v0.1.0 (file:///projects/add/add_one)
   Compiling adder v0.1.0 (file:///projects/add/adder)
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.20s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

     Running unittests src/main.rs (target/debug/deps/adder-3a47283c568d2b6a)

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

بخش اول گزارش نشان می‌دهد آزمون `it_works` در کریت `add_one` موفق بوده است. بخش بعد نشان می‌دهد در کریت `adder` آزمونی پیدا نشده است. بخش پایانی هم نشان می‌دهد `add_one` آزمون مستندات ندارد.

برای اجرای آزمون‌های یک بستهٔ مشخص از ریشهٔ فضای کاری، گزینهٔ `-p` و نام بسته را می‌دهیم:

```console
$ cargo test -p add_one
    Finished `test` profile [unoptimized + debuginfo] target(s) in 0.00s
     Running unittests src/lib.rs (target/debug/deps/add_one-93c49ee75dc46543)

running 1 test
test tests::it_works ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s

   Doc-tests add_one

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

خروجی نشان می‌دهد کارگو فقط آزمون‌های `add_one` را اجرا کرده است.

برای انتشار کریت‌های فضای کاری در [crates.io](https://crates.io/)<!-- ignore -->، هر کریت باید جداگانه منتشر شود. مانند `cargo test`، برای انتخاب بسته‌ای مشخص می‌توانیم از `-p` و نام آن استفاده کنیم.

برای تمرین، کریت `add_two` را به همان شیوهٔ `add_one` به فضای کاری اضافه کنید.

با بزرگ‌تر شدن پروژه، فضای کاری کمک می‌کند با بخش‌هایی کوچک‌تر و قابل‌فهم‌تر کار کنید. نگه داشتن کریت‌ها در یک فضای کاری هماهنگی میان آن‌ها را هم آسان‌تر می‌کند، به‌ویژه اگر اغلب هم‌زمان تغییر کنند.
