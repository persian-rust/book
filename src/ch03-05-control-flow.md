<a id="control-flow"></a>
<a id="کنترل-جریان"></a>

## جریان کنترل

در بیشتر زبان‌های برنامه‌نویسی می‌توان کدی را فقط وقتی شرطی
برقرار است اجرا کرد، یا تا وقتی شرط برقرار است آن را بارها
اجرا کرد. در Rust رایج‌ترین سازوکارهای کنترل جریان اجرا،
عبارت‌های `if` و حلقه‌ها هستند.

<a id="عبارات-if"></a>

### عبارت‌های `if`

با عبارت `if` می‌توانید مسیر اجرای کد را بر اساس یک شرط
تعیین کنید. اگر شرط برقرار باشد، بلوک مشخص‌شده اجرا می‌شود.
اگر برقرار نباشد، برنامه از آن بلوک می‌گذرد.

برای بررسی `if`، در پوشهٔ _projects_ پروژهٔ تازه‌ای به نام
_branches_ بسازید و کد زیر را در _src/main.rs_ بنویسید.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/src/main.rs}}
```

هر عبارت `if` با کلیدواژهٔ `if` و سپس یک شرط آغاز می‌شود.
اینجا شرط بررسی می‌کند که مقدار `number` کمتر از ۵ است یا نه.
بلوک کدی که باید هنگام `true` بودن شرط اجرا شود، بلافاصله پس
از شرط و میان آکولادها قرار می‌گیرد. به بلوک‌های متناظر با
شرط‌های `if` گاهی *بازو* (arm) می‌گویند، مانند بازوهای
`match` که در بخش
[«مقایسهٔ حدس با عدد پنهان»][comparing-the-guess-to-the-secret-number]<!-- ignore -->
در فصل ۲ دیدیم.

می‌توانیم مانند این نمونه یک `else` هم اضافه کنیم تا اگر
شرط به `false` ارزیابی شد، برنامه بلوک دیگری را اجرا کند.
اگر `else` نداشته باشیم و شرط `false` باشد، برنامه بلوک
`if` را رد می‌کند و به بخش بعدی کد می‌رود.

برنامه را اجرا کنید. باید این خروجی را ببینید.

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/output.txt}}
```

مقدار `number` را چنان تغییر دهید که شرط `false` شود.

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/src/main.rs:here}}
```

برنامه را دوباره اجرا کنید و خروجی را ببینید.

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/output.txt}}
```

شرط *باید* از نوع `bool` باشد. اگر نوع دیگری داشته باشد،
خطا می‌گیریم. برای نمونه، کد زیر را امتحان کنید.

<span class="filename">نام فایل: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/src/main.rs}}
```

این بار شرط `if` مقدار `3` دارد و Rust خطا می‌دهد.

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/output.txt}}
```

پیام خطا می‌گوید Rust انتظار `bool` داشت، اما عدد صحیح دریافت
کرد. برخلاف Ruby و JavaScript، Rust نوع‌های غیربولی را خودکار
به نوع بولی تبدیل نمی‌کند. باید صریحاً یک شرط بولی به `if`
بدهید. مثلاً برای اجرای بلوک فقط هنگامی که عدد صفر نیست،
عبارت `if` را چنین می‌نویسیم.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-29-if-not-equal-0/src/main.rs}}
```

با اجرای این کد، `number was something other than zero` چاپ می‌شود.

<a id="مدیریت-شرایط-متعدد-با-else-if"></a>

#### بررسی چند شرط با `else if`

با ترکیب `if` و `else` به‌شکل `else if` می‌توانید چند
شرط را بررسی کنید.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/src/main.rs}}
```

برنامه می‌تواند یکی از چهار مسیر را طی کند. پس از اجرا،
باید این خروجی را ببینید.

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/output.txt}}
```

برنامه شرط‌ها را به‌ترتیب بررسی می‌کند و بدنهٔ نخستین بازویی
را اجرا می‌کند که شرطش به `true` ارزیابی شود. با اینکه ۶
بر ۲ بخش‌پذیر است، نه `number is divisible by 2` را
می‌بینید و نه پیام `number is not divisible by 4, 3, or 2`
را از بلوک `else`. Rust پس از یافتن نخستین شرط برقرار،
بلوک آن را اجرا می‌کند و دیگر شرط‌ها را نمی‌سنجد.

زنجیرهٔ طولانی `else if` خواندن کد را دشوار می‌کند. اگر
چند مورد دارید، بازآرایی کد را در نظر بگیرید. در فصل ۶
با `match` آشنا می‌شویم که برای چنین شاخه‌بندی‌هایی مناسب است.

<a id="استفاده-از-if-در-یک-عبارت-let"></a>

#### استفاده از `if` در دستور `let`

چون `if` یک عبارت است، می‌توانیم آن را در سمت راست دستور
`let` بیاوریم و حاصلش را به متغیر پیوند دهیم، مانند مثال ۳-۲.

<Listing number="3-2" file-name="src/main.rs" caption="پیوند دادن حاصل عبارت `if` به یک متغیر">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-02/src/main.rs}}
```

