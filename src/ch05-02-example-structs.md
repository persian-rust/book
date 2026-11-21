<a id="an-example-program-using-structs"></a>

## برنامه‌ای نمونه با ساختارها

برای اینکه بدانیم ساختار کجا به کار می‌آید، برنامه‌ای می‌نویسیم
که مساحت مستطیل را حساب کند. ابتدا از متغیرهای جداگانه
استفاده می‌کنیم و سپس برنامه را بازآرایی می‌کنیم تا از ساختار
استفاده کند.

با Cargo پروژهٔ دودویی تازه‌ای به نام _rectangles_ بسازید.
برنامه عرض و ارتفاع مستطیل را بر حسب پیکسل می‌گیرد و مساحت
آن را حساب می‌کند. مثال ۵-۸ یک راه انجام این کار را در فایل
_src/main.rs_ پروژه نشان می‌دهد.

<Listing number="5-8" file-name="src/main.rs" caption="محاسبهٔ مساحت مستطیل با متغیرهای جداگانهٔ عرض و ارتفاع">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:all}}
```

</Listing>

برنامه را با `cargo run` اجرا کنید.

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/output.txt}}
```

تابع `area` هر دو بُعد را می‌گیرد و مساحت را حساب می‌کند، اما
می‌توانیم کد را روشن‌تر و خواناتر کنیم.

مشکل در امضای `area` پیداست.

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:here}}
```

این تابع مساحت یک مستطیل را حساب می‌کند، اما دو پارامتر
دارد و هیچ جای برنامه ارتباط آن دو را نشان نمی‌دهد. اگر عرض
و ارتفاع را کنار هم بگذاریم، خواندن و نگه‌داری کد آسان‌تر
می‌شود. یک راه انجام این کار در [بخش چندتایی‌ها][the-tuple-type]<!-- ignore -->
از فصل ۳ آمده است.

<a id="refactoring-with-tuples"></a>

### بازآرایی با چندتایی‌ها

مثال ۵-۹ نسخهٔ دیگری از برنامه است که از چندتایی استفاده می‌کند.

<Listing number="5-9" file-name="src/main.rs" caption="مشخص کردن عرض و ارتفاع مستطیل با یک چندتایی">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-09/src/main.rs}}
```

</Listing>

چندتایی به داده‌ها ساختار می‌دهد و حالا فقط یک آرگومان می‌دهیم.
از سوی دیگر، عناصر چندتایی نام ندارند و باید با اندیس به آن‌ها
دسترسی پیدا کنیم. این کار فهم محاسبه را دشوارتر می‌کند.

جابه‌جا شدن عرض و ارتفاع در محاسبهٔ مساحت اثری ندارد، اما هنگام
رسم مستطیل روی صفحه مهم است. باید به یاد داشته باشیم که عرض
در اندیس `0` و ارتفاع در اندیس `1` قرار دارد. برای کسی که
بعداً از کد استفاده می‌کند، فهمیدن و به خاطر سپردن این ترتیب
دشوارتر است. چون کد معنای داده‌ها را روشن نمی‌کند، احتمال
اشتباه بیشتر می‌شود.

<a id="refactoring-with-structs-adding-more-meaning"></a>
<a id="refactoring-with-structs"></a>

### بازآرایی با ساختارها

ساختار به ما امکان می‌دهد با نام‌گذاری داده‌ها معنای آن‌ها را
روشن کنیم. در مثال ۵-۱۰، چندتایی را به ساختاری تبدیل می‌کنیم
که هم خودش نام دارد و هم هر جزء آن.

