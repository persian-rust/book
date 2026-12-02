<a id="how-to-write-tests"></a>

## چگونه آزمون بنویسیم؟

*آزمون‌ها* توابعی در راست‌اند که بررسی می‌کنند کدِ تحت آزمون مطابق انتظار کار می‌کند. بدنهٔ تابع آزمون معمولاً سه کار انجام می‌دهد:

- داده‌ها یا وضعیت لازم را آماده می‌کند.
- کدِ مورد نظر را اجرا می‌کند.
- با یک گزارهٔ آزمون بررسی می‌کند که نتیجه مطابق انتظار است.

امکاناتی مانند صفت `test`، چند ماکرو و صفت `should_panic` به ما کمک می‌کنند این آزمون‌ها را بنویسیم.

<a id="the-anatomy-of-a-test-function"></a>
<a id="structuring-test-functions"></a>

### ساختار تابع آزمون

ساده‌ترین آزمون در راست تابعی است که صفت (attribute) `test` دارد. صفت‌ها فراداده‌ای دربارهٔ بخش‌هایی از کد راست‌اند. نمونه‌ای از آن‌ها صفت `derive` است که در فصل ۵ برای ساختارها به کار بردیم. برای تبدیل تابعی به آزمون، `#[test]` را در سطر پیش از `fn` بنویسید. با اجرای `cargo test`، راست برنامهٔ اجراییِ آزمون‌گردان را می‌سازد که توابع مشخص‌شده را اجرا می‌کند و نتیجهٔ هر آزمون را گزارش می‌دهد.

هر بار با کارگو پروژهٔ کتابخانه‌ای تازه‌ای می‌سازیم، کارگو ماژولی شامل یک تابع آزمون تولید می‌کند. این ماژول الگویی برای آزمون‌نویسی است تا هنگام شروع هر پروژه مجبور نباشید ساختار و نحو دقیق را دوباره پیدا کنید. می‌توانید هر تعداد تابع و ماژول آزمون دیگر اضافه کنید.

ابتدا با تغییر آزمون نمونه، شیوهٔ کار آزمون‌ها را بررسی می‌کنیم. سپس برای کدی که خودمان نوشته‌ایم آزمون‌هایی می‌نویسیم تا درستی رفتارش را بررسی کنیم.

پروژهٔ کتابخانه‌ای `adder` را برای جمع دو عدد می‌سازیم:

```console
$ cargo new adder --lib
     Created library `adder` project
$ cd adder
```

محتوای فایل _src/lib.rs_ در کتابخانهٔ `adder` باید مانند قطعه‌کد ۱۱-۱ باشد.

<Listing number="11-1" file-name="src/lib.rs" caption="کدی که cargo new به‌طور خودکار تولید می‌کند">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```

</Listing>

در ابتدای فایل تابع نمونهٔ `add` آمده است تا کدی برای آزمودن داشته باشیم.

فعلاً فقط تابع `it_works` را بررسی می‌کنیم. صفت `#[test]` به آزمون‌گردان می‌گوید که این تابع یک آزمون است. ماژول `tests` می‌تواند توابع کمکی برای آماده‌سازی وضعیت مشترک یا انجام کارهای تکراری هم داشته باشد. به همین دلیل باید توابع آزمون را صریح مشخص کنیم.

در بدنهٔ آزمون، ماکروی `assert_eq!` بررسی می‌کند که `result`، یعنی حاصل فراخوانی `add` با ۲ و ۲، برابر با ۴ باشد. این گزاره ساختار معمول یک آزمون را نشان می‌دهد. آن را اجرا کنیم تا نتیجه را ببینیم.

فرمان `cargo test` همهٔ آزمون‌های پروژه را اجرا می‌کند. قطعه‌کد ۱۱-۲ خروجی را نشان می‌دهد.

