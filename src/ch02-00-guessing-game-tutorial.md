# برنامه‌نویسی یک بازی حدس عدد

کار با Rust را با یک پروژهٔ عملی آغاز می‌کنیم. در این فصل چند مفهوم
رایج Rust را در یک برنامهٔ واقعی به کار می‌بریم. با `let`، `match`،
متدها، توابع وابسته (associated functions)، crateهای بیرونی و چند
مفهوم دیگر آشنا می‌شوید. اینجا اصول اولیه را تمرین می‌کنیم و در
فصل‌های بعد به‌تفصیل به هر کدام می‌پردازیم.

می‌خواهیم یکی از تمرین‌های کلاسیک برنامه‌نویسی برای تازه‌کارها را
پیاده‌سازی کنیم: بازی حدس عدد. برنامه عدد صحیحی از ۱ تا ۱۰۰ به‌تصادف
انتخاب می‌کند و از بازیکن می‌خواهد حدسش را وارد کند. سپس اعلام می‌کند
که حدس از عدد مورد نظر کوچک‌تر است یا بزرگ‌تر. اگر بازیکن درست حدس
بزند، برنامه پیام تبریک چاپ می‌کند و پایان می‌یابد.

## راه‌اندازی یک پروژه جدید

به پوشهٔ _projects_ که در فصل ۱ ساختید بروید و با Cargo پروژه‌ای
تازه بسازید.

```console
$ cargo new guessing_game
$ cd guessing_game
```

دستور نخست، `cargo new`، نام پروژه (`guessing_game`) را به‌عنوان
آرگومان نخست می‌گیرد. دستور دوم پوشهٔ جاری را به پوشهٔ پروژهٔ تازه
تغییر می‌دهد.

فایل _Cargo.toml_ را که Cargo ساخته است بررسی کنید.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Filename: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

همان‌طور که در فصل ۱ دیدید، `cargo new` برنامهٔ «Hello, world!»
را برایتان می‌سازد. فایل _src/main.rs_ را باز کنید و به آن نگاه کنید.

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

حالا با `cargo run` برنامهٔ «Hello, world!» را در یک مرحله کامپایل
و اجرا کنید.

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

دستور `run` وقتی مفید است که بخواهید پروژه را در چند نوبت پیاپی
تغییر دهید. در این بازی نیز هر تغییر را سریع می‌آزماییم و سپس به
سراغ تغییر بعدی می‌رویم.

فایل _src/main.rs_ را دوباره باز کنید. همهٔ کد را در همین فایل می‌نویسیم.

## پردازش یک حدس

بخش نخست برنامه از کاربر ورودی می‌گیرد، آن را پردازش می‌کند و
می‌سنجد که آیا قالب مورد انتظار را دارد. ابتدا به بازیکن امکان
می‌دهیم حدسی وارد کند. کد مثال ۲-۱ را در _src/main.rs_ بنویسید.

