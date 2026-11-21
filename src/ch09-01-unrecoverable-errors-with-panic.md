<a id="unrecoverable-errors-with-panic"></a>
<a id="خطاهای-غیرقابل-بازیابی-با-panic"></a>

## خطاهای بازیابی‌ناپذیر با `panic!`

گاهی کد به وضعیتی می‌رسد که راهی برای ادامهٔ آن نیست.
در این موارد Rust ماکروی `panic!` را دارد. panic می‌تواند
در پی عملی مانند دسترسی خارج از بازهٔ آرایه رخ دهد یا با
فراخوانی صریح ماکروی `panic!` آغاز شود. در هر دو حالت،
رفتار پیش‌فرض چاپ پیام خطا، بازکردن پشته، پاک‌سازی و پایان
اجراست. با یک متغیر محیطی می‌توانید هنگام panic پشتهٔ
فراخوانی را هم ببینید تا یافتن منشأ آن آسان‌تر شود.

> ### بازکردن پشته یا توقف فوری در واکنش به panic
>
> به‌طور پیش‌فرض، هنگام panic فرایند *بازکردن پشته*
> (unwinding) آغاز می‌شود. Rust در پشتهٔ فراخوانی عقب
> می‌رود و داده‌های هر تابع را که به آن می‌رسد پاک‌سازی
> می‌کند. این کار هزینه دارد. برای همین می‌توانید به‌جای
> آن *توقف فوری* (abort) را انتخاب کنید که برنامه را
> بدون این پاک‌سازی پایان می‌دهد.
>
> در این حالت، سیستم‌عامل حافظهٔ برنامه را پس می‌گیرد.
> اگر لازم است فایل دودویی تا حد ممکن کوچک باشد، می‌توانید
> با افزودن `panic = 'abort'` به بخش نمایهٔ مناسب در
> _Cargo.toml_، توقف فوری را جایگزین بازکردن پشته کنید.
> مثلاً برای توقف فوری در نمایهٔ انتشار، چنین بنویسید:
>
> ```toml
> [profile.release]
> panic = 'abort'
> ```

فراخوانی `panic!` را در برنامه‌ای ساده امتحان کنیم.