<Listing number="11-2" caption="خروجی اجرای آزمون تولیدشده به‌صورت خودکار">

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-01/output.txt}}
```

</Listing>

کارگو آزمون را کامپایل و اجرا کرد. پس از سطر `running 1 test`، نام تابع تولیدشده، یعنی `tests::it_works`، و نتیجهٔ `ok` را می‌بینیم. در خلاصه، `test result: ok.` یعنی همهٔ آزمون‌های اجراشده موفق بوده‌اند و `1 passed; 0 failed` تعداد آزمون‌های موفق و ناموفق را نشان می‌دهد.

می‌توان آزمونی را علامت‌گذاری کرد تا در اجرای عادی اجرا نشود. در بخش [«اجرای آزمون‌های نادیده‌گرفته‌شده فقط در صورت درخواست»][ignoring]<!-- ignore --> به این موضوع می‌پردازیم. چون اینجا چنین آزمونی نداریم، خلاصه `0 ignored` را نشان می‌دهد. همچنین می‌توان به `cargo test` رشته‌ای داد تا فقط آزمون‌هایی اجرا شوند که نامشان با آن مطابقت دارد. به این کار *فیلتر کردن* می‌گویند و در بخش [«اجرای زیرمجموعه‌ای از آزمون‌ها بر اساس نام»][subset]<!-- ignore --> آن را بررسی می‌کنیم. اینجا فیلتری اعمال نکرده‌ایم و در پایان خلاصه `0 filtered out` را می‌بینیم.

آمار `0 measured` مربوط به آزمون‌های سنجش کارایی (benchmark) است. در زمان نگارش این متن، این آزمون‌ها فقط در نسخهٔ شبانهٔ راست در دسترس‌اند. برای جزئیات به [مستندات آزمون‌های سنجش کارایی][bench] مراجعه کنید.

بخشی که با `Doc-tests adder` شروع می‌شود نتیجهٔ آزمون‌های مستندات را نشان می‌دهد. هنوز چنین آزمونی نداریم، اما راست می‌تواند نمونه‌کدهای مستندات API را کامپایل کند تا مستندات و کد همگام بمانند. در فصل ۱۴، بخش [«توضیحات مستندات به‌عنوان آزمون»][doc-comments]<!-- ignore -->، شیوهٔ نوشتن این آزمون‌ها را می‌بینیم. فعلاً از خروجی `Doc-tests` می‌گذریم.

آزمون را متناسب با نیازمان تغییر دهیم. ابتدا نام تابع `it_works` را مثلاً به `exploration` تغییر دهید:

<span class="filename">نام فایل: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/src/lib.rs}}
```

دوباره `cargo test` را اجرا کنید. این بار در خروجی به‌جای `it_works`، نام `exploration` دیده می‌شود:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-01-changing-test-name/output.txt}}
```

حالا آزمون دیگری اضافه می‌کنیم که عمداً ناموفق است. وقتی کدِ تابع آزمون پنیک کند، آزمون عادی شکست می‌خورد. هر آزمون در یک ریسهٔ جداگانه اجرا می‌شود و وقتی ریسهٔ اصلی پایان ریسهٔ آزمون بر اثر پنیک را تشخیص دهد، آزمون را ناموفق گزارش می‌کند. در فصل ۹ دیدیم که ساده‌ترین راه ایجاد پنیک، فراخوانی ماکروی `panic!` است. تابع آزمون `another` را اضافه کنید تا محتوای _src/lib.rs_ مانند قطعه‌کد ۱۱-۳ شود.

<Listing number="11-3" file-name="src/lib.rs" caption="افزودن آزمون دومی که با فراخوانی panic! شکست می‌خورد">

```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-03/src/lib.rs}}
```

</Listing>

دوباره `cargo test` را اجرا کنید. خروجی قطعه‌کد ۱۱-۴ نشان می‌دهد `exploration` موفق و `another` ناموفق بوده است.

<Listing number="11-4" caption="نتیجهٔ یک آزمون موفق و یک آزمون ناموفق">

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-03/output.txt}}
```

</Listing>

در سطر `test tests::another` به‌جای `ok`، عبارت `FAILED` آمده است. میان نتایج تک‌تک آزمون‌ها و خلاصه نیز دو بخش تازه می‌بینیم. بخش اول علت شکست هر آزمون را شرح می‌دهد. اینجا `tests::another` با پیام `Make this test fail` در سطر ۱۷ فایل _src/lib.rs_ پنیک کرده است. بخش بعد فقط نام آزمون‌های ناموفق را می‌آورد. وقتی آزمون‌ها زیادند و جزئیات شکست طولانی است، این فهرست کمک می‌کند آزمون ناموفق را با نامش جداگانه اجرا و آسان‌تر اشکال‌زدایی کنیم. در بخش [«کنترل شیوهٔ اجرای آزمون‌ها»][controlling-how-tests-are-run]<!-- ignore --> این گزینه‌ها را می‌بینیم.

