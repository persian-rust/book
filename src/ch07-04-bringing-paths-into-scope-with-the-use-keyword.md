<a id="bringing-paths-into-scope-with-the-use-keyword"></a>

## آوردن مسیرها به دامنه با `use`

نوشتن مسیر کامل در هر فراخوانی تکراری است. در مثال ۷-۷،
چه مسیر مطلق را انتخاب کنیم و چه مسیر نسبی را، هر بار
باید `front_of_house` و `hosting` را بنویسیم. با `use`
می‌توانیم یک بار برای مسیر میانبر بسازیم و پس از آن در همان
دامنه از نام کوتاه‌تر استفاده کنیم.

در مثال ۷-۱۱، ماژول `crate::front_of_house::hosting` را به
دامنه‌ای می‌آوریم که `eat_at_restaurant` به آن دسترسی دارد.
حالا در این تابع برای فراخوانی `add_to_waitlist` کافی است
`hosting::add_to_waitlist` بنویسیم.

<Listing number="7-11" file-name="src/lib.rs" caption="آوردن ماژول به دامنه با `use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-11/src/lib.rs}}
```

</Listing>

آوردن مسیر با `use` شبیه ساختن پیوند نمادین در سامانهٔ فایل
است. با `use crate::front_of_house::hosting` در ریشهٔ crate،
نام `hosting` در آن دامنه معتبر می‌شود، گویی ماژول همان‌جا
تعریف شده است. قواعد دسترسی برای مسیرهای `use` هم برقرارند.

میانبر در همان دامنه‌ای ساخته می‌شود که `use` در آن آمده است.
در مثال ۷-۱۲، تابع `eat_at_restaurant` به ماژول فرزند
`customer` منتقل شده است. دامنهٔ این تابع با دامنهٔ `use`
فرق دارد و بدنه‌اش کامپایل نمی‌شود.

<Listing number="7-12" file-name="src/lib.rs" caption="دستور `use` نام را به دامنهٔ خودش می‌آورد">

```rust,noplayground,test_harness,does_not_compile,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-12/src/lib.rs}}
```

</Listing>

پیام کامپایلر نشان می‌دهد که نام کوتاه در `customer` در
دسترس نیست.

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-12/output.txt}}
```

کامپایلر همچنین هشدار می‌دهد که `use` در دامنهٔ خودش
استفاده نشده است. برای رفع مشکل، `use` را هم به
`customer` ببرید یا از داخل فرزند با `super::hosting`
به نامی ارجاع دهید که در والد وارد شده است.

<a id="creating-idiomatic-use-paths"></a>

### شیوهٔ رایج نوشتن مسیرهای `use`

شاید بپرسید چرا در مثال ۷-۱۱، `use crate::front_of_house::hosting`
را نوشتیم و سپس `hosting::add_to_waitlist` را فرا خواندیم.
مسیر `use` می‌تواند تا خود تابع ادامه داشته باشد و همان
نتیجه را بدهد، مانند مثال ۷-۱۳.

<Listing number="7-13" file-name="src/lib.rs" caption="وارد کردن مستقیم تابع `add_to_waitlist` با `use` که شیوهٔ رایج نیست">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-13/src/lib.rs}}
```

</Listing>

هر دو شکل کار می‌کنند، اما شیوهٔ رایج برای تابع، آوردن ماژول
والد با `use` است. ذکر والد در محل فراخوانی نشان می‌دهد که
تابع همان‌جا تعریف نشده است، بی‌آنکه لازم باشد مسیر کامل را
تکرار کنیم. در مثال ۷-۱۳، محل تعریف تابع از فراخوانی معلوم نیست.

برای ساختارها، نوع‌های شمارشی و اجزای دیگر، رسم بر این است
که مسیر کامل را بنویسیم. مثال ۷-۱۴ شیوهٔ رایج آوردن
`HashMap` از کتابخانهٔ استاندارد به دامنهٔ crate دودویی را
نشان می‌دهد.

<Listing number="7-14" file-name="src/main.rs" caption="آوردن `HashMap` به دامنه به شیوهٔ رایج">

```rust
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-14/src/main.rs}}
```

</Listing>

دلیل فنی الزام‌آوری برای این رسم وجود ندارد. این قراردادی
است که در جامعهٔ Rust جا افتاده است.

اگر دو جزء هم‌نام باشند، نمی‌توان هر دو را با همان نام به
یک دامنه آورد. در مثال ۷-۱۵ می‌بینید چگونه دو نوع هم‌نام
`Result` را از دو ماژول متفاوت وارد کنیم و به هر یک
ارجاع دهیم.

<Listing number="7-15" file-name="src/lib.rs" caption="تمایز دو نوع هم‌نام در یک دامنه با نام ماژول‌های والد">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-15/src/lib.rs:here}}
```

