<a id="streams"></a>
<a id="streams-futures-in-sequence"></a>

## جریان‌ها، دنباله‌ای از نتایج ناهمگام

در بخش [«ارسال پیام»][17-02-messages]<!-- ignore --> از گیرندهٔ کانال ناهمگام استفاده کردیم. فراخوانی‌های پیاپی متد ناهمگام `recv` به‌مرور دنباله‌ای از عناصر را در اختیارمان می‌گذارند. این نمونه‌ای از الگوی کلی‌تری به نام *جریان* (stream) است. عناصری که به‌تدریج در صف آماده می‌شوند، قطعه‌های داده‌ای که از سامانهٔ فایل می‌خوانیم چون کل مجموعه در حافظه جا نمی‌گیرد، و داده‌هایی که به‌مرور از شبکه می‌رسند، همگی نمونه‌هایی طبیعی از جریان‌اند. انتظار برای عنصر بعدی جریان از راه آینده انجام می‌شود، پس می‌توان آن را با آینده‌های دیگر ترکیب کرد. مثلاً می‌توان رویدادها را دسته‌بندی کرد تا درخواست‌های شبکه بیش از حد زیاد نشوند، برای دنباله‌ای از عملیات طولانی مهلت تعیین کرد یا نرخ پردازش رویدادهای رابط کاربری را محدود کرد تا کار بیهوده انجام نشود.

در فصل ۱۳، در بخش [«صفت `Iterator` و متد `next`»][iterator-trait]<!-- ignore --> هم با دنباله‌ای از عناصر سروکار داشتیم. پیمایشگر و گیرندهٔ کانال ناهمگام دو تفاوت دارند. نخست، پیمایشگر همگام است و گیرندهٔ کانال ناهمگام. دوم، در رابط `Iterator` متد همگام `next` را فراخوانی می‌کنیم، در حالی که برای `trpl::Receiver` از متد ناهمگام `recv` استفاده کردیم. از جنبه‌های دیگر، شباهت این دو رابط تصادفی نیست. جریان شکلی از پیمایش ناهمگام است. گیرندهٔ `trpl::Receiver` به‌طور خاص منتظر پیام می‌ماند، اما رابط عمومی جریان کاربرد گسترده‌تری دارد و مانند `Iterator` عنصر بعدی را می‌دهد. این عنصر در جریان به‌صورت ناهمگام در دسترس قرار می‌گیرد.

به‌دلیل این شباهت، می‌توانیم از هر پیمایشگر یک جریان بسازیم. مانند پیمایشگر، متد `next` را فراخوانی می‌کنیم و سپس با `.await` منتظر خروجی آن می‌مانیم. قطعه‌کد ۱۷-۲۱ این روش را نشان می‌دهد، اما هنوز کامپایل نمی‌شود.

<Listing number="17-21" caption="ساخت جریان از پیمایشگر و چاپ مقادیر آن" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-21/src/main.rs:stream}}
```

</Listing>

کار را با آرایه‌ای از اعداد شروع می‌کنیم و آن را به پیمایشگر تبدیل می‌کنیم. مبدل `map` هنگام پیمایش هر مقدار را دو برابر می‌کند. سپس با `trpl::stream_from_iter` از پیمایشگر یک جریان می‌سازیم و در حلقهٔ `while let` عنصرها را به‌محض آماده شدن دریافت می‌کنیم.

این کد کامپایل نمی‌شود. پیام خطا می‌گوید متد `next` در دسترس نیست:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-21
cargo build
copy only the error output
-->

```text
error[E0599]: no method named `next` found for struct `tokio_stream::iter::Iter` in the current scope
  --> src/main.rs:10:40
   |
10 |         while let Some(value) = stream.next().await {
   |                                        ^^^^
   |
   = help: items from traits can only be used if the trait is in scope
help: the following traits which provide `next` are implemented but not in scope; perhaps you want to import one of them
   |
1  + use crate::trpl::StreamExt;
   |
1  + use futures_util::stream::stream::StreamExt;
   |
1  + use std::iter::Iterator;
   |
1  + use std::str::pattern::Searcher;
   |
help: there is a method `try_next` with a similar name
   |
10 |         while let Some(value) = stream.try_next().await {
   |                                        ~~~~~~~~
```

برای فراخوانی `next` باید صفتی را که آن متد را فراهم می‌کند وارد حوزه کنیم. شاید انتظار داشته باشید این صفت `Stream` باشد، اما متد در `StreamExt` تعریف شده است. پسوند `Ext` کوتاه‌شدهٔ *extension* است و در راست معمولاً برای نام صفتی به کار می‌رود که امکانات صفت دیگری را گسترش می‌دهد.

صفت `Stream` رابطی سطح‌پایین دارد که ویژگی‌های پیمایش و نتیجهٔ ناهمگام را با هم ترکیب می‌کند. `StreamExt` امکانات سطح‌بالاتری روی این رابط فراهم می‌کند، از جمله `next` و متدهای کمکی‌ای شبیه متدهای `Iterator`. در نسخهٔ مبنای این کتاب، `Stream` و `StreamExt` بخشی از کتابخانهٔ استاندارد نیستند، اما بیشتر کریت‌های این زیست‌بوم تعریف‌های مشابهی به کار می‌برند.

برای رفع خطا، مانند قطعه‌کد ۱۷-۲۲، با `use` صفت `trpl::StreamExt` را وارد حوزه می‌کنیم.

<Listing number="17-22" caption="ساخت جریان بر پایهٔ پیمایشگر" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-22/src/main.rs:all}}
```

</Listing>

با این تغییر، کد مطابق انتظار کار می‌کند. اکنون که `StreamExt` در حوزه است، مانند کار با پیمایشگرها، می‌توانیم از متدهای کمکی آن هم استفاده کنیم.

[17-02-messages]: ch17-02-concurrency-with-async.html#message-passing
[iterator-trait]: ch13-02-iterators.html#the-iterator-trait-and-the-next-method