<Listing number="5-10" file-name="src/main.rs" caption="تعریف ساختار `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-10/src/main.rs}}
```

</Listing>

ساختاری به نام `Rectangle` تعریف کرده‌ایم. میان آکولادها،
دو فیلد `width` و `height` را از نوع `u32` تعریف می‌کنیم.
سپس در `main`، نمونه‌ای از `Rectangle` با عرض `30` و
ارتفاع `50` می‌سازیم.

تابع `area` اکنون یک پارامتر به نام `rectangle` دارد
که ارجاعی تغییرناپذیر به نمونه‌ای از `Rectangle` است.
همان‌طور که در فصل ۴ دیدیم، می‌خواهیم ساختار را قرض بگیریم
تا `main` مالک بماند و همچنان بتواند از `rect1` استفاده
کند. به همین دلیل در امضای تابع و در محل فراخوانی از `&`
استفاده می‌کنیم.

`area` فیلدهای `width` و `height` را از نمونهٔ
`Rectangle` می‌خواند. این دسترسی از طریق ارجاع مالکیت
فیلدها را منتقل نمی‌کند. برای همین، قرض گرفتن ساختارها
رایج است. امضای تابع اکنون مقصودمان را روشن می‌کند:
محاسبهٔ مساحت `Rectangle` با عرض و ارتفاعش. نام فیلدها
هم ارتباط دو بُعد و هم معنای هر یک را بهتر از اندیس‌های
`0` و `1` نشان می‌دهند.

<a id="adding-useful-functionality-with-derived-traits"></a>
<a id="adding-functionality-with-derived-traits"></a>

### افزودن قابلیت با صفت‌های مشتق‌شده

هنگام اشکال‌زدایی، دیدن مقدار همهٔ فیلدهای یک نمونهٔ
`Rectangle` مفید است. در مثال ۵-۱۱ همان ماکروی
[`println!`][println]<!-- ignore --> فصل‌های پیشین را
امتحان می‌کنیم. این کد کامپایل نمی‌شود.

<Listing number="5-11" file-name="src/main.rs" caption="تلاش برای چاپ نمونه‌ای از `Rectangle`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/src/main.rs}}
```

</Listing>

پیام اصلی خطای کامپایل چنین است.

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:3}}
```

ماکروی `println!` می‌تواند خروجی را به روش‌های مختلف قالب‌بندی
کند. جای‌نگهدار معمولی `{}` از قالب `Display` استفاده می‌کند
که برای نمایش مستقیم به کاربر است. نوع‌های پایه‌ای که تا اینجا
دیده‌ایم `Display` را پیاده‌سازی می‌کنند، چون نمایش معمول
مقداری مانند `1` روشن است. برای ساختارها انتخاب‌های بیشتری داریم.
آیا فیلدها با ویرگول جدا شوند؟ آیا آکولادها هم چاپ شوند؟ آیا
همهٔ فیلدها نمایش داده شوند؟ Rust انتخاب ما را حدس نمی‌زند،
پس ساختارها پیاده‌سازی پیش‌فرض `Display` برای استفاده در
`println!` با `{}` ندارند.

در ادامهٔ پیام خطا این راهنمایی را می‌بینیم.

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:9:10}}
```

آن را امتحان می‌کنیم. فراخوانی ماکرو به شکل
`println!("rect1 is {rect1:?}");` درمی‌آید. مشخص‌کنندهٔ `:?`
درون آکولادها، قالب `Debug` را انتخاب می‌کند. صفت `Debug`
امکان چاپ ساختار به شکلی مناسب برای توسعه‌دهندگان را می‌دهد
تا هنگام اشکال‌زدایی مقدار آن را ببینند.

با این تغییر هم کامپایل هنوز خطا می‌دهد.

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:3}}
```

این بار هم کامپایلر راهنمایی می‌کند.

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:9:10}}
```

Rust امکانات چاپ اطلاعات اشکال‌زدایی را دارد، اما برای
ساختارمان باید صریحاً آن را فعال کنیم. در مثال ۵-۱۲،
*نشانهٔ بیرونی* (outer attribute) `#[derive(Debug)]` را درست پیش از تعریف ساختار
می‌گذاریم.

<Listing number="5-12" file-name="src/main.rs" caption="مشتق کردن `Debug` و چاپ نمونهٔ `Rectangle` با قالب اشکال‌زدایی">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/src/main.rs}}
```

</Listing>

برنامه حالا بدون خطا اجرا می‌شود و این خروجی را می‌دهد.

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/output.txt}}
```