</Listing>

نام ماژول‌های والد دو `Result` را از هم متمایز می‌کند.
اگر `use std::fmt::Result` و `use std::io::Result` را
بنویسیم، نام `Result` دوبار در یک دامنه تعریف می‌شود و
Rust نمی‌تواند تشخیص دهد کدام را می‌خواهیم.

### انتخاب نام تازه با `as`

راه دیگر برای آوردن دو نوع هم‌نام به دامنه این است که پس از
مسیر، `as` و یک *نام مستعار* (alias) بنویسیم. مثال ۷-۱۶
همان کار مثال ۷-۱۵ را با نام دیگری برای یکی از
`Result`ها انجام می‌دهد.

<Listing number="7-16" file-name="src/lib.rs" caption="انتخاب نام محلی تازه برای نوع با `as` هنگام آوردن آن به دامنه">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-16/src/lib.rs:here}}
```

</Listing>

در دستور دوم، نام `IoResult` را برای `std::io::Result`
انتخاب کرده‌ایم تا با `Result` از `std::fmt` تداخل نداشته
باشد. هر دو روش رایج‌اند و انتخاب با شماست.

<a id="re-exporting-names-with-pub-use"></a>

### بازصادر کردن نام‌ها با `pub use`

نامی که با `use` به دامنه می‌آوریم به‌طور پیش‌فرض خصوصی
است. برای اینکه کد بیرونی بتواند طوری به نام ارجاع دهد
که گویی در همان دامنه تعریف شده، `pub` و `use` را
ترکیب می‌کنیم. به این کار *بازصادر کردن* (re-exporting)
می‌گوییم، چون هم جزء را به دامنهٔ خود می‌آوریم و هم آن را
برای وارد کردن به دامنهٔ دیگران در دسترس می‌گذاریم.

در مثال ۷-۱۷، `use` ماژول ریشه در مثال ۷-۱۱ به
`pub use` تغییر کرده است.

<Listing number="7-17" file-name="src/lib.rs" caption="دسترسی به نام از دامنه‌ای تازه با `pub use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-17/src/lib.rs}}
```

</Listing>

پیش از این تغییر، کد بیرونی برای فراخوانی تابع باید مسیر
`restaurant::front_of_house::hosting::add_to_waitlist()`
را به کار می‌برد، که مستلزم عمومی کردن `front_of_house`
بود. حالا که `pub use` ماژول `hosting` را از ریشه
بازصادر می‌کند، کد بیرونی می‌تواند مسیر
`restaurant::hosting::add_to_waitlist()` را به کار ببرد.

بازصادر کردن زمانی به کار می‌آید که ساختار داخلی کد با
دید کاربران کتابخانه به حوزهٔ مسئله فرق دارد. در مثال
رستوران، گردانندگان از «بخش پذیرایی» و «بخش پشتیبانی»
حرف می‌زنند، اما مشتریان احتمالاً رستوران را این‌گونه
تقسیم‌بندی نمی‌کنند. با `pub use` می‌توان کد را با
یک ساختار نوشت و ساختار دیگری را در API در دسترس گذاشت.
به این ترتیب، کتابخانه هم برای توسعه‌دهندگان آن و هم
برای کاربرانش منظم می‌ماند. در بخش
[«ارائهٔ API عمومی مناسب»][ch14-pub-use]<!-- ignore -->
از فصل ۱۴، مثال دیگری از `pub use` و اثر آن بر مستندات
crate می‌بینیم.

### استفاده از بسته‌های بیرونی

در بازی حدس عدد فصل ۲، برای تولید عدد تصادفی از بستهٔ
بیرونی `rand` استفاده کردیم. این خط را به _Cargo.toml_
افزودیم.

<!-- هنگام تغییر نسخهٔ rand، نسخه را در فصل‌های ۱، ۲ و ۱۴ هم هماهنگ کنید.
* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch14-03-cargo-workspaces.md
-->

<Listing file-name="Cargo.toml">

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:9:}}
```

</Listing>