</Listing>

مقداری که به `number` پیوند می‌خورد به حاصل `if` بستگی دارد.
کد را اجرا کنید تا نتیجه را ببینید.

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-02/output.txt}}
```

حاصل هر بلوک، مقدار عبارت پایانی آن است. یک عدد به‌تنهایی هم
عبارت است. اینجا مقدار کل `if` به این بستگی دارد که کدام بلوک
اجرا شود. پس نوع نتیجهٔ همهٔ بازوها باید یکسان باشد. در مثال
۳-۲، حاصل هر دو بازوی `if` و `else` عدد صحیح `i32` بود.
اگر نوع‌ها مانند نمونهٔ زیر ناسازگار باشند، خطا می‌گیریم.

<span class="filename">نام فایل: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/src/main.rs}}
```

این کد کامپایل نمی‌شود. نوع مقدارهای بازوهای `if` و `else`
ناسازگار است و Rust جای دقیق مشکل را نشان می‌دهد.

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/output.txt}}
```

حاصل عبارت در بلوک `if` عدد صحیح و حاصل عبارت در `else`
رشته است. هر متغیر باید یک نوع داشته باشد و Rust باید نوع
`number` را در زمان کامپایل به‌طور قطعی بداند تا اعتبار آن را
در هر محل استفاده بررسی کند. اگر نوع فقط هنگام اجرا مشخص می‌شد،
کامپایلر نمی‌توانست چنین بررسی‌ای انجام دهد. دنبال کردن چند
نوع احتمالی برای هر متغیر کامپایلر را پیچیده‌تر می‌کرد و از
تضمین‌هایی که می‌توانست دربارهٔ کد بدهد می‌کاست.

### تکرار با حلقه‌ها

گاهی لازم است یک بلوک بیش از یک بار اجرا شود. برای این کار،
Rust چند نوع *حلقه* دارد که بدنه را تا پایان اجرا می‌کنند و
بلافاصله از آغاز آن شروع می‌کنند. برای آزمودن حلقه‌ها، پروژهٔ
تازه‌ای به نام _loops_ بسازید.

Rust سه نوع حلقه دارد: `loop`، `while` و `for`. هر سه
را امتحان می‌کنیم.

#### تکرار کد با `loop`

کلیدواژهٔ `loop` به Rust می‌گوید بلوک را بارها اجرا کند.
این تکرار تا وقتی صریحاً فرمان توقف بدهید ادامه دارد و در
غیر این صورت بی‌پایان است.

برای نمونه، فایل _src/main.rs_ را در پوشهٔ _loops_ چنین تغییر دهید.

<span class="filename">نام فایل: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-loop/src/main.rs}}
```

پس از اجرا، برنامه `again!` را پی‌درپی چاپ می‌کند تا آن را
دستی متوقف کنیم. بیشتر ترمینال‌ها از میانبر
<kbd>Ctrl</kbd>–<kbd>C</kbd> برای قطع برنامه‌ای که در حلقه‌ای
بی‌پایان مانده است پشتیبانی می‌کنند. امتحانش کنید.

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-32-loop
cargo run
CTRL-C
-->

```console
$ cargo run
   Compiling loops v0.1.0 (file:///projects/loops)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.08s
     Running `target/debug/loops`
again!
again!
again!
again!
^Cagain!
```

نماد `^C` جای فشردن <kbd>Ctrl</kbd>–<kbd>C</kbd> را نشان می‌دهد.

بسته به اینکه هنگام دریافت سیگنال وقفه، اجرای کد در کدام بخش
حلقه باشد، ممکن است پس از `^C` هم `again!` چاپ شود.