خروجی ساده است، اما مقدار همهٔ فیلدهای نمونه را نشان می‌دهد
و در اشکال‌زدایی به کار می‌آید. برای ساختارهای بزرگ‌تر، شکل
خواناتری هم داریم. کافی است در رشتهٔ قالب `println!`
به‌جای `{:?}` از `{:#?}` استفاده کنیم. در این نمونه، نتیجه
چنین است.

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-02-pretty-debug/output.txt}}
```

راه دیگری برای چاپ مقدار با قالب `Debug` ماکروی
[`dbg!`][dbg]<!-- ignore --> است. این ماکرو مالکیت حاصل
عبارت را می‌گیرد، در حالی که `println!` از ارجاع استفاده
می‌کند. `dbg!` نام فایل، شمارهٔ خط فراخوانی و مقدار حاصل
را چاپ می‌کند و سپس مالکیت آن مقدار را برمی‌گرداند.

> نکته: `dbg!` در جریان خطای استاندارد (`stderr`) می‌نویسد
> و `println!` در جریان خروجی استاندارد (`stdout`).
> در بخش [«هدایت خطاها به خطای استاندارد» از فصل ۱۲][err]<!-- ignore -->
> این دو جریان را دقیق‌تر بررسی می‌کنیم.

در نمونهٔ زیر، هم مقدار فیلد `width` و هم مقدار کل ساختار
در `rect1` را می‌خواهیم ببینیم.

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/src/main.rs}}
```

می‌توانیم عبارت `30 * scale` را به `dbg!` بدهیم. چون ماکرو
مالکیت حاصل را پس می‌دهد، فیلد `width` همان مقداری را می‌گیرد
که بدون `dbg!` می‌گرفت. در فراخوانی بعدی نمی‌خواهیم مالکیت
`rect1` را به ماکرو بدهیم، پس به آن ارجاع می‌دهیم. خروجی
نمونه چنین است.

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/output.txt}}
```

بخش نخست خروجی از خط ۱۰ فایل _src/main.rs_ می‌آید که در آن
حاصل `30 * scale`، یعنی `60`، را بررسی می‌کنیم. قالب
`Debug` برای اعداد صحیح فقط خود مقدار را چاپ می‌کند. فراخوانی
خط ۱۴ مقدار `&rect1` را با قالب خوانای `Debug` برای نوع
`Rectangle` نشان می‌دهد. `dbg!` برای فهمیدن رفتار کد
بسیار مفید است.

Rust صفت‌های دیگری هم دارد که می‌توان با نشانهٔ `derive`
برای نوع‌های سفارشی پیاده‌سازی کرد. فهرست این صفت‌ها و رفتارشان
در [ضمیمهٔ ج][app-c]<!-- ignore --> آمده است. در فصل ۱۰ می‌بینیم
چگونه آن‌ها را با رفتار دلخواه پیاده‌سازی کنیم و چگونه صفتی تازه
بسازیم. برای دیگر نشانه‌ها به
[بخش «نشانه‌ها» در مرجع Rust][attributes] مراجعه کنید.

تابع `area` فقط مساحت مستطیل را حساب می‌کند. چون با هیچ نوع
دیگری کار نمی‌کند، بهتر است این رفتار را مستقیماً به
`Rectangle` پیوند دهیم. در بخش بعد، تابع را به متد `area`
برای نوع `Rectangle` تبدیل می‌کنیم.

[the-tuple-type]: ch03-02-data-types.html#the-tuple-type
[app-c]: appendix-03-derivable-traits.md
[println]: https://doc.rust-lang.org/std/macro.println.html
[dbg]: https://doc.rust-lang.org/std/macro.dbg.html
[err]: ch12-06-writing-to-stderr-instead-of-stdout.html
[attributes]: https://doc.rust-lang.org/reference/attributes.html