در پایان، خلاصه نتیجهٔ کلی `FAILED` را نشان می‌دهد. یک آزمون موفق و یک آزمون ناموفق داشتیم.

حالا که خروجی آزمون‌ها را در وضعیت‌های مختلف دیدیم، به سراغ ماکروهای دیگری می‌رویم که در آزمون‌ها به کار می‌آیند.

<a id="checking-results-with-the-assert-macro"></a>
<a id="checking-results-with-assert"></a>

### بررسی نتیجه با `assert!`

ماکروی `assert!` در کتابخانهٔ استاندارد بررسی می‌کند که شرطی در آزمون برقرار باشد. عبارتی با نتیجهٔ بولی به آن می‌دهیم. اگر مقدار `true` باشد، ماکرو کاری نمی‌کند و اجرای آزمون ادامه می‌یابد. اگر مقدار `false` باشد، ماکرو با فراخوانی `panic!` باعث شکست آزمون می‌شود. این ماکرو برای بررسی رفتار مورد انتظار کد مفید است.

قطعه‌کد ۱۱-۵ ساختار `Rectangle` و متد `can_hold` را از قطعه‌کد ۵-۱۵ تکرار می‌کند. این کد را در _src/lib.rs_ بگذاریم و با `assert!` برایش آزمون بنویسیم.

<Listing number="11-5" file-name="src/lib.rs" caption="ساختار Rectangle و متد can_hold از فصل ۵">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-05/src/lib.rs}}
```

</Listing>

`can_hold` مقداری بولی برمی‌گرداند و برای آزمودن با `assert!` مناسب است. در قطعه‌کد ۱۱-۶ مستطیلی با عرض ۸ و ارتفاع ۷ می‌سازیم و بررسی می‌کنیم که بتواند مستطیلی با عرض ۵ و ارتفاع ۱ را در خود جا دهد.

<Listing number="11-6" file-name="src/lib.rs" caption="بررسی اینکه مستطیل بزرگ‌تر مستطیل کوچک‌تر را در خود جا می‌دهد">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-06/src/lib.rs:here}}
```

</Listing>

به سطر `use super::*;` در ماژول `tests` توجه کنید. `tests` ماژولی عادی است و از قواعد رؤیت‌پذیری بخش [«مسیرهای ارجاع به یک عضو در درخت ماژول‌ها»][paths]<!-- ignore --> در فصل ۷ پیروی می‌کند. چون `tests` ماژولی درونی است، کدِ تحت آزمون را از ماژول بیرونی به حوزهٔ آن وارد می‌کنیم. الگوی فراگیر `*` همهٔ اعضای در دسترس ماژول بیرونی را وارد حوزهٔ `tests` می‌کند.

آزمون را `larger_can_hold_smaller` نامیده‌ایم و دو نمونهٔ `Rectangle` ساخته‌ایم. سپس نتیجهٔ `larger.can_hold(&smaller)` را به `assert!` می‌دهیم. انتظار داریم نتیجه `true` باشد و آزمون موفق شود. آن را اجرا کنیم:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-06/output.txt}}
```

آزمون موفق است. حالا آزمون دیگری اضافه می‌کنیم که بررسی کند مستطیل کوچک‌تر نمی‌تواند مستطیل بزرگ‌تر را در خود جا دهد:

<span class="filename">نام فایل: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/src/lib.rs:here}}
```

نتیجهٔ درستِ `can_hold` این بار `false` است. پس پیش از دادن نتیجه به `assert!` آن را با `!` وارونه می‌کنیم. آزمون زمانی موفق می‌شود که `can_hold` مقدار `false` برگرداند:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-02-adding-another-rectangle-test/output.txt}}
```

هر دو آزمون موفق‌اند. حالا عمداً در `can_hold` اشکالی ایجاد می‌کنیم تا اثرش را بر نتیجه ببینیم. هنگام مقایسهٔ عرض‌ها، علامت بزرگ‌تر (`>`) را به کوچک‌تر (`<`) تغییر می‌دهیم:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/src/lib.rs:here}}
```

اجرای آزمون‌ها این خروجی را می‌دهد:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-03-introducing-a-bug/output.txt}}
```

آزمون اشکال را پیدا کرد. `larger.width` برابر با `8` و `smaller.width` برابر با `5` است. اکنون مقایسهٔ عرض‌ها در `can_hold` مقدار `false` می‌دهد، چون ۸ از ۵ کوچک‌تر نیست.

<a id="testing-equality-with-the-assert_eq-and-assert_ne-macros"></a>
<a id="testing-equality-with-assert_eq-and-assert_ne"></a>

### بررسی برابری با `assert_eq!` و `assert_ne!`

یکی از راه‌های رایج بررسی رفتار کد، مقایسهٔ نتیجهٔ واقعی با مقدار مورد انتظار است. می‌توان عبارت مقایسه با `==` را به `assert!` داد. چون این کار بسیار رایج است، کتابخانهٔ استاندارد ماکروهای `assert_eq!` و `assert_ne!` را به‌ترتیب برای بررسی برابری و نابرابری فراهم می‌کند. اگر گزاره برقرار نباشد، این ماکروها هر دو مقدار را چاپ می‌کنند و یافتن علت شکست آسان‌تر می‌شود. `assert!` فقط گزارش می‌دهد که عبارت مقایسه `false` شده است و مقادیر دو طرف را چاپ نمی‌کند.

در قطعه‌کد ۱۱-۷ تابع `add_two` را می‌نویسیم که `2` را به ورودی اضافه می‌کند. سپس آن را با `assert_eq!` می‌آزماییم.

<Listing number="11-7" file-name="src/lib.rs" caption="آزمودن تابع add_two با assert_eq!">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-07/src/lib.rs}}
```

</Listing>

آزمون را اجرا می‌کنیم:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-07/output.txt}}
```

حاصل `add_two(2)` را در `result` می‌گذاریم و `result` و `4` را به `assert_eq!` می‌دهیم. عبارت `ok` در سطر `test tests::it_adds_two ... ok` نشان می‌دهد آزمون موفق بوده است.

برای دیدن خروجیِ شکست `assert_eq!`، پیاده‌سازی `add_two` را طوری تغییر می‌دهیم که `3` اضافه کند:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/src/lib.rs:here}}
```

آزمون‌ها را دوباره اجرا کنید:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-04-bug-in-add-two/output.txt}}
```

آزمون `tests::it_adds_two` اشکال را پیدا کرد. پیام هم گزارهٔ ناموفقِ `left == right` و هم مقدارهای `left` و `right` را نشان می‌دهد. حاصل `add_two(2)` در سمت چپ `5` است و مقدار سمت راست `4` است. این اطلاعات به شروع اشکال‌زدایی کمک می‌کنند، به‌ویژه وقتی آزمون‌های زیادی داریم.

در بعضی زبان‌ها و چارچوب‌های آزمون، دو آرگومانِ بررسی برابری `expected` و `actual` نام دارند و ترتیبشان مهم است. در راست آن‌ها را `left` و `right` می‌نامند و جابه‌جایی مقدار مورد انتظار و مقدار واقعی، موفقیت یا شکست آزمون برابری را عوض نمی‌کند. اگر `assert_eq!(4, result)` را بنویسیم، باز هم پیام `` assertion `left == right` failed `` را می‌بینیم، با این تفاوت که جای مقادیر چاپ‌شده عوض می‌شود.

`assert_ne!` وقتی برقرار است که دو مقدار متفاوت باشند و وقتی برابر باشند شکست می‌خورد. این ماکرو زمانی مفید است که مقدار دقیق خروجی را نمی‌دانیم، اما می‌دانیم با چه مقداری نباید برابر باشد. مثلاً اگر تابعی حتماً ورودی را تغییر می‌دهد، ولی نوع تغییر به روز هفته بستگی دارد، می‌توانیم بررسی کنیم خروجی با ورودی برابر نباشد.

`assert_eq!` و `assert_ne!` به‌ترتیب از `==` و `!=` استفاده می‌کنند. در صورت شکست، مقادیر را نیز با قالب اشکال‌زدایی چاپ می‌کنند. بنابراین انواع مقایسه‌شده باید صفت‌های `PartialEq` و `Debug` را پیاده‌سازی کنند. انواع پایه و بیشتر انواع کتابخانهٔ استاندارد این صفت‌ها را دارند. برای انواع ساختاری و شمارشیِ خودتان، `PartialEq` مقایسه را فراهم می‌کند و `Debug` چاپ مقادیر هنگام شکست را. همان‌طور که در قطعه‌کد ۵-۱۲ دیدیم، هر دو صفت مشتق‌پذیرند و معمولاً کافی است `#[derive(PartialEq, Debug)]` را به تعریف نوع اضافه کنید. برای جزئیات به [پیوست C، «صفت‌های مشتق‌پذیر»][derivable-traits]<!-- ignore --> مراجعه کنید.

<a id="adding-custom-failure-messages"></a>

### افزودن پیام سفارشی برای شکست آزمون

در `assert!`، `assert_eq!` و `assert_ne!` می‌توانیم پس از آرگومان‌های الزامی، آرگومان‌هایی اختیاری برای چاپ پیام سفارشی هنگام شکست بنویسیم. این آرگومان‌ها به ماکروی `format!` داده می‌شوند که در فصل ۸، بخش [«الحاق با `+` یا `format!`»][concatenating]<!-- ignore -->، دیدیم. می‌توانید رشتهٔ قالبی با جای‌نگهدارهای `{}` و مقادیر متناظر بدهید. پیام سفارشی هدف گزارهٔ آزمون را روشن می‌کند و یافتن مشکل را پس از شکست آسان‌تر می‌کند.

فرض کنید تابعی داریم که به افراد با نامشان خوشامد می‌گوید. می‌خواهیم بررسی کنیم نامی که به تابع می‌دهیم در خروجی آمده باشد:

<span class="filename">نام فایل: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-05-greeter/src/lib.rs}}
```

نیازمندی‌های برنامه هنوز قطعی نیستند و احتمال دارد متن `Hello` در آغاز پیام تغییر کند. برای آنکه با این تغییر نیازی به اصلاح آزمون نباشد، فقط بررسی می‌کنیم خروجی `greeting` متن پارامتر ورودی را در خود داشته باشد.

برای دیدن پیام پیش‌فرض شکست، عمداً `greeting` را تغییر می‌دهیم تا `name` را در خروجی نیاورد:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/src/lib.rs:here}}
```

اجرای آزمون این خروجی را می‌دهد:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-06-greeter-with-bug/output.txt}}
```

این پیام فقط می‌گوید گزاره برقرار نبوده و شمارهٔ سطر را نشان می‌دهد. اگر مقدار بازگشتی `greeting` هم چاپ شود، علت شکست روشن‌تر خواهد بود. پیام سفارشی را با رشتهٔ قالب و جای‌نگهداری می‌نویسیم که با مقدار واقعی `greeting` پر می‌شود:

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/src/lib.rs:here}}
```

حالا با اجرای آزمون، پیام دقیق‌تری می‌گیریم:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-07-custom-failure-message/output.txt}}
```

خروجی واقعی تابع را در نتیجهٔ آزمون می‌بینیم و می‌توانیم اختلاف آن را با رفتار مورد انتظار بررسی کنیم.

<a id="checking-for-panics-with-should_panic"></a>

### بررسی پنیک با `should_panic`

علاوه بر مقادیر بازگشتی، باید بررسی کنیم کد در وضعیت خطا هم رفتار مورد انتظار را دارد. فصل ۹، قطعه‌کد ۹-۱۳، نوع `Guess` را تعریف کرد. کدی که از `Guess` استفاده می‌کند به این تضمین تکیه دارد که هر نمونه فقط مقداری بین ۱ تا ۱۰۰ نگه می‌دارد. می‌توانیم آزمونی بنویسیم که بررسی کند تلاش برای ساخت نمونه‌ای خارج از این بازه باعث پنیک می‌شود.

صفت `should_panic` را به تابع آزمون اضافه می‌کنیم. اگر کد داخل تابع پنیک کند، آزمون موفق است. اگر پنیک نکند، آزمون شکست می‌خورد.

قطعه‌کد ۱۱-۸ بررسی می‌کند که `Guess::new` در وضعیت خطای مورد انتظار پنیک کند.

<Listing number="11-8" file-name="src/lib.rs" caption="بررسی اینکه یک وضعیت باعث پنیک می‌شود">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-08/src/lib.rs}}
```

</Listing>

صفت `#[should_panic]` را پس از `#[test]` و پیش از تعریف تابع آزمون می‌نویسیم. خروجی آزمون موفق چنین است:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-08/output.txt}}
```

حالا عمداً شرطی را حذف می‌کنیم که باعث می‌شود `new` برای مقدار بزرگ‌تر از ۱۰۰ پنیک کند:

```rust,not_desired_behavior,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/src/lib.rs:here}}
```

آزمون قطعه‌کد ۱۱-۸ این بار شکست می‌خورد:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-08-guess-with-bug/output.txt}}
```

پیام اطلاعات زیادی نمی‌دهد. از صفت `#[should_panic]` در تعریف تابع و پیام شکست می‌فهمیم کد داخل آزمون پنیک نکرده است.

آزمونی با `should_panic` ممکن است به علت پنیکی نامرتبط موفق شود. برای دقیق‌تر کردن آن، می‌توان پارامتر اختیاری `expected` را به صفت افزود. آزمون‌گردان بررسی می‌کند پیام پنیک متن تعیین‌شده را در خود داشته باشد. در قطعه‌کد ۱۱-۹، `Guess::new` برای مقدار کمتر یا بیشتر از بازه با پیام‌های متفاوتی پنیک می‌کند.

<Listing number="11-9" file-name="src/lib.rs" caption="بررسی وجود زیررشته‌ای مشخص در پیام پنیک">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-09/src/lib.rs:here}}
```

</Listing>

آزمون موفق است، چون مقدار `expected` زیررشته‌ای از پیام پنیک `Guess::new` است. می‌توانستیم پیام کامل `Guess value must be less than or equal to 100, got 200` را بنویسیم. انتخاب متن به بخش‌های متمایز یا متغیر پیام و دقت مورد نیاز آزمون بستگی دارد. اینجا یک زیررشته کافی است تا بررسی کنیم کد آزمون شاخهٔ `else if value > 100` را اجرا کرده است.

برای دیدن نتیجهٔ شکست آزمون با `expected`، بدنهٔ شاخه‌های `if value < 1` و `else if value > 100` را جابه‌جا می‌کنیم:

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/src/lib.rs:here}}
```

این بار آزمون `should_panic` شکست می‌خورد:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-09-guess-with-panic-msg-bug/output.txt}}
```

پیام نشان می‌دهد که کد پنیک کرده است، اما پیام آن شامل رشتهٔ مورد انتظار `less than or equal to 100` نیست. پیام واقعی `Guess value must be greater than or equal to 1, got 200` است. اکنون سرنخی برای پیدا کردن اشکال داریم.

<a id="using-resultt-e-in-tests"></a>

### استفاده از `Result<T, E>` در آزمون‌ها

آزمون‌هایی که تاکنون دیدیم هنگام شکست پنیک می‌کنند. می‌توانیم آزمونی بنویسیم که `Result<T, E>` برگرداند. آزمون قطعه‌کد ۱۱-۱ را بازنویسی می‌کنیم تا در صورت شکست `Err` برگرداند:

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-10-result-in-tests/src/lib.rs:here}}
```

نوع بازگشتی `it_works` اکنون `Result<(), String>` است. بدنه به‌جای فراخوانی `assert_eq!`، در صورت موفقیت `Ok(())` و در صورت شکست `Err` حاوی یک `String` برمی‌گرداند.

در آزمونی با نوع بازگشتی `Result<T, E>` می‌توان در بدنه از عملگر `?` استفاده کرد. این روش زمانی مناسب است که آزمون باید با بازگشت `Err` از هر یک از عملیات درونش شکست بخورد.

صفت `#[should_panic]` را نمی‌توان برای آزمونی با نوع بازگشتی `Result<T, E>` به کار برد. اگر هدف آزمون این است که مطمئن شویم عملیاتی `Err` برمی‌گرداند، از `assert!(value.is_err())` استفاده کنید. عملگر `?` خطا را به آزمون‌گردان منتقل می‌کند و در این حالت آزمون شکست می‌خورد.

حالا که چند شیوهٔ نوشتن آزمون را می‌شناسیم، در بخش بعد رفتار آزمون‌گردان و گزینه‌های `cargo test` را بررسی می‌کنیم.

[concatenating]: ch08-02-strings.html#concatenating-with--or-format
[bench]: https://doc.rust-lang.org/unstable-book/library-features/test.html
[ignoring]: ch11-02-running-tests.html#ignoring-tests-unless-specifically-requested
[subset]: ch11-02-running-tests.html#running-a-subset-of-tests-by-name
[controlling-how-tests-are-run]: ch11-02-running-tests.html#controlling-how-tests-are-run
[derivable-traits]: appendix-03-derivable-traits.html
[doc-comments]: ch14-02-publishing-to-crates-io.html#documentation-comments-as-tests
[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