در خود کد نیز می‌توان از حلقه خارج شد. با کلیدواژهٔ `break`
در بدنهٔ حلقه تعیین می‌کنیم چه وقت تکرار متوقف شود. در بخش
[«خروج پس از حدس درست»][quitting-after-a-correct-guess]<!-- ignore -->
از فصل ۲، وقتی کاربر با حدس درست برنده شد، از همین راه به
اجرای برنامه پایان دادیم.

در بازی حدس عدد از `continue` هم استفاده کردیم. این دستور
باقی‌ماندهٔ کد در دور جاری حلقه را رد می‌کند و به دور بعد می‌رود.

#### بازگرداندن مقادیر از حلقه‌ها

یکی از کاربردهای `loop` تکرار عملیاتی است که ممکن است موفق
نشود، مانند بررسی اینکه نخی (thread) کارش را تمام کرده است
یا نه. گاهی لازم است نتیجهٔ عملیات را از حلقه به بقیهٔ کد
بدهید. برای این کار مقدار مورد نظر را پس از `break` می‌نویسیم
تا پس از پایان حلقه به‌عنوان حاصل آن در دسترس باشد.

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-33-return-value-from-loop/src/main.rs}}
```

پیش از حلقه، متغیر `counter` را با مقدار `0` تعریف می‌کنیم.
سپس `result` را برای نگه داشتن حاصل حلقه تعریف می‌کنیم. در
هر دور، `1` به `counter` می‌افزاییم و می‌سنجیم که به `10`
رسیده است یا نه. وقتی به `10` رسید، با `break` مقدار
`counter * 2` را برمی‌گردانیم. پس از حلقه، نقطه‌ویرگول به
دستوری که مقدار را به `result` می‌دهد پایان می‌بخشد. در آخر،
مقدار `result` که اینجا `20` است چاپ می‌شود.

درون حلقه می‌توانید از `return` نیز استفاده کنید. `break`
تنها از حلقهٔ مربوط خارج می‌شود، اما `return` همیشه از تابع
جاری خارج می‌شود.

<a id="loop-labels-to-disambiguate-between-multiple-loops"></a>
<a id="برچسب-حلقهها-برای-رفع-ابهام-بین-چندین-حلقه"></a>

#### مشخص کردن حلقه با برچسب

در حلقه‌های تودرتو، `break` و `continue` به‌طور پیش‌فرض روی
داخلی‌ترین حلقه در همان نقطه اثر می‌گذارند. می‌توانید برای حلقه
*برچسب* بگذارید و آن را همراه `break` یا `continue` بنویسید تا
دستور روی حلقهٔ برچسب‌دار اثر بگذارد. برچسب باید با تک‌نقل‌قول
شروع شود. نمونهٔ زیر دو حلقهٔ تودرتو دارد.

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/src/main.rs}}
```

حلقهٔ بیرونی برچسب `'counting_up` دارد و از ۰ تا ۲ رو به بالا
می‌شمارد. حلقهٔ داخلی بدون برچسب از ۱۰ تا ۹ رو به پایین می‌شمارد.
نخستین `break` برچسب ندارد و فقط از حلقهٔ داخلی خارج می‌شود.
دستور `break 'counting_up;` از حلقهٔ بیرونی خارج می‌شود.
خروجی چنین است.

```console
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/output.txt}}
```

<a id="conditional-loops-with-while"></a>
<a id="حلقههای-شرطی-با-while"></a>

#### ساده کردن حلقه‌های شرطی با `while`

برنامه اغلب باید در حلقه شرطی را ارزیابی کند. تا وقتی شرط
`true` باشد، حلقه اجرا می‌شود. وقتی شرط دیگر برقرار نباشد،
می‌توان با `break` حلقه را متوقف کرد. می‌توانید این رفتار
را با ترکیب `loop`، `if`، `else` و `break` پیاده‌سازی و
آزمایش کنید. این الگو آن‌قدر رایج است که Rust سازه‌ای داخلی
به نام `while` برای آن دارد. در مثال ۳-۳، با `while` سه
دور شمارش معکوس انجام می‌دهیم و پس از حلقه پیامی چاپ می‌کنیم
و از برنامه خارج می‌شویم.