<Listing number="2-1" file-name="src/main.rs" caption="دریافت حدس بازیکن و چاپ آن">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```

</Listing>

این کد نکته‌های زیادی دارد، پس آن را خط‌به‌خط بررسی می‌کنیم. برای
دریافت ورودی کاربر و چاپ نتیجه، کتابخانهٔ ورودی و خروجی `io` را
به دامنه می‌آوریم. `io` بخشی از کتابخانهٔ استاندارد Rust به نام
`std` است.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

Rust به‌طور پیش‌فرض مجموعه‌ای از اجزای کتابخانهٔ استاندارد را به
دامنهٔ هر برنامه می‌آورد. به این مجموعه *prelude* می‌گویند. فهرست
کامل اجزای آن در [مستندات کتابخانهٔ استاندارد][prelude] آمده است.

اگر نوع مورد نظرتان در prelude نباشد، باید با دستور `use` آن
را به‌صراحت به دامنه بیاورید. `std::io` امکانات مفیدی از جمله
دریافت ورودی کاربر را فراهم می‌کند.

همان‌طور که در فصل ۱ دیدید، تابع `main` نقطهٔ ورود به برنامه است.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

کلیدواژهٔ `fn` تابع تازه‌ای را اعلان می‌کند. پرانتزهای خالی (`()`)
نشان می‌دهند که تابع پارامتری ندارد و آکولاد باز (`{`) آغاز
بدنهٔ تابع را مشخص می‌کند.

در فصل ۱ همچنین دیدید که `println!` ماکرویی است که یک رشته را
روی صفحه چاپ می‌کند.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

این کد بازی را معرفی می‌کند و از کاربر می‌خواهد حدسش را وارد کند.

<a id="ذخیره-مقادیر-با-متغیرها"></a>
<a id="storing-values-with-variables"></a>

### ذخیرهٔ مقادیر در متغیرها

سپس برای ذخیرهٔ ورودی کاربر یک *متغیر* می‌سازیم.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

در این خط کوتاه چند کار انجام می‌شود. برای ساخت متغیر از دستور
`let` استفاده می‌کنیم. نمونهٔ دیگری را ببینید.

```rust,ignore
let apples = 5;
```

این خط متغیر تازه‌ای به نام `apples` می‌سازد و مقدار `5` را
به آن پیوند می‌دهد. متغیرها در Rust به‌طور پیش‌فرض تغییرناپذیرند.
یعنی پس از مقداردهی، مقدار متغیر تغییر نمی‌کند. در بخش
[«متغیرها و تغییرپذیری»][variables-and-mutability]<!-- ignore -->
در فصل ۳ به‌تفصیل به این موضوع می‌پردازیم. برای تغییرپذیر کردن
متغیر، `mut` را پیش از نام آن می‌آوریم.

```rust,ignore
let apples = 5; // immutable
let mut bananas = 5; // mutable
```

> نکته: نشانهٔ `//` یک توضیح (comment) را آغاز می‌کند که تا انتهای
> خط ادامه دارد. Rust محتوای توضیح‌ها را نادیده می‌گیرد. در
> [فصل ۳][comments]<!-- ignore --> بیشتر دربارهٔ آن‌ها صحبت می‌کنیم.

به بازی حدس عدد برگردیم. حالا می‌دانید که `let mut guess` متغیری
تغییرپذیر به نام `guess` تعریف می‌کند. علامت مساوی (`=`) به Rust
می‌گوید که همین‌جا می‌خواهیم مقداری را به این متغیر پیوند دهیم. سمت
راست علامت مساوی، مقدار متغیر `guess` قرار دارد که حاصل فراخوانی
تابع `String::new` است. این تابع نمونهٔ تازه‌ای از نوع `String`
برمی‌گرداند. نوع رشته‌ای [`String`][string]<!-- ignore --> در کتابخانهٔ
استاندارد تعریف شده و متنی با کدگذاری UTF-8 را نگه می‌دارد که
می‌تواند بزرگ‌تر شود.

نشانهٔ `::` در `String::new` نشان می‌دهد که `new` یکی از
توابع وابستهٔ نوع `String` است. *تابع وابسته* تابعی است که برای
یک نوع پیاده‌سازی می‌شود، در اینجا نوع `String`. تابع `new` رشته‌ای
تازه و خالی می‌سازد. در بسیاری از نوع‌ها تابعی به نام `new` می‌بینید،
چون این نام برای تابعی که مقداری تازه می‌سازد رایج است.

در مجموع، خط `let mut guess = String::new();` متغیری تغییرپذیر
ساخته است که فعلاً به نمونه‌ای تازه و خالی از نوع `String` پیوند دارد.

### دریافت ورودی کاربر

در خط نخست برنامه با `use std::io;` امکانات ورودی و خروجی را از
کتابخانهٔ استاندارد به دامنه آوردیم. حالا تابع `stdin` را از ماژول
`io` فرا می‌خوانیم تا بتوانیم ورودی کاربر را دریافت کنیم.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

اگر ماژول `io` را در آغاز برنامه با `use std::io;` وارد نکرده بودیم،
باز هم می‌توانستیم تابع را با مسیر کامل `std::io::stdin` فرا بخوانیم.
تابع `stdin` نمونه‌ای از نوع [`std::io::Stdin`][iostdin]<!-- ignore -->
برمی‌گرداند. این نوع دستگیره‌ای (handle) برای دسترسی به ورودی استاندارد
ترمینال است.

سپس با `.read_line(&mut guess)` متد [`read_line`][read_line]<!-- ignore -->
را روی دستگیرهٔ ورودی استاندارد فرا می‌خوانیم تا ورودی کاربر را بگیریم.
آرگومان `&mut guess` مشخص می‌کند که متد ورودی را در کدام رشته ذخیره کند.
`read_line` آنچه کاربر در ورودی استاندارد تایپ می‌کند به انتهای رشته
می‌افزاید و محتوای قبلی را حفظ می‌کند. برای همین، رشته را به‌عنوان
آرگومان می‌دهیم و اجازه می‌دهیم متد محتوای آن را تغییر دهد.

علامت `&` نشان می‌دهد که آرگومان یک *ارجاع* (reference) است. با
ارجاع می‌توان از بخش‌های مختلف کد به یک داده دسترسی داشت، بدون
اینکه چند نسخه از داده در حافظه ایجاد کنیم. ارجاع‌ها جزئیات زیادی
دارند و ایمنی و سهولت استفاده از آن‌ها از مزایای مهم Rust است.
برای تکمیل این برنامه به همهٔ آن جزئیات نیاز ندارید. فعلاً کافی
است بدانید که ارجاع‌ها، مانند متغیرها، به‌طور پیش‌فرض تغییرناپذیرند.
برای ساخت ارجاع تغییرپذیر، به‌جای `&guess` می‌نویسیم `&mut guess`.
در فصل ۴ ارجاع‌ها را دقیق‌تر بررسی می‌کنیم.

<a id="handling-potential-failure-with-the-result-type"></a>
<a id="handling-potential-failure-with-result"></a>

### مدیریت خطای احتمالی با `Result`

هنوز همان دستور را بررسی می‌کنیم. به سومین خط متن رسیده‌ایم، اما
این خط از نظر منطقی بخشی از همان دستور است. بخش بعدی فراخوانی
این متد است.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

می‌توانستیم همهٔ این کد را در یک خط بنویسیم.

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

خواندن چنین خط بلندی دشوار است، پس بهتر است آن را بشکنیم.
در زنجیرهٔ فراخوانی متدها با نحو `.method_name()`، رفتن به خط بعد
و افزودن فاصله برای تورفتگی معمولاً خواندن کد را آسان‌تر می‌کند.
حالا ببینیم متد چه کاری انجام می‌دهد.

دیدیم که `read_line` ورودی کاربر را به رشته‌ای که به آن داده‌ایم
اضافه می‌کند. این متد یک مقدار از نوع [`Result`][result]<!-- ignore -->
هم برمی‌گرداند. `Result` یک [نوع شمارشی][enums]<!-- ignore --> (enum)
است. مقدار هر نوع شمارشی می‌تواند یکی از چند حالت ممکن باشد. به
هر حالت یک *گونه* (variant) می‌گوییم.

در [فصل ۶][enums]<!-- ignore --> نوع‌های شمارشی را دقیق‌تر بررسی
می‌کنیم. نوع‌هایی مانند `Result` اطلاعات لازم برای مدیریت خطا را
در خود نگه می‌دارند.

دو گونهٔ `Result` عبارت‌اند از `Ok` و `Err`. گونهٔ `Ok` نشان
می‌دهد عملیات موفق بوده و مقدار حاصل را در خود دارد. گونهٔ `Err`
نشان می‌دهد عملیات شکست خورده و اطلاعاتی دربارهٔ چگونگی یا علت
خطا در خود دارد.

برای نوع `Result` هم مانند هر نوع دیگری می‌توان متد تعریف کرد.
روی یک مقدار `Result` می‌توانید متد [`expect`][expect]<!-- ignore -->
را فرا بخوانید. اگر مقدار `Err` باشد، `expect` اجرای برنامه را
متوقف می‌کند و پیامی را که به‌عنوان آرگومان داده‌اید نمایش می‌دهد.
اگر `read_line` مقدار `Err` برگرداند، به‌احتمال زیاد خطا از
سیستم‌عامل آمده است. اگر مقدار `Ok` باشد، `expect` مقدار درون
آن را بیرون می‌آورد و همان را برمی‌گرداند تا بتوانید از آن استفاده
کنید. در این مثال، آن مقدار تعداد بایت‌های ورودی کاربر است.

اگر `expect` را فرا نخوانید، برنامه کامپایل می‌شود، اما این هشدار
را می‌بینید.

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust هشدار می‌دهد که از مقدار `Result` بازگشتی `read_line`
استفاده نکرده‌اید. یعنی برنامه خطای احتمالی را مدیریت نکرده است.

راه درست برطرف کردن هشدار، نوشتن کد مدیریت خطاست. در این مثال
می‌خواهیم برنامه در صورت بروز مشکل متوقف شود، پس می‌توانیم از
`expect` استفاده کنیم. در [فصل ۹][recover]<!-- ignore --> با
بازیابی از خطا آشنا می‌شوید.

### چاپ مقادیر با جای‌نگهدارهای `println!`

گذشته از آکولاد بسته، تنها یک خط دیگر از کد مانده است.

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

این خط رشتهٔ حاوی ورودی کاربر را چاپ می‌کند. جفت آکولاد `{}`
یک جای‌نگهدار است. آن را مانند چنگال کوچک خرچنگی تصور کنید که
مقداری را سر جایش نگه می‌دارد. برای چاپ مقدار متغیر، می‌توانید نام
آن را درون آکولادها بگذارید. برای چاپ نتیجهٔ ارزیابی یک عبارت،
آکولادهای خالی را در رشتهٔ قالب قرار دهید. پس از رشتهٔ قالب،
عبارت‌ها را به‌ترتیب بنویسید و با ویرگول از هم جدا کنید. مقدار هر
عبارت در جای‌نگهدار خالی متناظر چاپ می‌شود. برای چاپ مقدار یک
متغیر و نتیجهٔ یک عبارت در یک فراخوانی `println!`، چنین می‌نویسیم.

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

این کد `x = 5 and y + 2 = 12` را چاپ می‌کند.

### آزمایش بخش اول

برای آزمایش بخش نخست بازی حدس عدد، برنامه را با `cargo run`
اجرا کنید.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

بخش نخست بازی آماده است. برنامه ورودی را از صفحه‌کلید می‌گیرد و
آن را چاپ می‌کند.

<a id="تولید-یک-عدد-مخفی"></a>

## تولید عدد پنهان

حالا باید عددی پنهان بسازیم تا کاربر آن را حدس بزند. برای اینکه بازی در هر نوبت جذاب بماند، عدد باید هر بار متفاوت باشد. عددی تصادفی از ۱ تا ۱۰۰ انتخاب می‌کنیم تا بازی بیش از حد دشوار نشود. کتابخانهٔ استاندارد Rust هنوز امکانات تولید اعداد تصادفی ندارد، اما تیم Rust این امکانات را در [crate به نام `rand`][randcrate] فراهم کرده است.

<a id="using-a-crate-to-get-more-functionality"></a>

### افزودن قابلیت با یک crate

هر crate مجموعه‌ای از فایل‌های منبع Rust است. پروژه‌ای که می‌سازیم یک *crate دودویی* است که می‌توان آن را اجرا کرد. در مقابل، `rand` یک *crate کتابخانه‌ای* است. کد آن برای استفاده در برنامه‌های دیگر نوشته شده و به‌تنهایی اجرا نمی‌شود.

مدیریت crateهای بیرونی از نقاط قوت Cargo است. پیش از نوشتن کدی که از `rand` استفاده کند، باید آن را در فایل _Cargo.toml_ به‌عنوان وابستگی ثبت کنیم. فایل را باز کنید و خط زیر را در انتهای آن، زیر عنوان `[dependencies]` که Cargo ساخته است، اضافه کنید. نسخهٔ `rand` را همان‌طور که اینجا آمده بنویسید. در غیر این صورت، ممکن است مثال‌های این فصل کار نکنند.

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Filename: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

در _Cargo.toml_، هرچه پس از عنوان یک بخش می‌آید تا آغاز بخش بعدی به همان بخش تعلق دارد. در بخش `[dependencies]`، crateهای بیرونی مورد نیاز پروژه و نسخه‌های مورد نیاز آن‌ها را مشخص می‌کنید. اینجا برای `rand` از قید نسخهٔ `0.10.1` استفاده می‌کنیم. Cargo از [نسخه‌بندی معنایی][semver]<!-- ignore --> (SemVer)، استانداردی برای شماره‌گذاری نسخه‌ها، پیروی می‌کند. قید `0.10.1` شکل کوتاه `^0.10.1` است و نسخه‌های 0.10.1 به بالا و کمتر از 0.11.0 را می‌پذیرد.

Cargo رابط عمومی این نسخه‌ها را با نسخهٔ 0.10.1 سازگار می‌داند. این قید تازه‌ترین نسخهٔ اصلاحی را انتخاب می‌کند که کد فصل همچنان با آن کامپایل می‌شود. برای نسخهٔ 0.11.0 و بالاتر تضمینی وجود ندارد که API مورد استفاده در مثال‌های بعدی همان باشد.

بدون دست زدن به کد، پروژه را بسازید. خروجی در مثال ۲-۲ آمده است.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<Listing number="2-2" caption="خروجی `cargo build` پس از افزودن وابستگی `rand`">


```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```

</Listing>

ممکن است شمارهٔ نسخه‌ها متفاوت باشد، ولی به‌لطف SemVer با کد سازگار می‌مانند. خط‌های خروجی نیز ممکن است بسته به سیستم‌عامل فرق کنند یا به ترتیب دیگری ظاهر شوند.

وقتی وابستگی بیرونی اضافه می‌کنیم، Cargo تازه‌ترین نسخهٔ اجزای مورد نیاز آن را از *رجیستری* می‌گیرد. رجیستری نسخه‌ای از داده‌های [Crates.io][cratesio] است، جایی که اعضای جامعهٔ Rust پروژه‌های متن‌بازشان را برای استفادهٔ دیگران منتشر می‌کنند.

پس از به‌روزرسانی رجیستری، Cargo بخش `[dependencies]` را بررسی
می‌کند و هر crate فهرست‌شده‌ای را که هنوز دریافت نکرده است، دانلود
می‌کند. اگرچه در این مثال فقط `rand` را به‌عنوان وابستگی آورده‌ایم،
Cargo وابستگی‌های خودِ `rand` را هم دریافت می‌کند. سپس Rust این
crateها را کامپایل می‌کند و پروژه را با استفاده از آن‌ها می‌سازد.

اگر بلافاصله و بدون تغییر دوباره `cargo build` را اجرا کنید، فقط خط `Finished` را می‌بینید. Cargo وابستگی‌ها را پیش‌تر دریافت و کامپایل کرده است و می‌داند که تنظیمات آن‌ها در _Cargo.toml_ و خود کد تغییری نکرده‌اند. بنابراین بدون کامپایل دوباره خارج می‌شود.

اگر _src/main.rs_ را باز کنید، تغییری جزئی در آن بدهید، فایل را ذخیره کنید و دوباره پروژه را بسازید، فقط دو خط خروجی می‌بینید.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

این دو خط نشان می‌دهند که Cargo فقط تغییر کوچک _src/main.rs_ را در ساخت اعمال کرده است. وابستگی‌ها تغییر نکرده‌اند، پس Cargo از همان نسخه‌هایی استفاده می‌کند که پیش‌تر دریافت و کامپایل کرده است.

<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>

#### ساخت بازتولیدپذیر با فایل _Cargo.lock_

Cargo سازوکاری دارد که شما یا هر کس دیگری بتوانید با ساخت دوبارهٔ کد، همان خروجی را به دست آورید. تا وقتی درخواست تغییر ندهید، Cargo از همان نسخه‌های مشخص‌شدهٔ وابستگی‌ها استفاده می‌کند. فرض کنید هفتهٔ بعد نسخهٔ 0.10.2 از `rand` منتشر شود و هم خطای مهمی را برطرف کند و هم پسرفتی (regression) داشته باشد که کد شما را از کار بیندازد. برای جلوگیری از چنین تغییری، نخستین اجرای `cargo build` فایل _Cargo.lock_ را در پوشهٔ _guessing_game_ می‌سازد.

در نخستین ساخت، Cargo نسخه‌های سازگار با قیدها را پیدا می‌کند و در _Cargo.lock_ می‌نویسد. در ساخت‌های بعدی، به‌جای انتخاب دوبارهٔ نسخه‌ها، از نسخه‌های ثبت‌شده در این فایل استفاده می‌کند. به این ترتیب، ساخت به‌طور خودکار بازتولیدپذیر است. به‌کمک _Cargo.lock_، پروژه از `rand` نسخهٔ 0.10.1 استفاده می‌کند تا زمانی که صریحاً آن را به‌روزرسانی کنید. چون این فایل برای ساخت بازتولیدپذیر مهم است، معمولاً آن را همراه کد پروژه در سامانهٔ کنترل نسخه ثبت می‌کنند.

#### به‌روزرسانی یک crate برای دریافت نسخه جدید

اگر بخواهید crate را به‌روزرسانی کنید، دستور `cargo update` نسخه‌های قفل‌شده در _Cargo.lock_ را کنار می‌گذارد، تازه‌ترین نسخه‌های سازگار با قیدهای _Cargo.toml_ را پیدا می‌کند و آن‌ها را در _Cargo.lock_ می‌نویسد. در این مثال، نسخهٔ تازه باید بالاتر از 0.10.1 و پایین‌تر از 0.11.0 باشد. فرض کنید دو نسخهٔ تازهٔ 0.10.2 و 0.999.0 از `rand` منتشر شده‌اند. خروجی `cargo update` چنین خواهد بود.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo نسخهٔ 0.999.0 را کنار می‌گذارد. در فایل _Cargo.lock_ نیز می‌بینید
که نسخهٔ `rand` به 0.10.2 تغییر کرده است. برای استفاده از 0.999.0 یا
نسخه‌ای در سری 0.999._x_ باید فایل _Cargo.toml_ را به صورت زیر تغییر
دهید. در عمل این تغییر را اعمال نکنید، چون مثال‌های بعدی برای سری
`0.10` نوشته شده‌اند.

```toml
[dependencies]
rand = "0.999.0"
```

در اجرای بعدی `cargo build`، Cargo رجیستری crateهای موجود را به‌روزرسانی می‌کند و وابستگی به `rand` را با توجه به قید نسخهٔ تازه دوباره بررسی می‌کند.

در فصل ۱۴ بیشتر دربارهٔ [Cargo][doccargo]<!-- ignore --> و [اکوسیستم آن][doccratesio]<!-- ignore --> صحبت می‌کنیم. فعلاً همین مقدار کافی است. Cargo استفادهٔ دوباره از کتابخانه‌ها را آسان می‌کند و به برنامه‌نویسان Rust امکان می‌دهد پروژه‌های کوچک‌تری از ترکیب چند بسته بسازند.

<a id="generating-a-random-number"></a>

### تولید یک عدد تصادفی

اکنون با `rand` عددی برای حدس زدن تولید می‌کنیم. فایل _src/main.rs_ را مطابق مثال ۲-۳ به‌روزرسانی کنید.

<Listing number="2-3" file-name="src/main.rs" caption="افزودن کد تولید عدد تصادفی">


```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```

</Listing>

ابتدا خط `use rand::prelude::*;` را اضافه می‌کنیم. ماژول `prelude`
پرکاربردترین اجزای crate به نام `rand` را در خود دارد و دستور `use` این اجزا را
در دامنهٔ برنامه در دسترس قرار می‌دهد.

سپس دو خط به میانهٔ برنامه اضافه می‌کنیم. در خط اول، تابع `rand::rng` را
فرا می‌خوانیم تا مولد اعداد تصادفی ویژهٔ نخ در حال اجرا را به دست آوریم.
سیستم‌عامل بذر اولیهٔ این مولد را فراهم می‌کند. سپس متد `random_range` را
روی مولد فرا می‌خوانیم. این متد در صفت `RngExt` تعریف شده است. دستور
`use rand::prelude::*;` این صفت را از ماژول `rand::prelude` به دامنه
می‌آورد. متد `random_range` یک عبارت بازه‌ای می‌گیرد و عددی تصادفی در آن
بازه تولید می‌کند. عبارت `start..=end` هر دو کران بازه را در بر می‌گیرد،
پس `1..=100` یعنی عددی از ۱ تا ۱۰۰، با احتساب هر دو سر بازه.

> نکته: از پیش معلوم نیست چه چیزهایی را باید به دامنه بیاورید یا کدام متدها و توابع یک crate را فرا بخوانید. برای همین، هر crate مستنداتی برای شیوهٔ استفاده دارد. دستور `cargo doc --open` مستندات تمام وابستگی‌ها را روی رایانهٔ شما می‌سازد و در مرورگر باز می‌کند. برای آشنایی با دیگر قابلیت‌های `rand`، این دستور را اجرا کنید و در نوار کناری سمت چپ روی `rand` کلیک کنید.

خط تازهٔ دوم عدد پنهان را چاپ می‌کند تا بتوانیم برنامه را هنگام توسعه آزمایش کنیم. در نسخهٔ نهایی آن را برمی‌داریم. اگر برنامه از همان ابتدا پاسخ را نشان دهد، بازی چندان جذاب نیست.

برنامه را چند بار اجرا کنید:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

باید عددهای تصادفی متفاوتی از ۱ تا ۱۰۰ ببینید. اگر فقط هشدار دریافت کردید، می‌توانید از آن بگذرید. اگر خطایی دیدید، بررسی کنید که `rand = "0.10.1"` در فایل _Cargo.toml_ آمده باشد. نسخه‌های آینده ممکن است API متفاوتی داشته باشند. نسخه‌های سری `0.10` باید با کد این فصل کار کنند.

<a id="comparing-the-guess-to-the-secret-number"></a>
<a id="مقایسه-حدس-با-عدد-مخفی"></a>

## مقایسهٔ حدس با عدد پنهان

حالا که ورودی کاربر و عدد تصادفی را داریم، می‌توانیم آن‌ها را
مقایسه کنیم. مثال ۲-۴ این مرحله را نشان می‌دهد. در ادامه می‌بینیم
چرا این کد هنوز کامپایل نمی‌شود.

<Listing number="2-4" file-name="src/main.rs" caption="مدیریت نتیجه‌های ممکن هنگام مقایسهٔ دو عدد">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```

</Listing>

ابتدا با دستور `use` دیگری، نوع `std::cmp::Ordering` را از
کتابخانهٔ استاندارد به دامنه می‌آوریم. `Ordering` نوع شمارشی
دیگری با سه گونهٔ `Less`، `Greater` و `Equal` است. این سه
گونه نتیجه‌های ممکن مقایسهٔ دو مقدار را نشان می‌دهند.

سپس پنج خط به انتهای کد اضافه می‌کنیم که از `Ordering` استفاده
می‌کنند. متد `cmp` دو مقدار را مقایسه می‌کند و می‌توان آن را روی
هر مقدار مقایسه‌پذیری فرا خواند. آرگومان آن ارجاعی به مقداری است
که می‌خواهیم با آن مقایسه کنیم. اینجا `guess` را با
`secret_number` مقایسه می‌کنیم. متد یکی از گونه‌های `Ordering`
را که با `use` به دامنه آوردیم برمی‌گرداند. عبارت
[`match`][match]<!-- ignore --> بر اساس گونه‌ای که `cmp` برمی‌گرداند،
تعیین می‌کند بعد چه کاری انجام شود.

عبارت `match` از چند *بازو* (arm) تشکیل شده است. هر بازو
یک *الگو* (pattern) و کدی دارد که در صورت مطابقت مقدار ورودی
`match` با آن الگو اجرا می‌شود. Rust مقدار ورودی را به‌ترتیب
با الگوی هر بازو می‌سنجد. با الگوها و `match` می‌توانید حالت‌هایی
را که کد ممکن است با آن‌ها روبه‌رو شود بیان کنید و مطمئن شوید هیچ
حالتی از قلم نیفتاده است. این مباحث در فصل‌های ۶ و ۱۹ به‌تفصیل
بررسی می‌شوند.

فرض کنید کاربر ۵۰ را حدس زده و این بار عدد پنهان ۳۸ است.

وقتی کد ۵۰ را با ۳۸ مقایسه می‌کند، چون ۵۰ بزرگ‌تر است، `cmp`
مقدار `Ordering::Greater` را برمی‌گرداند. `match` الگوها را
به‌ترتیب بررسی می‌کند. چون الگوی بازوی نخست، `Ordering::Less`،
با مقدار ورودی مطابقت ندارد، از کد آن می‌گذرد. الگوی بازوی بعدی،
`Ordering::Greater`، با مقدار ورودی مطابقت دارد. کد همین بازو
اجرا می‌شود و `Too big!` را روی صفحه چاپ می‌کند. `match` پس از
نخستین مطابقت پایان می‌یابد، بنابراین در این حالت به بازوی آخر
نمی‌رسد.

کد مثال ۲-۴ هنوز کامپایل نمی‌شود. آن را امتحان کنید.

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

بخش اصلی پیام خطا از *ناسازگاری نوع‌ها* خبر می‌دهد. Rust سامانهٔ
نوع ایستا و قوی دارد، اما نوع‌ها را هم استنباط می‌کند. وقتی
`let mut guess = String::new()` را نوشتیم، Rust خودش تشخیص داد
که نوع `guess` باید `String` باشد و لازم نبود نوع را بنویسیم.
در مقابل، `secret_number` نوع عددی دارد. چند نوع عددی Rust،
از جمله `i32`، عدد صحیح ۳۲ بیتی، `u32`، عدد صحیح ۳۲ بیتی
بدون علامت، و `i64`، عدد صحیح ۶۴ بیتی، می‌توانند مقدارهای ۱
تا ۱۰۰ را نگه دارند. اگر اطلاعات دیگری نوع متفاوتی را ایجاب
نکند، Rust به‌طور پیش‌فرض `i32` را برای `secret_number` در نظر
می‌گیرد. خطا رخ می‌دهد چون Rust نمی‌تواند یک رشته را با یک عدد
مقایسه کند.

می‌خواهیم `String` ورودی را به نوعی عددی تبدیل کنیم تا بتوانیم آن
را با عدد پنهان مقایسه کنیم. برای این کار، خطی به بدنهٔ `main`
اضافه می‌کنیم.

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

خطی که اضافه کرده‌ایم این است.

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

متغیر تازه‌ای به نام `guess` می‌سازیم، هرچند برنامه از قبل متغیری
با همین نام دارد. Rust اجازه می‌دهد تعریف تازه، تعریف قبلی
`guess` را بپوشاند. با این قابلیت که *پوشاندن* (shadowing)
نام دارد، می‌توانیم نام `guess` را دوباره به کار ببریم و لازم
نیست دو نام مانند `guess_str` و `guess` داشته باشیم. در
[فصل ۳][shadowing]<!-- ignore --> این قابلیت را دقیق‌تر بررسی
می‌کنیم. یکی از کاربردهای رایج آن تبدیل مقداری از یک نوع به
نوعی دیگر است.

متغیر تازه را به نتیجهٔ عبارت `guess.trim().parse()` پیوند
می‌دهیم. `guess` در سمت راست همان متغیر قبلی است که ورودی را
به‌شکل رشته نگه می‌دارد. متد `trim` روی `String` فاصله‌ها و
دیگر نویسه‌های سفید ابتدا و انتهای رشته را حذف می‌کند تا
بتوانیم رشته را به `u32` تبدیل کنیم. کاربر برای اینکه
`read_line` حدس را دریافت کند، باید <kbd>Enter</kbd> را بزند.
این کار نویسهٔ پایان خط را به رشته اضافه می‌کند. مثلاً اگر
کاربر <kbd>5</kbd> و سپس <kbd>Enter</kbd> را بزند، مقدار
`guess` به‌شکل `5\n` است. `\n` نشانهٔ خط جدید است. در ویندوز،
زدن <kbd>Enter</kbd> نویسهٔ بازگشت به ابتدای خط و نویسهٔ خط جدید
را اضافه می‌کند، یعنی `\r\n`. متد `trim`، بخش `\n` یا
`\r\n` را برمی‌دارد و فقط `5` می‌ماند.

متد [`parse` روی رشته‌ها][parse]<!-- ignore --> رشته را به
نوع دیگری تبدیل می‌کند. اینجا از آن برای تبدیل رشته به عدد
استفاده می‌کنیم. با `let guess: u32` نوع عدد مورد نظر را دقیق
مشخص می‌کنیم. دونقطه (`:`) بعد از `guess` نشان می‌دهد که نوع
متغیر را صریح می‌نویسیم. Rust چند نوع عددی داخلی دارد. نوع
`u32` عدد صحیح ۳۲ بیتی بدون علامت است و برای عددهای مثبت کوچک
انتخاب مناسبی است. در [فصل ۳][integers]<!-- ignore --> با
نوع‌های عددی دیگر آشنا می‌شوید.

چون نوع `guess` را `u32` نوشته‌ایم و آن را با `secret_number`
مقایسه می‌کنیم، Rust استنباط می‌کند که نوع `secret_number` نیز
`u32` است. اکنون هر دو مقدار هم‌نوع‌اند.

متد `parse` تنها در صورتی موفق می‌شود که بتواند از نویسه‌های
رشته عدد بسازد. مثلاً رشتهٔ `A👍%` به عدد تبدیل نمی‌شود.
چون `parse` نیز ممکن است خطا بدهد، مانند `read_line` مقداری
از نوع `Result` برمی‌گرداند. پیش‌تر این نوع را در بخش
[«مدیریت خطای احتمالی با `Result`»](#handling-potential-failure-with-result)<!-- ignore -->
دیدیم. این بار هم از `expect` استفاده می‌کنیم. اگر `parse`
نتواند عدد بسازد و گونهٔ `Err` را برگرداند، `expect` بازی را
متوقف و پیام داده‌شده را چاپ می‌کند. اگر تبدیل موفق باشد،
`parse` گونهٔ `Ok` را برمی‌گرداند و `expect` عدد درون آن
را به ما می‌دهد.

اکنون برنامه را اجرا کنید.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

برنامه با وجود فاصله‌های پیش از حدس تشخیص داد که کاربر ۷۶ را
وارد کرده است. برنامه را چند بار اجرا کنید و رفتار آن را با
حدس درست، عددی بزرگ‌تر و عددی کوچک‌تر بررسی کنید.

بیشتر بخش‌های بازی آماده‌اند، اما کاربر هنوز فقط یک بار می‌تواند
حدس بزند. با افزودن حلقه این رفتار را تغییر می‌دهیم.

<a id="اجازه-دادن-به-چندین-حدس-با-استفاده-از-حلقه"></a>

## استفاده از حلقه برای چند بار حدس زدن

کلیدواژهٔ `loop` حلقه‌ای بی‌پایان می‌سازد. حلقه‌ای به برنامه اضافه
می‌کنیم تا کاربر چند فرصت برای حدس زدن داشته باشد.

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

از خط درخواست حدس به بعد، همهٔ کد را به درون حلقه منتقل کرده‌ایم.
تورفتگی هر خط درون حلقه را چهار فاصله بیشتر کنید و برنامه را
دوباره اجرا کنید. حالا برنامه مدام حدس دیگری می‌خواهد و مشکل
تازه‌ای پیدا می‌شود. ظاهراً کاربر راهی برای خروج ندارد.

کاربر همیشه می‌تواند با میانبر <kbd>Ctrl</kbd>–<kbd>C</kbd>
اجرای برنامه را قطع کند. راه دیگری هم برای خروج هست. در
[بخش مقایسهٔ حدس با عدد پنهان](#comparing-the-guess-to-the-secret-number)<!-- ignore -->
دیدیم که اگر ورودی عدد نباشد، برنامه متوقف می‌شود. می‌توانیم از
همین رفتار برای خروج استفاده کنیم.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

با وارد کردن `quit` از بازی خارج می‌شوید، ولی هر ورودی
غیرعددی دیگری هم همین اثر را دارد. این رفتار چندان مناسب
نیست. بازی باید پس از حدس درست هم تمام شود.

<a id="quitting-after-a-correct-guess"></a>

### خروج پس از حدس درست

یک دستور `break` اضافه می‌کنیم تا بازی پس از برنده شدن کاربر
تمام شود.

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

با قرار دادن `break` بعد از چاپ `You win!`، برنامه هنگام
حدس درست از حلقه خارج می‌شود. خروج از حلقه به اجرای برنامه
هم پایان می‌دهد، چون حلقه آخرین بخش `main` است.

### مدیریت ورودی نامعتبر

برای بهتر شدن رفتار بازی، می‌خواهیم برنامه ورودی غیرعددی را
نادیده بگیرد تا کاربر بتواند دوباره حدس بزند. همان‌طور که در
مثال ۲-۵ می‌بینید، خطی را تغییر می‌دهیم که `guess` را از
`String` به `u32` تبدیل می‌کند.

<Listing number="2-5" file-name="src/main.rs" caption="نادیده گرفتن حدس غیرعددی و درخواست حدس دوباره">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```

</Listing>

فراخوانی `expect` را با یک عبارت `match` جایگزین می‌کنیم تا
برنامه خطا را مدیریت کند و متوقف نشود. `parse` از نوع
`Result` مقدار برمی‌گرداند و `Result` نوعی شمارشی با دو
گونهٔ `Ok` و `Err` است. همان‌طور که پیش‌تر برای نتیجهٔ
`Ordering` از متد `cmp` انجام دادیم، اینجا هم از `match`
استفاده می‌کنیم.

اگر `parse` رشته را با موفقیت به عدد تبدیل کند، مقدار `Ok`
حاوی آن عدد را برمی‌گرداند. `Ok` با الگوی بازوی نخست
مطابقت دارد و عبارت `match` همان `num` را برمی‌گرداند که
`parse` درون `Ok` گذاشته است. این عدد در متغیر تازهٔ
`guess` قرار می‌گیرد.

اگر `parse` نتواند رشته را به عدد تبدیل کند، مقدار `Err`
حاوی اطلاعات خطا را برمی‌گرداند. `Err` با `Ok(num)` در
بازوی نخست مطابقت ندارد، اما با `Err(_)` در بازوی دوم
مطابقت دارد. زیرخط (`_`) الگویی است که هر مقداری را
می‌پذیرد. در این مثال، `Err(_)` هر مقدار `Err` را با
هر محتوایی می‌پذیرد. بنابراین برنامه دستور `continue` را
در بازوی دوم اجرا می‌کند، به دور بعدی `loop` می‌رود و حدس
تازه‌ای می‌خواهد. به این ترتیب، همهٔ خطاهای احتمالی `parse`
نادیده گرفته می‌شوند.

حالا برنامه باید مطابق انتظار کار کند. آن را امتحان کنید.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

تنها یک تغییر کوچک مانده است. برنامه هنوز عدد پنهان را
چاپ می‌کند. این کار برای آزمایش سودمند بود، اما پاسخ بازی را
لو می‌دهد. دستور `println!` مربوط به عدد پنهان را حذف
کنید. کد نهایی در مثال ۲-۶ آمده است.

<Listing number="2-6" file-name="src/main.rs" caption="کد کامل بازی حدس عدد">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```

</Listing>

تبریک! بازی حدس عدد را ساختید.

## خلاصه

در این پروژه، چند مفهوم Rust را در عمل به کار بردید، از
جمله `let`، `match`، توابع و crateهای بیرونی. در چند فصل
بعد با این مفاهیم دقیق‌تر آشنا می‌شوید. فصل ۳ به مفاهیم
مشترک بیشتر زبان‌های برنامه‌نویسی، مانند متغیرها، نوع‌های
داده و توابع می‌پردازد و کاربردشان را در Rust نشان می‌دهد.
فصل ۴ مالکیت را بررسی می‌کند که Rust را از زبان‌های دیگر
متمایز می‌کند. فصل ۵ دربارهٔ ساختارها و نحو متدهاست و
فصل ۶ سازوکار نوع‌های شمارشی را توضیح می‌دهد.

[prelude]: https://doc.rust-lang.org/std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: https://doc.rust-lang.org/std/string/struct.String.html
[iostdin]: https://doc.rust-lang.org/std/io/struct.Stdin.html
[read_line]: https://doc.rust-lang.org/std/io/struct.Stdin.html#method.read_line
[result]: https://doc.rust-lang.org/std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: https://doc.rust-lang.org/std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: https://doc.rust-lang.org/std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
