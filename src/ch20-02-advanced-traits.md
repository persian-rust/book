<a id="advanced-traits"></a>

## صفت‌های پیشرفته

نخست در بخش [«تعریف رفتار مشترک با صفت‌ها»][traits]<!-- ignore --> در فصل ۱۰ با صفت‌ها آشنا شدیم. حالا که بخش‌های بیشتری از راست را می‌شناسیم، می‌توانیم جزئیات پیشرفته‌تر صفت‌ها را بررسی کنیم.

<a id="specifying-placeholder-types-in-trait-definitions-with-associated-types"></a>
<a id="associated-types"></a>
<a id="defining-traits-with-associated-types"></a>

### تعریف صفت‌ها با نوع‌های وابسته

*نوع وابسته* (associated type) جای‌نگهداری برای یک نوع است که به صفت تعلق دارد و می‌توان آن را در امضای متدهای صفت به کار برد. هنگام پیاده‌سازی صفت، نوع مشخصی را برای آن جای‌نگهدار تعیین می‌کنیم. به این ترتیب، هنگام تعریف صفت می‌توانیم از نوعی در امضاها استفاده کنیم که تا زمان پیاده‌سازی معلوم نیست.

گفتیم که بیشتر قابلیت‌های پیشرفتهٔ این فصل به‌ندرت لازم می‌شوند. نوع‌های وابسته وضعیتی بینابین دارند. کمتر از قابلیت‌های فصل‌های پیش به آن‌ها نیاز داریم، اما کاربردشان از بسیاری از قابلیت‌های این فصل بیشتر است.

صفت `Iterator` در کتابخانهٔ استاندارد نمونه‌ای از صفت دارای نوع وابسته است. نوع وابستهٔ `Item` نوع مقدارهایی را مشخص می‌کند که پیمایشگر تولید می‌کند. قطعه‌کد ۲۰-۱۳ تعریف این صفت را نشان می‌دهد.

<Listing number="20-13" caption="تعریف صفت Iterator با نوع وابستهٔ Item">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-13/src/lib.rs}}
```

</Listing>

`Item` جای‌نگهدار است و امضای `next` نشان می‌دهد که این متد `Option<Self::Item>` برمی‌گرداند. هر پیاده‌سازیِ `Iterator` نوع مشخص `Item` را تعیین می‌کند و `next` مقدارهایی از همان نوع را درون `Option` برمی‌گرداند.

نوع وابسته ممکن است شبیه پارامتر نوع جنریک به نظر برسد، چون جنریک‌ها اجازه می‌دهند تابعی را بدون تعیین نوع‌های مشخص تعریف کنیم. برای فهم تفاوت، پیاده‌سازی `Iterator` برای نوع `Counter` را در نظر بگیرید که `Item` را `u32` تعیین می‌کند:

<Listing file-name="src/lib.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-22-iterator-on-counter/src/lib.rs:ch19}}
```

</Listing>

این نحو به نحو جنریک‌ها شباهت دارد. پس چرا `Iterator` را مانند قطعه‌کد ۲۰-۱۴ با پارامتر نوع جنریک تعریف نکنیم؟

<Listing number="20-14" caption="تعریف فرضی صفت Iterator با پارامتر نوع جنریک">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-14/src/lib.rs}}
```

</Listing>

با تعریف جنریک قطعه‌کد ۲۰-۱۴، باید نوع آرگومان جنریک را در هر پیاده‌سازی مشخص کنیم. چون مثلاً می‌توانیم `Iterator<String> for Counter` را هم پیاده کنیم، `Counter` می‌تواند چند پیاده‌سازی از همین صفت داشته باشد. به بیان دیگر، هر پیاده‌سازی می‌تواند با نوع‌های مشخص متفاوتی برای پارامترهای جنریک نوشته شود. در آن صورت هنگام فراخوانی `next` روی `Counter` باید اطلاعات نوعِ کافی بدهیم تا معلوم شود کدام پیاده‌سازی را می‌خواهیم.

در تعریف دارای نوع وابسته در قطعه‌کد ۲۰-۱۳، فقط یک بار می‌توانیم نوع `Item` را برای `Counter` انتخاب کنیم، چون فقط یک `impl Iterator for Counter` مجاز است. بنابراین لازم نیست هر بار که `next` را روی `Counter` فراخوانی می‌کنیم بگوییم که پیمایشگر مقدارهای `u32` تولید می‌کند.

نوع وابسته بخشی از قرارداد صفت هم هست. پیاده‌کننده باید نوعی را به‌جای آن تعیین کند. معمولاً برای نوع وابسته نامی انتخاب می‌کنیم که کاربردش را روشن کند و بهتر است در مستندات API نیز آن کاربرد را توضیح دهیم.

<a id="default-generic-type-parameters-and-operator-overloading"></a>
<a id="using-default-generic-parameters-and-operator-overloading"></a>

### پارامترهای جنریک پیش‌فرض و سربارگذاری عملگرها

برای پارامتر نوع جنریک می‌توان نوع مشخصی را به‌عنوان پیش‌فرض تعیین کرد. اگر نوع پیش‌فرض مناسب باشد، دیگر لازم نیست پیاده‌کنندهٔ صفت آن را صریح بنویسد. هنگام اعلان پارامتر نوع، پیش‌فرض را با نحو `<PlaceholderType=ConcreteType>` تعیین می‌کنیم.

یکی از کاربردهای این روش *سربارگذاری عملگر* (operator overloading) است. با سربارگذاری می‌توانیم رفتار عملگری مانند `+` را برای ترکیب نوع‌های مشخص تعیین کنیم.

در راست نمی‌توان عملگر تازه‌ای تعریف کرد یا هر عملگر دلخواهی را سربارگذاری کرد. با پیاده‌سازی صفت‌های مربوط در `std::ops` می‌توان رفتار عملگرهای پشتیبانی‌شده را تعیین کرد. مثلاً در قطعه‌کد ۲۰-۱۵، صفت `Add` را برای ساختار `Point` پیاده می‌کنیم تا عملگر `+` بتواند دو نمونه از آن را جمع کند.

<Listing number="20-15" file-name="src/main.rs" caption="پیاده‌سازی Add برای جمع دو نمونهٔ Point با عملگر جمع">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-15/src/main.rs}}
```

</Listing>

متد `add` فیلدهای `x` دو نقطه و فیلدهای `y` آن‌ها را با هم جمع می‌کند و `Point` تازه‌ای می‌سازد. نوع وابستهٔ `Output` در صفت `Add` نوع بازگشتی متد `add` را تعیین می‌کند.

نوع پیش‌فرض پارامتر جنریک در تعریف `Add` آمده است:

```rust
trait Add<Rhs=Self> {
    type Output;

    fn add(self, rhs: Rhs) -> Self::Output;
}
```

شکل کلی صفت، با یک متد و یک نوع وابسته، آشناست. بخش تازه `Rhs=Self` است که پیش‌فرض پارامتر نوع را تعیین می‌کند. پارامتر جنریک `Rhs`، کوتاه‌شدهٔ «سمت راست»، نوع پارامتر `rhs` در متد `add` را مشخص می‌کند. اگر هنگام پیاده‌سازی `Add` نوعی برای `Rhs` ننویسیم، مقدار پیش‌فرض آن `Self` خواهد بود، یعنی همان نوعی که `Add` را برایش پیاده می‌کنیم.

در پیاده‌سازی `Add` برای `Point` از پیش‌فرض استفاده کردیم، چون می‌خواستیم دو مقدار `Point` را با هم جمع کنیم. حالا نمونه‌ای را بررسی می‌کنیم که نوع `Rhs` با پیش‌فرض فرق دارد.

دو ساختار `Millimeters` و `Meters` مقدارهایی با واحدهای متفاوت نگه می‌دارند. به قرار دادن نوع موجود در ساختاری نازک، *الگوی نوع تازه* (newtype) می‌گویند که در بخش [«پیاده‌سازی صفت‌های خارجی با الگوی نوع تازه»][newtype]<!-- ignore --> بیشتر بررسی می‌کنیم. می‌خواهیم مقدارهای میلی‌متری و متری را جمع کنیم و تبدیل واحد در پیاده‌سازی `Add` انجام شود. در قطعه‌کد ۲۰-۱۶، `Add` را برای `Millimeters` با `Rhs` از نوع `Meters` پیاده می‌کنیم.

<Listing number="20-16" file-name="src/lib.rs" caption="پیاده‌سازی Add برای جمع Millimeters و Meters">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-16/src/lib.rs}}
```

</Listing>

با نوشتن `impl Add<Meters>` نوع `Rhs` را `Meters` تعیین می‌کنیم تا پیش‌فرض `Self` به کار نرود.

پارامترهای نوعِ پیش‌فرض دو کاربرد اصلی دارند:

1. گسترش یک نوع بدون از کار انداختن کد موجود
2. فراهم کردن امکان سفارشی‌سازی برای مواردی که بیشتر کاربران به آن نیاز ندارند

صفت `Add` نمونهٔ کاربرد دوم است. معمولاً دو مقدار هم‌نوع را جمع می‌کنیم، اما `Add` امکان تعریف حالت‌های دیگر را هم فراهم می‌کند. با پیش‌فرض کردن نوعِ پارامتر، در بیشتر پیاده‌سازی‌ها نیازی به نوشتن پارامتر اضافه نداریم و استفاده از صفت ساده‌تر می‌شود.

در کاربرد اول، اگر بخواهید پارامتر نوعی به صفتی موجود اضافه کنید، می‌توانید برای آن پیش‌فرض بگذارید تا قابلیت صفت گسترش یابد و پیاده‌سازی‌های موجود همچنان کار کنند.

<a id="fully-qualified-syntax-for-disambiguation-calling-methods-with-the-same-name"></a>
<a id="disambiguating-between-methods-with-the-same-name"></a>
<a id="disambiguating-between-identically-named-methods"></a>

### رفع ابهام در فراخوانی متدهای هم‌نام

در راست دو صفت می‌توانند متد هم‌نام داشته باشند و می‌توان هر دو صفت را برای یک نوع پیاده کرد. همچنین خود نوع می‌تواند مستقیماً متدی به همان نام داشته باشد.

هنگام فراخوانی باید معلوم باشد کدام متد را می‌خواهیم. در قطعه‌کد ۲۰-۱۷، دو صفت `Pilot` و `Wizard` داریم که هر دو متدی به نام `fly` دارند. هر دو را برای `Human` پیاده می‌کنیم که خودش هم متدی به همین نام دارد. هر سه متد رفتار متفاوتی دارند.

<Listing number="20-17" file-name="src/main.rs" caption="تعریف fly برای دو صفت و نیز مستقیماً برای Human">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-17/src/main.rs:here}}
```

</Listing>

وقتی مانند قطعه‌کد ۲۰-۱۸، `fly` را روی نمونه‌ای از `Human` فراخوانی می‌کنیم، کامپایلر متدی را انتخاب می‌کند که مستقیماً برای نوع تعریف شده است.

<Listing number="20-18" file-name="src/main.rs" caption="فراخوانی fly روی نمونه‌ای از Human">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-18/src/main.rs:here}}
```

</Listing>

خروجی `*waving arms furiously*` نشان می‌دهد متد خودِ `Human` اجرا شده است.

برای فراخوانی متد `fly` از صفت `Pilot` یا `Wizard` باید صریح‌تر بنویسیم کدام پیاده‌سازی را می‌خواهیم. قطعه‌کد ۲۰-۱۹ این نحو را نشان می‌دهد.

<Listing number="20-19" file-name="src/main.rs" caption="تعیین صفتی که متد fly آن را فراخوانی می‌کنیم">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-19/src/main.rs:here}}
```

</Listing>

با آوردن نام صفت پیش از نام متد، پیاده‌سازی مورد نظر را مشخص می‌کنیم. `Human::fly(&person)` هم با `person.fly()` در قطعه‌کد ۲۰-۱۹ هم‌ارز است، اما برای این فراخوانی به شکل بلندتر نیازی نداریم.

خروجی چنین است:

```console
{{#include ../listings/ch20-advanced-features/listing-20-19/output.txt}}
```

چون `fly` پارامتر `self` دارد، اگر دو نوع یک صفت را پیاده کرده باشند، راست از روی نوع `self` تشخیص می‌دهد کدام پیاده‌سازی آن صفت را فراخوانی کند.

تابع وابسته‌ای که متد نیست پارامتر `self` ندارد. اگر چند نوع یا صفت تابع وابسته‌ای با نام یکسان داشته باشند، ممکن است راست بدون نحو با مسیر کامل نداند کدام نوع را در نظر داریم. در قطعه‌کد ۲۰-۲۰ فرض می‌کنیم پناهگاه حیوانات همهٔ توله‌سگ‌ها را Spot می‌نامد. صفت `Animal` تابع وابستهٔ `baby_name` دارد. `Dog` این صفت را پیاده می‌کند و خودش هم مستقیماً تابع وابسته‌ای به نام `baby_name` دارد.

<Listing number="20-20" file-name="src/main.rs" caption="تعریف تابع وابستهٔ هم‌نام در یک نوع و صفتی که آن نوع پیاده می‌کند">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-20/src/main.rs}}
```

</Listing>

تابع `baby_name` که مستقیماً برای `Dog` تعریف شده، نام Spot را برمی‌گرداند. صفت `Animal` ویژگی‌های مشترک جانوران را توصیف می‌کند. پیاده‌سازی `baby_name` در `Animal` برای `Dog` واژهٔ `puppy` را برمی‌گرداند که نام بچهٔ سگ است.

در `main`، فراخوانی `Dog::baby_name` تابعی را اجرا می‌کند که مستقیماً برای `Dog` تعریف شده است. این کد چنین خروجی‌ای دارد:

```console
{{#include ../listings/ch20-advanced-features/listing-20-20/output.txt}}
```

می‌خواهیم تابع `baby_name` را از پیاده‌سازی `Animal` برای `Dog` بگیریم تا `A baby dog is called a puppy` چاپ شود. نوشتن نام صفت به‌تنهایی، مانند قطعه‌کد ۲۰-۱۹، این بار کافی نیست. شکل قطعه‌کد ۲۰-۲۱ خطای کامپایل می‌دهد.

<Listing number="20-21" file-name="src/main.rs" caption="تلاش برای فراخوانی Animal::baby_name بدون تعیین پیاده‌سازی">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-21/src/main.rs:here}}
```

</Listing>

چون `Animal::baby_name` پارامتر `self` ندارد و ممکن است نوع‌های دیگری هم `Animal` را پیاده کنند، راست نمی‌تواند پیاده‌سازی مورد نظر را استنباط کند. کامپایلر این خطا را گزارش می‌دهد:

```console
{{#include ../listings/ch20-advanced-features/listing-20-21/output.txt}}
```

در قطعه‌کد ۲۰-۲۲ با *نحو با مسیر کامل* (fully qualified syntax) مشخص می‌کنیم که پیاده‌سازی صفت `Animal` برای `Dog` را می‌خواهیم.

<Listing number="20-22" file-name="src/main.rs" caption="تعیین تابع baby_name از پیاده‌سازی Animal برای Dog با نحو با مسیر کامل">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-22/src/main.rs:here}}
```

</Listing>

با عبارت درون علامت‌های زاویه‌دار، `Dog` را به‌عنوان نوع پیاده‌کنندهٔ `Animal` برای همین فراخوانی مشخص می‌کنیم. برنامه اکنون نتیجهٔ مورد نظر را چاپ می‌کند:

```console
{{#include ../listings/ch20-advanced-features/listing-20-22/output.txt}}
```

شکل کلی نحو با مسیر کامل چنین است:

```rust,ignore
<Type as Trait>::function(receiver_if_method, next_arg, ...);
```

تابع وابسته‌ای که متد نیست گیرنده ندارد و فقط آرگومان‌های دیگرش را می‌گیرد. می‌توان هنگام فراخوانی تابع‌ها و متدها از شکل کامل استفاده کرد. هر بخشی را که راست بتواند از اطلاعات دیگر برنامه استنباط کند، می‌توان حذف کرد. شکل بلندتر زمانی لازم است که نام چند پیاده‌سازی یکسان باشد و کامپایلر برای تشخیص پیاده‌سازی مورد نظر به اطلاعات بیشتری نیاز داشته باشد.

<a id="using-supertraits-to-require-one-traits-functionality-within-another-trait"></a>
<a id="using-supertraits"></a>

### استفاده از ابرصفت‌ها

گاهی تعریف صفتی به صفت دیگری وابسته است. برای پیاده کردن صفت اول، نوع باید صفت دوم را هم پیاده کند تا بتوانیم در تعریف صفت اول از اعضای وابستهٔ صفت دوم استفاده کنیم. صفتی را که چنین نقشی دارد *ابرصفت* (supertrait) می‌نامیم.

فرض کنید صفت `OutlinePrint` را با متد `outline_print` می‌سازیم تا نمایش قالب‌بندی‌شدهٔ مقدار را در قابی از ستاره‌ها چاپ کند. اگر `Point` صفت `Display` را طوری پیاده کند که به شکل `(x, y)` نمایش داده شود، با فراخوانی `outline_print` برای نقطه‌ای با `x` برابر ۱ و `y` برابر ۳ باید چنین خروجی‌ای بگیریم:

```text
**********
*        *
* (1, 3) *
*        *
**********
```

بدنهٔ `outline_print` به قابلیت‌های `Display` نیاز دارد. بنابراین باید `OutlinePrint` را به نوع‌هایی محدود کنیم که `Display` را هم پیاده می‌کنند. با نوشتن `OutlinePrint: Display` در تعریف صفت، شرطی شبیه قید صفت تعیین می‌کنیم. قطعه‌کد ۲۰-۲۳ پیاده‌سازی `OutlinePrint` را نشان می‌دهد.

<Listing number="20-23" file-name="src/main.rs" caption="پیاده‌سازی OutlinePrint با استفاده از قابلیت‌های Display">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-23/src/main.rs:here}}
```

</Listing>

چون `OutlinePrint` به `Display` نیاز دارد، می‌توانیم متد `to_string` را به کار ببریم. کتابخانهٔ استاندارد `ToString` را برای نوع‌های پیاده‌کنندهٔ `Display` فراهم می‌کند. اگر دونقطه و `Display` را پس از نام صفت ننویسیم، کامپایلر می‌گوید متدی به نام `to_string` برای `&Self` در حوزهٔ فعلی پیدا نشده است.

ببینیم اگر `OutlinePrint` را برای نوعی مانند `Point` پیاده کنیم که `Display` ندارد، چه می‌شود:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/src/main.rs:here}}
```

</Listing>

خطا می‌گوید `Display` لازم است و برای این نوع پیاده نشده است:

```console
{{#include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/output.txt}}
```

برای رفع خطا، `Display` را برای `Point` پیاده می‌کنیم تا شرط `OutlinePrint` برقرار شود:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-03-impl-display-for-point/src/main.rs:here}}
```

</Listing>

حالا پیاده‌سازی `OutlinePrint` برای `Point` کامپایل می‌شود و می‌توان با `outline_print` نقطه را در قابی از ستاره‌ها نمایش داد.

<a id="using-the-newtype-pattern-to-implement-external-traits-on-external-types"></a>
<a id="using-the-newtype-pattern-to-implement-external-traits"></a>
<a id="implementing-external-traits-with-the-newtype-pattern"></a>

### پیاده‌سازی صفت‌های خارجی با الگوی نوع تازه

در بخش [«پیاده‌سازی صفت برای نوع»][implementing-a-trait-on-a-type]<!-- ignore --> در فصل ۱۰، قاعدهٔ یتیم را معرفی کردیم. طبق این قاعده، برای پیاده‌سازی صفت روی یک نوع باید صفت، نوع یا هر دو در کریت خودمان تعریف شده باشند. با الگوی نوع تازه می‌توان نوعی محلی در قالب ساختار تاپلی تعریف کرد. ساختارهای تاپلی را در بخش [«ساخت نوع‌های متفاوت با ساختارهای تاپلی»][tuple-structs]<!-- ignore --> در فصل ۵ دیدیم. این ساختار یک فیلد دارد و مانند پوششی نازک دور نوع اصلی قرار می‌گیرد. چون پوشش نوعی محلی است، می‌توان صفت را برای آن پیاده کرد. اصطلاح *newtype* از زبان هسکل آمده است. خود این الگو سرباری در زمان اجرا ندارد و کامپایلر می‌تواند لایهٔ پوشش را حذف کند.

فرض کنید می‌خواهیم `Display` را برای `Vec<T>` پیاده کنیم. قاعدهٔ یتیم اجازه نمی‌دهد این کار را مستقیماً انجام دهیم، چون هر دو بیرون از کریت ما تعریف شده‌اند. می‌توانیم ساختاری به نام `Wrapper` بسازیم که بردار را نگه دارد و `Display` را برای خود پوشش پیاده کنیم. قطعه‌کد ۲۰-۲۴ این روش را برای `Vec<String>` نشان می‌دهد.

<Listing number="20-24" file-name="src/main.rs" caption="پیاده‌سازی Display برای Wrapper که Vec<String> را در بر می‌گیرد">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-24/src/main.rs}}
```

</Listing>

پیاده‌سازی `Display` با `self.0` به بردار درونی دسترسی پیدا می‌کند، چون بردار فیلد اندیس ۰ در ساختار تاپلی `Wrapper` است. سپس می‌توانیم `Wrapper` را با قابلیت‌های صفت `Display` قالب‌بندی کنیم.

محدودیت این روش آن است که `Wrapper` نوع تازه‌ای است و متدهای مقدار درونی را مستقیماً ندارد. می‌توانیم متدهای `Vec<T>` را برای `Wrapper` تعریف کنیم تا کار را به `self.0` بسپارند. اگر بخواهیم همهٔ متدهای نوع درونی از طریق ارجاع‌زدایی در دسترس باشند، می‌توانیم `Deref` را برای `Wrapper` پیاده کنیم تا مرجعی به نوع درونی بدهد. در بخش [«رفتار اشاره‌گرهای هوشمند مانند مرجع‌های معمولی»][smart-pointer-deref]<!-- ignore --> در فصل ۱۵ این صفت را بررسی کردیم. اگر بخواهیم رفتار `Wrapper` را محدود کنیم، کافی است متدهای مورد نیاز را دستی پیاده کنیم.

الگوی نوع تازه بدون صفت‌ها هم کاربرد دارد. در بخش بعد، روش‌های پیشرفته‌تری برای کار با سامانهٔ نوع راست بررسی می‌کنیم.

[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
[implementing-a-trait-on-a-type]: ch10-02-traits.html#implementing-a-trait-on-a-type
[traits]: ch10-02-traits.html#defining-shared-behavior-with-traits
[smart-pointer-deref]: ch15-02-deref.html#treating-smart-pointers-like-regular-references
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
