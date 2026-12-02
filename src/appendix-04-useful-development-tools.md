<a id="appendix-d-useful-development-tools"></a>

## ضمیمهٔ د: ابزارهای مفید توسعه

این ضمیمه چند ابزار مفید پروژهٔ راست را معرفی می‌کند. قالب‌بندی خودکار کد، اعمال سریع اصلاح‌های پیشنهادی کامپایلر، تحلیل ایستای کد و اتصال این ابزارها به محیط توسعه را بررسی می‌کنیم.

<a id="automatic-formatting-with-rustfmt"></a>

### قالب‌بندی خودکار با `rustfmt`

ابزار `rustfmt` قالب کد را با سبک رایج جامعهٔ راست هماهنگ می‌کند. در بسیاری از پروژه‌های مشارکتی، همه کدشان را با همین ابزار قالب‌بندی می‌کنند تا دربارهٔ سبک نوشتن کد اختلافی پیش نیاید.

در نصب معمول راست، `rustfmt` به‌طور پیش‌فرض ارائه می‌شود و به هر دو فرمان `rustfmt` و `cargo-fmt` دسترسی دارید. تفاوت این دو شبیه تفاوت `rustc` و `cargo` است. `rustfmt` کنترل دقیق‌تری می‌دهد و `cargo-fmt` قراردادهای پروژه‌هایی را می‌شناسد که با Cargo اداره می‌شوند. برای قالب‌بندی یک پروژهٔ Cargo، این دستور را اجرا کنید:

```console
$ cargo fmt
```

این دستور کد راستِ کریت جاری را دوباره قالب‌بندی می‌کند. انتظار می‌رود فقط سبک نوشتاری عوض شود و معنای کد ثابت بماند. برای اطلاعات بیشتر، [مستندات rustfmt][rustfmt] را ببینید.

<a id="fix-your-code-with-rustfix"></a>

### اصلاح کد با `rustfix`

ابزار `rustfix` همراه راست ارائه می‌شود و می‌تواند اصلاح‌هایی را خودکار اعمال کند که کامپایلر با اطمینان پیشنهاد می‌دهد. احتمالاً پیش‌تر هشدارهای کامپایلر را دیده‌اید. برای نمونه، این کد را در نظر بگیرید:

<span class="filename">نام فایل: src/main.rs</span>

```rust
fn main() {
    let mut x = 42;
    println!("{x}");
}
```

متغیر `x` را تغییرپذیر تعریف کرده‌ایم، اما هیچ‌گاه آن را تغییر نمی‌دهیم. کامپایلر دربارهٔ این موضوع هشدار می‌دهد:

```console
$ cargo build
   Compiling myprogram v0.1.0 (file:///projects/myprogram)
warning: variable does not need to be mutable
 --> src/main.rs:2:9
  |
2 |     let mut x = 42;
  |         ----^
  |         |
  |         help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` on by default
```

هشدار پیشنهاد می‌کند کلیدواژهٔ `mut` را حذف کنیم. با اجرای `cargo fix`، ابزار `rustfix` این پیشنهاد را خودکار اعمال می‌کند:

```console
$ cargo fix
    Checking myprogram v0.1.0 (file:///projects/myprogram)
      Fixing src/main.rs (1 fix)
    Finished dev [unoptimized + debuginfo] target(s) in 0.59s
```

اگر دوباره *src/main.rs* را باز کنیم، می‌بینیم `cargo fix` کد را تغییر داده است:

<span class="filename">نام فایل: src/main.rs</span>

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

متغیر `x` اکنون تغییرناپذیر است و هشدار دیگر ظاهر نمی‌شود.

از `cargo fix` برای ارتقای کد از یک ویرایش راست به ویرایش دیگر هم می‌توانید استفاده کنید. در [ضمیمهٔ هـ][editions] با ویرایش‌ها آشنا می‌شوید.

<a id="more-lints-with-clippy"></a>

### بررسی‌های بیشتر با Clippy

ابزار Clippy مجموعه‌ای از بررسی‌های ایستا (lint) است که به یافتن اشتباه‌های رایج و بهبود کد راست کمک می‌کند. Clippy همراه نصب استاندارد راست ارائه می‌شود.

برای اجرای بررسی‌های Clippy روی یک پروژهٔ Cargo، این دستور را اجرا کنید:

```console
$ cargo clippy
```

فرض کنید برنامه‌ای می‌نویسید که مانند این مثال از مقدار تقریبی یک ثابت ریاضی، مثلاً عدد پی، استفاده می‌کند:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = 3.1415;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

اجرای `cargo clippy` روی این پروژه خطای زیر را گزارش می‌دهد:

```text
error: approximate value of `f{32, 64}::consts::PI` found
 --> src/main.rs:2:13
  |
2 |     let x = 3.1415;
  |             ^^^^^^
  |
  = note: `#[deny(clippy::approx_constant)]` on by default
  = help: consider using the constant directly
  = help: for further information visit https://rust-lang.github.io/rust-clippy/master/index.html#approx_constant
```

این خطا می‌گوید راست از قبل ثابت دقیق‌تری به‌نام `PI` دارد و اگر از آن استفاده کنید، محاسبه دقیق‌تر خواهد شد. بنابراین می‌توانید کد را طوری تغییر دهید که از ثابت `PI` استفاده کند.

Clippy برای کد زیر خطا یا هشداری گزارش نمی‌دهد:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = std::f64::consts::PI;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

برای اطلاعات بیشتر، [مستندات Clippy][clippy] را ببینید.

<a id="ide-integration-using-rust-analyzer"></a>

### اتصال به محیط توسعه با `rust-analyzer`

جامعهٔ راست برای یکپارچه‌سازی با محیط توسعه (IDE)، [`rust-analyzer`][rust-analyzer] را پیشنهاد می‌کند. این ابزار مجموعه‌ای از قابلیت‌های مبتنی بر تحلیل کد است و از [پروتکل سرور زبان][lsp] استفاده می‌کند. این پروتکل شیوهٔ ارتباط محیط توسعه با ابزارهای زبان برنامه‌نویسی را مشخص می‌کند. نرم‌افزارهای مختلف، مانند [افزونهٔ rust-analyzer برای Visual Studio Code][vscode]، می‌توانند با این ابزار کار کنند.

دستورالعمل نصب را در [وبگاه پروژهٔ `rust-analyzer`][rust-analyzer] بخوانید و سپس پشتیبانی از سرور زبان را در محیط توسعهٔ خود نصب کنید. با این کار، امکاناتی مانند تکمیل خودکار کد، رفتن به محل تعریف و نمایش خطا در همان سطر در دسترس خواهند بود.

[rustfmt]: https://github.com/rust-lang/rustfmt
[editions]: appendix-05-editions.md
[clippy]: https://github.com/rust-lang/rust-clippy
[rust-analyzer]: https://rust-analyzer.github.io
[lsp]: https://microsoft.github.io/language-server-protocol/
[vscode]: https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer
