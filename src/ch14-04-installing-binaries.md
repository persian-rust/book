<a id="installing-binaries-from-cratesio-with-cargo-install"></a>
<a id="installing-binaries-with-cargo-install"></a>

## نصب برنامه‌های اجرایی با `cargo install`

با `cargo install` می‌توانید کریت‌های اجرایی را روی سیستم خود نصب و اجرا کنید. این فرمان برای نصب آسان ابزارهایی است که دیگر برنامه‌نویسان راست در [crates.io](https://crates.io/)<!-- ignore --> منتشر کرده‌اند. مدیریت بسته‌های سیستم وظیفهٔ دیگری است. فقط بسته‌هایی را می‌توان نصب کرد که هدف اجرایی (binary target) داشته باشند. هدف اجرایی برنامه‌ای قابل اجراست که از فایلی مانند _src/main.rs_ یا فایل دیگری که به‌عنوان هدف اجرایی مشخص کرده‌ایم ساخته می‌شود. هدف کتابخانه‌ای به‌تنهایی اجرا نمی‌شود و برای استفاده در برنامه‌های دیگر مناسب است. فایل README معمولاً مشخص می‌کند که کریت کتابخانه است، هدف اجرایی دارد یا هر دو را دارد.

`cargo install` همهٔ فایل‌های اجرایی را در پوشهٔ _bin_ ریشهٔ نصب می‌گذارد. اگر راست را با _rustup.rs_ نصب کرده‌اید و تنظیمات سفارشی ندارید، این پوشه `$HOME/.cargo/bin` است. برای فراخوانی برنامه‌هایی که با `cargo install` نصب کرده‌اید، مطمئن شوید این پوشه در `$PATH` قرار دارد.

در فصل ۱۲ با `ripgrep` آشنا شدیم که پیاده‌سازی ابزار جست‌وجوی `grep` به زبان راست است. برای نصب آن می‌توانیم این فرمان را اجرا کنیم:

```console
$ cargo install ripgrep
    Updating crates.io index
  Downloaded ripgrep v14.1.1
  Downloaded 1 crate (213.6 KB) in 0.40s
  Installing ripgrep v14.1.1
--snip--
   Compiling grep v0.3.2
    Finished `release` profile [optimized + debuginfo] target(s) in 6.73s
  Installing ~/.cargo/bin/rg
   Installed package `ripgrep v14.1.1` (executable `rg`)
```

سطر یکی‌مانده‌به‌آخر خروجی مسیر و نام فایل نصب‌شده را نشان می‌دهد. نام برنامهٔ اجرایی `ripgrep` برابر با `rg` است. اگر پوشهٔ نصب در `$PATH` باشد، با `rg --help` می‌توانید راهنما را ببینید و از این ابزار سریعِ نوشته‌شده با راست برای جست‌وجو در فایل‌ها استفاده کنید.