ثبت `rand` به‌عنوان وابستگی به Cargo می‌گوید بسته و
وابستگی‌هایش را از [crates.io](https://crates.io/) بگیرد
و آن را در دسترس پروژه بگذارد.

سپس با `use` مسیری نوشتیم که با نام crate، یعنی `rand`،
شروع می‌شد و اجزای مورد نیازمان را مشخص می‌کرد. در بخش
[«تولید یک عدد تصادفی»][rand]<!-- ignore --> فصل ۲، اعضای
`rand::prelude` را به دامنه آوردیم و `rand::rng` را
فرا خواندیم.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:ch07-04}}
```

جامعهٔ Rust بسته‌های بسیاری در [crates.io](https://crates.io/)
گذاشته است. برای استفاده از هر یک، آن را در _Cargo.toml_
بستهٔ خود ثبت می‌کنیم و اجزای لازم crate آن را با `use` به
دامنه می‌آوریم.

کتابخانهٔ استاندارد `std` هم crateای بیرون از بستهٔ ماست.
چون همراه Rust عرضه می‌شود، نیازی نیست آن را در _Cargo.toml_
ثبت کنیم. برای آوردن اجزای آن به دامنه می‌توانیم از `use`
استفاده کنیم. برای نمونه، `HashMap` را چنین وارد می‌کنیم.

```rust
use std::collections::HashMap;
```

این مسیر مطلق با `std`، نام crate کتابخانهٔ استاندارد، آغاز می‌شود.

<a id="using-nested-paths-to-clean-up-large-use-lists"></a>
<a id="using-nested-paths-to-clean-up-use-lists"></a>

### کوتاه کردن فهرست `use` با مسیرهای تودرتو

اگر چند جزء از یک crate یا ماژول به کار ببریم،
آوردن هر کدام در خطی جداگانه فضای زیادی می‌گیرد.
مثلاً در مثال ۲-۴، این دو دستور اجزایی از `std`
را وارد می‌کردند.

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-01-use-std-unnested/src/main.rs:here}}
```

</Listing>

با مسیر تودرتو می‌توانیم همان اجزا را در یک خط به دامنه
بیاوریم. مطابق مثال ۷-۱۸، بخش مشترک را می‌نویسیم و پس
از `::`، بخش‌های متفاوت را میان آکولاد می‌گذاریم.

<Listing number="7-18" file-name="src/main.rs" caption="آوردن چند جزء با پیشوند مشترک با یک مسیر تودرتو">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-18/src/main.rs:here}}
```

</Listing>

در برنامه‌های بزرگ‌تر، مسیرهای تودرتو می‌توانند شمار
دستورهای جداگانهٔ `use` برای اجزای یک ماژول یا crate
را بسیار کم کنند.

این نحو در هر سطح مسیر کاربرد دارد، از جمله وقتی یک
مسیر پیشوند مسیر دیگر باشد. مثال ۷-۱۹ دو دستور دارد.
یکی `std::io` و دیگری `std::io::Write` را وارد می‌کند.

<Listing number="7-19" file-name="src/lib.rs" caption="دو دستور `use` که یکی پیشوند مسیر دیگری است">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-19/src/lib.rs}}
```

</Listing>

بخش مشترک `std::io` است که کل مسیر اول را هم تشکیل
می‌دهد. برای ترکیب آن‌ها می‌توانیم مطابق مثال ۷-۲۰ از
`self` در مسیر تودرتو استفاده کنیم.

<Listing number="7-20" file-name="src/lib.rs" caption="ترکیب مسیرهای مثال ۷-۱۹ در یک دستور `use`">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-20/src/lib.rs}}
```

</Listing>

این خط هم `std::io` و هم `std::io::Write` را به دامنه می‌آورد.

<a id="the-glob-operator"></a>

### وارد کردن اجزا با عملگر glob

برای آوردن *همهٔ* اجزای عمومی یک مسیر به دامنه، پس از مسیر
عملگر glob، یعنی `*`، را می‌نویسیم.

```rust
use std::collections::*;
```

این دستور همهٔ اجزای عمومی `std::collections` را به دامنهٔ
جاری می‌آورد. با احتیاط از glob استفاده کنید، چون تشخیص نام‌های
در دسترس و محل تعریفشان را دشوارتر می‌کند. با تغییر تعریف‌های
وابستگی، نام‌های واردشده هم عوض می‌شوند. اگر در نسخهٔ تازهٔ
وابستگی نامی اضافه شود که با یکی از تعریف‌های همان دامنه
هم‌نام باشد، به‌روزرسانی می‌تواند به خطای کامپایل بینجامد.

در آزمون‌ها معمولاً از glob برای آوردن همهٔ اجزای مورد
آزمون به ماژول `tests` استفاده می‌شود. در بخش
[«نوشتن آزمون»][writing-tests]<!-- ignore --> فصل ۱۱
این کاربرد را می‌بینیم. از glob گاهی در الگوی prelude
هم استفاده می‌شود. برای اطلاعات بیشتر به
[مستندات کتابخانهٔ استاندارد](https://doc.rust-lang.org/std/prelude/index.html#other-preludes)<!-- ignore -->
مراجعه کنید.

[ch14-pub-use]: ch14-02-publishing-to-crates-io.html#exporting-a-convenient-public-api
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
[writing-tests]: ch11-01-writing-tests.html#how-to-write-tests