<Listing file-name="src/main.rs">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-01-panic/src/main.rs}}
```

</Listing>

پس از اجرا خروجی‌ای شبیه این می‌بینید.

```console
{{#include ../listings/ch09-error-handling/no-listing-01-panic/output.txt}}
```

فراخوانی `panic!` باعث چاپ پیام خطا در دو خط پایانی می‌شود.
خط نخست محل وقوع panic در کد منبع را نشان می‌دهد و پیام
panic هم در خروجی آمده است. `src/main.rs:2:5` یعنی سطر دوم،
ستون پنجم فایل _src/main.rs_.

اینجا آن سطر در کد خودمان است و در همان‌جا فراخوانی ماکرو را
می‌بینیم. گاهی `panic!` در کدی فراخوانی می‌شود که برنامهٔ
ما آن را صدا زده است. در آن صورت، نام فایل و شمارهٔ سطر
به محل فراخوانی ماکرو در کد دیگران اشاره می‌کنند، نه به
سطر کد ما که سرانجام باعث آن شده است.

<a id="using-a-panic-backtrace"></a>

برای یافتن بخشی از کد خودمان که مشکل را ایجاد کرده،
می‌توانیم از رد فراخوانی‌ها (backtrace) استفاده کنیم.
در نمونهٔ بعد، برنامه مستقیماً ماکرو را فرا نمی‌خواند.
اشکالی در کد ما باعث panic در کتابخانه می‌شود. در
مثال ۹-۱ می‌کوشیم به بردار با اندیسی بیرون از بازهٔ
معتبر دسترسی پیدا کنیم.

<Listing number="9-1" file-name="src/main.rs" caption="دسترسی پس از انتهای بردار که باعث panic می‌شود">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-01/src/main.rs}}
```

</Listing>

به‌دنبال عنصر صدم برداریم. چون اندیس از صفر آغاز
می‌شود، اندیس آن ۹۹ است. بردار فقط سه عنصر دارد و
Rust دچار panic می‌شود. `[]` قرار است عنصری به دست
دهد، اما برای چنین اندیسی عنصری وجود ندارد.

در C، خواندن پس از انتهای ساختار داده رفتار
تعریف‌نشده دارد. ممکن است محتوای نشانی متناظر را
بخوانید، هرچند حافظه متعلق به آن ساختار نباشد.
به این وضعیت *خواندن فراتر از بافر* (buffer overread)
می‌گویند. اگر مهاجمی بتواند اندیس را تغییر دهد،
ممکن است داده‌های خارج از ساختار را که نباید در
دسترسش باشند بخواند و برنامه آسیب‌پذیر شود.

Rust برای جلوگیری از این مشکل، تلاش برای خواندن
عنصری با اندیس ناموجود را متوقف می‌کند. این را
امتحان کنید.

```console
{{#include ../listings/ch09-error-handling/listing-09-01/output.txt}}
```

پیام به سطر ۴ فایل _main.rs_ اشاره می‌کند که در آن
به اندیس `99` بردار `v` دسترسی می‌خواهیم.

خط `note:` می‌گوید برای دیدن رد فراخوانی‌ها می‌توان
`RUST_BACKTRACE` را تنظیم کرد. رد فراخوانی‌ها فهرست
توابعی است که اجرا را به نقطهٔ خطا رسانده‌اند. از بالای
فهرست شروع کنید و پیش بروید تا به نخستین فایل کد خودتان
برسید. بررسی مشکل را از آنجا آغاز کنید. سطرهای بالاتر
کدی را نشان می‌دهند که کد شما فراخوانده و سطرهای پایین‌تر
کدی را که کد شما را فراخوانده است. ممکن است در این میان
کد هستهٔ Rust، کتابخانهٔ استاندارد یا crateهای مورد استفاده
را ببینید. `RUST_BACKTRACE` را روی مقداری غیر از `0`
بگذارید. مثال ۹-۲ خروجی‌ای شبیه آنچه می‌بینید نشان می‌دهد.

<!-- manual-regeneration
cd listings/ch09-error-handling/listing-09-01
RUST_BACKTRACE=1 cargo run
copy the backtrace output below
check the backtrace number mentioned in the text below the listing
-->

<Listing number="9-2" caption="رد فراخوانی‌ها هنگام panic با تنظیم `RUST_BACKTRACE`">

```console
$ RUST_BACKTRACE=1 cargo run
thread 'main' panicked at src/main.rs:4:6:
index out of bounds: the len is 3 but the index is 99
stack backtrace:
   0: rust_begin_unwind
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/std/src/panicking.rs:692:5
   1: core::panicking::panic_fmt
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:75:14
   2: core::panicking::panic_bounds_check
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:273:5
   3: <usize as core::slice::index::SliceIndex<[T]>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:274:10
   4: core::slice::index::<impl core::ops::index::Index<I> for [T]>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:16:9
   5: <alloc::vec::Vec<T,A> as core::ops::index::Index<I>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/alloc/src/vec/mod.rs:3361:9
   6: panic::main
             at ./src/main.rs:4:6
   7: core::ops::function::FnOnce::call_once
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5
note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
```

</Listing>

خروجی دقیق به سیستم‌عامل و نسخهٔ Rust بستگی دارد. برای
دیدن این سطح از جزئیات، نمادهای اشکال‌زدایی باید فعال
باشند. هنگام اجرای `cargo build` یا `cargo run` بدون
`--release`، مانند این مثال، این نمادها به‌طور پیش‌فرض
فعال‌اند.

در مثال ۹-۲، قاب شمارهٔ ۶ به سطر ۴ فایل _src/main.rs_
اشاره می‌کند که مشکل در آن رخ داده است. برای رفع panic،
بررسی را از نخستین قابی آغاز کنید که یکی از فایل‌های
پروژهٔ خودتان را نشان می‌دهد. در مثال ۹-۱ عمداً کدی
نوشتیم که دچار panic شود و راه رفع آن، درخواست نکردن
عنصر خارج از بازه است. اگر بعداً در کدتان panic رخ داد،
ببینید کدام عملیات با چه مقدارهایی آن را ایجاد کرده و
کد باید در آن وضعیت چه رفتاری داشته باشد.

در بخش [«چه وقت از `panic!` استفاده کنیم؟»][to-panic-or-not-to-panic]<!-- ignore -->
به کاربرد مناسب این ماکرو برمی‌گردیم. در بخش بعد، بازیابی
از خطا با `Result` را بررسی می‌کنیم.

[to-panic-or-not-to-panic]: ch09-03-to-panic-or-not-to-panic.html#to-panic-or-not-to-panic
