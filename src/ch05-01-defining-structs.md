<a id="defining-and-instantiating-structs"></a>
<a id="تعریف-و-نمونهسازی-structها"></a>

## تعریف ساختار و ساخت نمونه

ساختارها مانند [چندتایی‌ها][tuples]<!-- ignore --> چند مقدار
مرتبط را نگه می‌دارند. اجزای هر دو نیز می‌توانند نوع‌های متفاوتی
داشته باشند. در ساختار، برای هر جزء نامی می‌گذاریم تا معنای
مقدار روشن باشد. این نام‌ها به ساختار انعطاف بیشتری می‌دهند،
چون برای تعیین یا خواندن مقادیر یک نمونه نیازی نیست به ترتیب
اجزا تکیه کنیم.

برای تعریف ساختار، کلیدواژهٔ `struct` و سپس نام ساختار را
می‌نویسیم. نام باید گویای معنای داده‌هایی باشد که کنار هم
قرار می‌گیرند. سپس میان آکولادها، نام و نوع هر جزء را می‌نویسیم.
به این اجزا *فیلد* (field) می‌گوییم. مثال ۵-۱ ساختاری را
نشان می‌دهد که اطلاعات حساب کاربری را نگه می‌دارد.

<Listing number="5-1" file-name="src/main.rs" caption="تعریف ساختار `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-01/src/main.rs:here}}
```

</Listing>

برای استفاده از ساختار، ابتدا برای هر فیلد مقداری مشخص
می‌کنیم تا *نمونه‌ای* (instance) از آن بسازیم. نام ساختار را
می‌نویسیم و سپس جفت‌های `کلید: مقدار` را میان آکولادها می‌آوریم.
کلیدها نام فیلدها هستند و مقدارها داده‌هایی‌اند که می‌خواهیم در
آن‌ها ذخیره کنیم. لازم نیست فیلدها را به ترتیب تعریف بنویسیم.
تعریف ساختار مانند قالبی کلی برای نوع است و هر نمونه با پر
کردن این قالب با داده‌های مشخص، مقداری از آن نوع می‌سازد.
در مثال ۵-۲، یک کاربر مشخص را تعریف می‌کنیم.

<Listing number="5-2" file-name="src/main.rs" caption="ساخت نمونه‌ای از `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-02/src/main.rs:here}}
```

</Listing>

برای خواندن مقداری از ساختار، از نشانه‌گذاری نقطه‌ای
استفاده می‌کنیم. برای نمونه، `user1.email` نشانی ایمیل این
کاربر را می‌دهد. اگر نمونه تغییرپذیر باشد، می‌توانیم با همین
نشانه‌گذاری مقداری تازه به فیلدی نسبت دهیم. مثال ۵-۳ تغییر
فیلد `email` را در نمونه‌ای تغییرپذیر از `User` نشان می‌دهد.

<Listing number="5-3" file-name="src/main.rs" caption="تغییر فیلد `email` در نمونه‌ای از `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-03/src/main.rs:here}}
```

</Listing>

تمام نمونه باید تغییرپذیر باشد. Rust اجازه نمی‌دهد فقط
چند فیلد را تغییرپذیر اعلام کنیم. مانند هر عبارت دیگری،
می‌توانیم ساخت نمونه‌ای تازه را به‌عنوان عبارت پایانی بدنهٔ
تابع بنویسیم تا همان نمونه به‌طور ضمنی برگردانده شود.

مثال ۵-۴ تابع `build_user` را نشان می‌دهد که با ایمیل و
نام کاربری داده‌شده، نمونه‌ای از `User` برمی‌گرداند. فیلد
`active` مقدار `true` و `sign_in_count` مقدار `1` می‌گیرد.

<Listing number="5-4" file-name="src/main.rs" caption="تابع `build_user` که ایمیل و نام کاربری را می‌گیرد و نمونه‌ای از `User` برمی‌گرداند">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-04/src/main.rs:here}}
```

</Listing>

هم‌نام بودن پارامترها و فیلدها انتخابی طبیعی است، اما تکرار
`email` و `username` برای فیلد و متغیر دست‌وپاگیر است. هرچه
فیلدها بیشتر شوند، این تکرار بیشتر می‌شود. برای چنین وضعیتی
نحو کوتاه‌تری وجود دارد.

<a id="using-the-field-init-shorthand-when-variables-and-fields-have-the-same-name"></a>

<a id="using-the-field-init-shorthand"></a>

### استفاده از میانبر مقداردهی فیلد

در مثال ۵-۴، نام پارامترها و فیلدهای ساختار یکسان است. می‌توانیم
با *میانبر مقداردهی فیلد* (field init shorthand)، تابع `build_user`
را طوری بازنویسی کنیم که همان رفتار را داشته باشد و نیازی به تکرار
`username` و `email` نباشد. مثال ۵-۵ این نحو را نشان می‌دهد.

<Listing number="5-5" file-name="src/main.rs" caption="تابع `build_user` با میانبر مقداردهی برای پارامترهای هم‌نام با فیلدهای `username` و `email`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-05/src/main.rs:here}}
```

</Listing>

اینجا نمونه‌ای تازه از ساختار `User` می‌سازیم که فیلدی به نام
`email` دارد. می‌خواهیم مقدار پارامتر `email` تابع `build_user`
را در آن فیلد بگذاریم. چون فیلد و پارامتر هم‌نام‌اند، کافی است
`email` بنویسیم و نیازی به `email: email` نیست.

<a id="creating-instances-from-other-instances-with-struct-update-syntax"></a>
<a id="creating-instances-with-struct-update-syntax"></a>

### ساخت نمونه با نحو به‌روزرسانی ساختار

گاهی می‌خواهیم از یک ساختار نمونه‌ای تازه بسازیم که بیشتر مقدارهای
نمونهٔ دیگری از همان نوع را داشته باشد و فقط چند مقدارش فرق کند.
برای این کار می‌توانیم از نحو به‌روزرسانی ساختار استفاده کنیم.

ابتدا در مثال ۵-۶، نمونه‌ای از `User` را به روش معمول و بدون نحو
به‌روزرسانی در `user2` می‌سازیم. مقدار تازه‌ای برای `email` می‌دهیم
و بقیهٔ مقدارها را از `user1` می‌گیریم که در مثال ۵-۲ ساختیم.

<Listing number="5-6" file-name="src/main.rs" caption="ساخت نمونهٔ تازه‌ای از `User` با همهٔ مقدارهای `user1` به‌جز یک مقدار">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-06/src/main.rs:here}}
```

</Listing>

با نحو به‌روزرسانی ساختار می‌توانیم با کد کمتری به همان نتیجه برسیم،
همان‌طور که در مثال ۵-۷ می‌بینید. نشانهٔ `..` می‌گوید مقدار
فیلدهایی که صریح مشخص نشده‌اند از نمونهٔ داده‌شده گرفته شود.

<Listing number="5-7" file-name="src/main.rs" caption="تعیین `email` تازه و گرفتن بقیهٔ مقدارها از `user1` با نحو به‌روزرسانی ساختار">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-07/src/main.rs:here}}
```

</Listing>

در مثال ۵-۷، `user2` مقدار متفاوتی برای `email` دارد و مقدار
فیلدهای `username`، `active` و `sign_in_count` را از `user1`
می‌گیرد. `..user1` باید در پایان بیاید تا مشخص کند فیلدهای باقی‌مانده
از فیلدهای متناظر `user1` مقدار بگیرند. می‌توانیم هر تعداد فیلد را
به هر ترتیبی مقداردهی کنیم، مستقل از ترتیبشان در تعریف ساختار.

این نحو مانند انتساب با `=` عمل می‌کند و می‌تواند مالکیت داده را
[منتقل کند][move]<!-- ignore -->. پس از ساخت `user2` دیگر نمی‌توانیم
از `user1` به‌صورت یک مقدار کامل استفاده کنیم، چون مالکیت `String`
در فیلد `username` به `user2` منتقل شده است. اگر برای هر دو فیلد
`email` و `username` مقدار تازه‌ای از نوع `String` می‌دادیم و فقط
`active` و `sign_in_count` را از `user1` می‌گرفتیم، `user1`
پس از ساخت `user2` همچنان معتبر می‌ماند. نوع این دو فیلد صفت
[`Copy`][copy]<!-- ignore --> را پیاده‌سازی می‌کند، پس مقدارشان
کپی می‌شود. در همین مثال، هنوز می‌توانیم از `user1.email` استفاده
کنیم، چون مالکیت آن فیلد منتقل نشده است.

<a id="using-tuple-structs-without-named-fields-to-create-different-types"></a>
<a id="creating-different-types-with-tuple-structs"></a>

### ساخت نوع‌های متمایز با ساختارهای چندتایی

Rust ساختارهایی شبیه چندتایی هم دارد که به آن‌ها *ساختار چندتایی*
(tuple struct) می‌گوییم. نام ساختار به کل مقدار معنا می‌دهد، اما
فیلدها نام ندارند و فقط نوعشان مشخص است. این ساختار هنگامی مفید
است که بخواهید چندتایی را نام‌گذاری و از دیگر نوع‌های چندتایی
متمایز کنید و نام‌گذاری تک‌تک فیلدها طولانی یا زائد باشد.

برای تعریف ساختار چندتایی، ابتدا `struct` و سپس نام ساختار و
نوع اعضای چندتایی را می‌نویسیم. در نمونهٔ زیر دو ساختار
چندتایی به نام‌های `Color` و `Point` تعریف و استفاده می‌شوند.

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-01-tuple-structs/src/main.rs}}
```

</Listing>

نوع `black` و `origin` متفاوت است، چون نمونه‌های دو ساختار
متمایزند. هر ساختار نوع خودش را دارد، حتی اگر نوع فیلدهایش
با ساختاری دیگر یکسان باشد. مثلاً تابعی که پارامتر `Color` می‌گیرد،
آرگومان `Point` را نمی‌پذیرد، هرچند هر دو سه مقدار `i32` دارند.
مانند چندتایی، می‌توانید نمونهٔ ساختار چندتایی را به اجزایش تجزیه
کنید یا با نقطه و اندیس به یک فیلد دسترسی پیدا کنید. هنگام تجزیهٔ
ساختار چندتایی، باید نام نوع ساختار را هم بنویسید. مثلاً برای
تجزیهٔ `origin` به متغیرهای `x`، `y` و `z` می‌نویسیم
`let Point(x, y, z) = origin;`.

<a id="unit-like-structs-without-any-fields"></a>
<a id="defining-unit-like-structs"></a>

### تعریف ساختارهای واحدمانند

می‌توانید ساختاری بدون فیلد تعریف کنید. به آن *ساختار واحدمانند*
(unit-like struct) می‌گوییم، چون مانند نوع واحد `()` رفتار
می‌کند که در [بخش چندتایی‌ها][tuples]<!-- ignore --> دیدیم.
وقتی می‌خواهید صفتی را برای یک نوع پیاده‌سازی کنید و داده‌ای برای
ذخیره در آن ندارید، این ساختار مفید است. در فصل ۱۰ صفت‌ها را
بررسی می‌کنیم. در نمونهٔ زیر ساختار `AlwaysEqual` را اعلان می‌کنیم
و نمونه‌ای از آن می‌سازیم.

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-04-unit-like-structs/src/main.rs}}
```

</Listing>

برای تعریف `AlwaysEqual`، کلیدواژهٔ `struct`، نام ساختار و
نقطه‌ویرگول را می‌نویسیم. آکولاد یا پرانتزی لازم نیست. برای ساخت
نمونه در `subject` هم فقط نامی را که تعریف کردیم می‌آوریم.
فرض کنید بعداً برای این نوع رفتاری تعریف کنیم که هر نمونهٔ
`AlwaysEqual` با هر نمونه‌ای از هر نوع دیگر برابر باشد، مثلاً
برای اینکه در آزمایش نتیجهٔ مشخصی داشته باشیم. برای پیاده‌سازی
چنین رفتاری به داده‌ای نیاز نداریم. در فصل ۱۰ می‌بینید چگونه
صفت‌ها را تعریف و برای هر نوعی، از جمله ساختار واحدمانند،
پیاده‌سازی کنید.

<a id="ownership-of-struct-data"></a>

> ### مالکیت داده‌های ساختار
>
> در تعریف `User` در مثال ۵-۱، به‌جای برش رشته‌ای `&str` از
> نوع مالک `String` استفاده کردیم. می‌خواهیم هر نمونه مالک تمام
> داده‌هایش باشد تا این داده‌ها تا زمانی که نمونه معتبر است،
> معتبر بمانند.
>
> ساختار می‌تواند ارجاع به داده‌ای را هم نگه دارد که مالک دیگری
> دارد. برای این کار به *طول عمرها* نیاز داریم که در فصل ۱۰
> بررسی می‌کنیم. طول عمرها تضمین می‌کنند دادهٔ مورد اشاره تا
> زمانی که ساختار معتبر است، معتبر بماند. اگر بخواهید مانند
> نمونهٔ زیر در _src/main.rs_ ارجاعی را بدون مشخص کردن طول عمر
> در ساختار بگذارید، کد کامپایل نمی‌شود.
>
> <Listing file-name="src/main.rs">
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore,does_not_compile
> struct User {
>     active: bool,
>     username: &str,
>     email: &str,
>     sign_in_count: u64,
> }
>
> fn main() {
>     let user1 = User {
>         active: true,
>         username: "someusername123",
>         email: "someone@example.com",
>         sign_in_count: 1,
>     };
> }
> ```
>
> </Listing>
>
> کامپایلر گزارش می‌دهد که باید طول عمرها را مشخص کنیم:
>
> ```console
> $ cargo run
>    Compiling structs v0.1.0 (file:///projects/structs)
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:3:15
>   |
> 3 |     username: &str,
>   |               ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 ~     username: &'a str,
>   |
>
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:4:12
>   |
> 4 |     email: &str,
>   |            ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 |     username: &str,
> 4 ~     email: &'a str,
>   |
>
> For more information about this error, try `rustc --explain E0106`.
> error: could not compile `structs` (bin "structs") due to 2 previous errors
> ```
>
> در فصل ۱۰ می‌بینیم چگونه این خطاها را رفع کنیم تا بتوانیم ارجاع‌ها
> را در ساختار نگه داریم. فعلاً برای رفع این خطاها از نوع‌های
> مالک مانند `String` به‌جای ارجاع‌هایی مانند `&str` استفاده می‌کنیم.

<!-- manual-regeneration
for the error above
after running update-rustc.sh:
pbcopy < listings/ch05-using-structs-to-structure-related-data/no-listing-02-reference-in-struct/output.txt
paste above
add `> ` before every line -->

[tuples]: ch03-02-data-types.html#the-tuple-type
[move]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move
[copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
