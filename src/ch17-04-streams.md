<a id="streams"></a>

## جریان‌ها، توالی futureها در طول زمان

در بخش [«ارسال پیام»][17-02-messages] از گیرندهٔ یک کانال ناهمگام
استفاده کردیم. متد ناهمگام `recv` به‌مرور دنباله‌ای از عناصر را تولید
می‌کند. این نمونه‌ای از الگویی کلی‌تر به نام *جریان* (stream) است.
بسیاری از مفاهیم را می‌توان به‌طور طبیعی با جریان نشان داد. برای نمونه،
عناصری که در صف در دسترس قرار می‌گیرند، قطعه‌هایی از داده که به‌تدریج
از سامانهٔ فایل خوانده می‌شوند، چون کل مجموعهٔ داده در حافظه جا نمی‌گیرد،
یا داده‌هایی که به‌مرور از شبکه می‌رسند. چون جریان‌ها future هستند،
می‌توان آن‌ها را با انواع دیگر future ترکیب کرد. برای مثال، می‌توان
رویدادها را دسته‌بندی کرد تا درخواست‌های زیادی به شبکه نفرستیم، برای
دنباله‌ای از عملیات طولانی مهلت تعیین کرد یا نرخ رسیدگی به رویدادهای
رابط کاربری را محدود کرد تا کار اضافه انجام نشود.

در فصل ۱۳، در بخش [«صفت Iterator و متد `next`»][iterator-trait] هم
با دنباله‌ای از عناصر سروکار داشتیم. تکرارگرها (iterators) و گیرندهٔ کانال
ناهمگام دو تفاوت دارند. نخست، زمان اجراست. تکرارگر همگام است و گیرندهٔ
کانال ناهمگام. تفاوت دوم در API است. در کار مستقیم با `Iterator`، متد
همگام `next` را فرا می‌خوانیم. در جریان مشخصِ `trpl::Receiver`،
متد ناهمگام `recv` را فرا خواندیم. از جنبه‌های دیگر، این دو API بسیار
شبیه‌اند و این شباهت تصادفی نیست. جریان شکل ناهمگام پیمایش است.
`trpl::Receiver` به‌طور مشخص منتظر دریافت پیام می‌ماند، اما API
همه‌منظورهٔ جریان کاربرد گسترده‌تری دارد و مانند `Iterator` عنصر بعدی
را در اختیار می‌گذارد، با این تفاوت که این کار به‌صورت ناهمگام انجام می‌شود.

شباهت تکرارگرها و جریان‌ها در Rust به ما اجازه می‌دهد از هر تکرارگری یک
جریان بسازیم. مانند تکرارگر، متد `next` جریان را فرا می‌خوانیم و سپس
با `await` منتظر خروجی آن می‌مانیم. مثال ۱۷-۲۱ این روش را نشان می‌دهد،
هرچند هنوز کامپایل نمی‌شود.

<Listing number="17-21" caption="ساخت جریان از تکرارگر و چاپ مقادیر آن" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-21/src/main.rs:stream}}
```

</Listing>

کار را با آرایه‌ای از اعداد شروع می‌کنیم. آن را به تکرارگر تبدیل
می‌کنیم و با فراخوانی `map` همهٔ مقادیر را دو برابر می‌کنیم. سپس
با تابع `trpl::stream_from_iter` از تکرارگر یک جریان می‌سازیم. در
حلقهٔ `while let`، هر عنصر را به‌محض رسیدن از جریان دریافت می‌کنیم.

وقتی می‌کوشیم کد را اجرا کنیم، کامپایلر گزارش می‌دهد که متد `next`
در دسترس نیست.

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

همان‌طور که خروجی توضیح می‌دهد، برای استفاده از `next` باید صفت مناسب
را به دامنه بیاوریم. با توجه به بحث تا اینجا، ممکن است انتظار داشته باشید
این صفت `Stream` باشد، اما متد را `StreamExt` فراهم می‌کند. پسوند
`Ext` کوتاه‌شدهٔ _extension_ است و در جامعهٔ Rust معمولاً برای صفتی
به کار می‌رود که صفت دیگری را گسترش می‌دهد.

صفت `Stream` رابطی سطح‌پایین تعریف می‌کند که عملاً دو صفت
`Iterator` و `Future` را با هم ترکیب می‌کند. `StreamExt` روی
`Stream` مجموعه‌ای از رابط‌های سطح‌بالاتر فراهم می‌کند، از جمله
متد `next` و متدهای کمکی دیگری شبیه به متدهایی که `Iterator`
در اختیار می‌گذارد. `Stream` و `StreamExt` هنوز بخشی از کتابخانهٔ
استاندارد Rust نیستند، اما بیشتر crateهای این اکوسیستم تعریف‌های
مشابهی به کار می‌برند.

برای رفع خطای کامپایل، همان‌طور که در مثال ۱۷-۲۲ می‌بینید، یک دستور
`use` برای `trpl::StreamExt` اضافه می‌کنیم.

<Listing number="17-22" caption="ساخت موفق یک جریان بر پایهٔ تکرارگر" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-22/src/main.rs:all}}
```

</Listing>

با این تغییر، کد مطابق انتظار کار می‌کند. حالا که `StreamExt` در
دامنه است، مانند تکرارگرها می‌توانیم از همهٔ متدهای کمکی آن استفاده کنیم.

[17-02-messages]: ch17-02-concurrency-with-async.html#message-passing
[iterator-trait]: ch13-02-iterators.html#the-iterator-trait-and-the-next-method