<Listing number="3-3" file-name="src/main.rs" caption="اجرای کد با حلقهٔ `while` تا وقتی شرط `true` است">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-03/src/main.rs}}
```

</Listing>

این سازه کد را خواناتر می‌کند و بیشتر تودرتویی لازم برای
ترکیب `loop`، `if`، `else` و `break` را برمی‌دارد. تا
وقتی شرط به `true` ارزیابی شود، بدنه اجرا می‌شود. در غیر
این صورت، اجرا از حلقه خارج می‌شود.

<a id="تکرار-از-طریق-یک-مجموعه-با-for"></a>

<a id="looping-through-a-collection-with-for"></a>

#### پیمایش مجموعه با `for`

می‌توان با `while` عناصر مجموعه‌ای مانند آرایه را پیمایش
کرد. حلقهٔ مثال ۳-۴ تک‌تک عناصر آرایهٔ `a` را چاپ می‌کند.

<Listing number="3-4" file-name="src/main.rs" caption="پیمایش عناصر مجموعه با حلقهٔ `while`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-04/src/main.rs}}
```

</Listing>

کد از اندیس `0` شروع می‌کند و هر بار به اندیس بعدی می‌رود.
پس از پردازش عنصر آخر، وقتی شرط `index < 5` دیگر `true`
نیست، حلقه پایان می‌یابد. اجرای برنامه همهٔ عناصر را چاپ می‌کند.

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-04/output.txt}}
```

هر پنج مقدار آرایه در ترمینال دیده می‌شوند. با اینکه `index`
سرانجام به `5` می‌رسد، حلقه پیش از تلاش برای خواندن عنصر ششم
متوقف می‌شود.

این روش مستعد خطاست. اگر اندیس یا شرط اشتباه باشد، برنامه
ممکن است دچار panic شود. مثلاً اگر `a` را به چهار عنصر
کاهش دهید ولی فراموش کنید شرط را به `while index < 4`
تغییر دهید، برنامه متوقف می‌شود. این روش کندتر هم هست، چون
کامپایلر کدی اضافه می‌کند که در هر دور و در زمان اجرا بررسی
می‌کند اندیس در محدودهٔ آرایه باشد.

راه کوتاه‌تر، حلقهٔ `for` است که کد را برای هر عنصر مجموعه
اجرا می‌کند. نمونهٔ آن در مثال ۳-۵ آمده است.

<Listing number="3-5" file-name="src/main.rs" caption="پیمایش عناصر مجموعه با حلقهٔ `for`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-05/src/main.rs}}
```

</Listing>

خروجی با مثال ۳-۴ یکسان است. مهم‌تر اینکه کد ایمن‌تر شده است
و دیگر خطر عبور از انتهای آرایه یا جا انداختن برخی عناصر وجود
ندارد. کد ماشینی حاصل از `for` ممکن است کارآمدتر هم باشد،
چون در هر دور نیازی به مقایسهٔ اندیس با طول آرایه نیست.

با `for`، اگر تعداد عناصر آرایه تغییر کند، نیازی به تغییر
بخش دیگری از کد ندارید. این در روش مثال ۳-۴ لازم بود.

ایمنی و اختصار، `for` را به رایج‌ترین نوع حلقه در Rust تبدیل
کرده‌اند. حتی برای اجرای کد به تعداد معین، مانند شمارش معکوس
با `while` در مثال ۳-۳، بیشتر برنامه‌نویسان Rust از `for`
استفاده می‌کنند. برای این کار از `Range` کتابخانهٔ استاندارد
کمک می‌گیریم که عددها را به‌ترتیب از یک کران تا پیش از کران
دیگر تولید می‌کند.

در شمارش معکوس زیر، از `for` و متدی به نام `rev` که
هنوز بررسی نکرده‌ایم استفاده می‌کنیم تا ترتیب بازه معکوس شود.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-34-for-range/src/main.rs}}
```

این شکل کد خواناتر است، این‌طور نیست؟

## خلاصه

این فصل مفصل را به پایان رساندید و با متغیرها، نوع‌های دادهٔ
نرده‌ای و مرکب، توابع، توضیح‌های کد، عبارت‌های `if` و حلقه‌ها
آشنا شدید. برای تمرین، برنامه‌هایی بنویسید که کارهای زیر را
انجام دهند:

- دما را بین فارنهایت و سلسیوس تبدیل کنند.
- جملهٔ *n*ام دنبالهٔ فیبوناچی را به دست آورند.
- با استفاده از تکرارهای سرود کریسمس «The Twelve Days of Christmas»،
  متن آن را چاپ کنند.

در فصل بعد به *مالکیت* می‌پردازیم، مفهومی در Rust که در بیشتر
زبان‌های برنامه‌نویسی رایج نیست.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[quitting-after-a-correct-guess]: ch02-00-guessing-game-tutorial.html#quitting-after-a-correct-guess
