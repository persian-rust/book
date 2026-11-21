<a id="using-threads-to-run-code-simultaneously"></a>

## اجرای هم‌زمان کد با ریسه‌ها

در بیشتر سیستم‌عامل‌های امروزی، کد برنامه در یک *فرایند* (process) اجرا می‌شود و سیستم‌عامل چند فرایند را هم‌زمان مدیریت می‌کند. درون یک برنامه هم می‌توان بخش‌های مستقلی داشت که هم‌زمان اجرا شوند. به واحدهای اجرای این بخش‌ها *ریسه* (thread) می‌گوییم. مثلاً یک وب‌سرور می‌تواند چند ریسه داشته باشد تا هم‌زمان به چند درخواست پاسخ دهد.

تقسیم محاسبات برنامه میان چند ریسه می‌تواند کارایی را بهتر کند، اما پیچیدگی را هم افزایش می‌دهد. هیچ تضمین ذاتی برای ترتیب اجرای بخش‌های کد در ریسه‌های مختلف وجود ندارد. این وضعیت می‌تواند مشکلات زیر را به وجود آورد:

- شرط رقابتی (race condition)، وقتی ترتیب دسترسی ریسه‌ها به داده یا منابع نتیجه را تغییر می‌دهد.
- بن‌بست (deadlock)، وقتی دو ریسه منتظر یکدیگر می‌مانند و هیچ‌کدام نمی‌توانند ادامه دهند.
- اشکال‌هایی که فقط در شرایط خاص رخ می‌دهند و بازتولید و رفع مطمئنشان دشوار است.

راست می‌کوشد پیامدهای منفی کار با ریسه‌ها را کاهش دهد. بااین‌حال، برنامه‌نویسی چندریسه‌ای همچنان به دقت نیاز دارد و ساختار کد آن با برنامهٔ تک‌ریسه‌ای فرق می‌کند.

زبان‌های برنامه‌نویسی ریسه‌ها را به شیوه‌های گوناگون پیاده‌سازی می‌کنند. بسیاری از سیستم‌عامل‌ها برای ساخت ریسهٔ تازه API دارند. کتابخانهٔ استاندارد راست از مدل *یک‌به‌یک* استفاده می‌کند که در آن هر ریسهٔ زبان یک ریسهٔ متناظر در سیستم‌عامل دارد. بعضی کریت‌ها مدل‌های دیگری ارائه می‌دهند که مزایا و هزینه‌های متفاوتی دارند. سازوکار ناهمگام راست، که در فصل بعد می‌بینیم، راه دیگری برای هم‌روندی است.

<a id="creating-a-new-thread-with-spawn"></a>

### ساخت ریسهٔ تازه با `spawn`

برای ساخت ریسه، `thread::spawn` را فراخوانی می‌کنیم و بستاری حاوی کدی را که باید در ریسهٔ تازه اجرا شود به آن می‌دهیم. در فصل ۱۳ با بستارها آشنا شدیم. در قطعه‌کد ۱۶-۱، ریسهٔ اصلی و ریسهٔ تازه هرکدام متن متفاوتی چاپ می‌کنند.

<Listing number="16-1" file-name="src/main.rs" caption="چاپ متن‌های متفاوت در ریسهٔ اصلی و ریسهٔ تازه">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-01/src/main.rs}}
```

</Listing>

با پایان ریسهٔ اصلی برنامهٔ راست، همهٔ ریسه‌های ساخته‌شده متوقف می‌شوند، حتی اگر هنوز کارشان تمام نشده باشد. خروجی ممکن است در هر اجرا کمی فرق کند، اما شبیه نمونهٔ زیر است:

```text
hi number 1 from the main thread!
hi number 1 from the spawned thread!
hi number 2 from the main thread!
hi number 2 from the spawned thread!
hi number 3 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the main thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
```

`thread::sleep` اجرای ریسهٔ فعلی را برای مدت کوتاهی متوقف می‌کند و به ریسه‌ای دیگر فرصت اجرا می‌دهد. شاید ریسه‌ها به‌نوبت اجرا شوند، اما ترتیب به زمان‌بندی سیستم‌عامل بستگی دارد. در این اجرا، ریسهٔ اصلی اول چاپ کرد، هرچند دستور چاپ ریسهٔ تازه زودتر در کد آمده است. ریسهٔ تازه قرار بود تا `i` برابر با `9` چاپ کند، اما تا پیش از پایان ریسهٔ اصلی فقط به `5` رسید.

اگر فقط خروجی ریسهٔ اصلی را دیدید یا خروجی دو ریسه در هم نیامیخت، کران بازه‌ها را بالا ببرید تا سیستم‌عامل فرصت بیشتری برای جابه‌جایی میان ریسه‌ها داشته باشد.

<a id="waiting-for-all-threads-to-finish-using-join-handles"></a>
<a id="waiting-for-all-threads-to-finish"></a>

### انتظار برای پایان همهٔ ریسه‌ها

در قطعه‌کد ۱۶-۱، پایان ریسهٔ اصلی معمولاً ریسهٔ تازه را زودتر از موعد متوقف می‌کند. چون ترتیب اجرا تضمین نشده است، حتی ممکن است ریسهٔ تازه اصلاً فرصت اجرا پیدا نکند.

برای رفع این مشکل، مقدار بازگشتی `thread::spawn` را در متغیری نگه می‌داریم. نوع این مقدار `JoinHandle<T>` است. با فراخوانی `join` روی این دستگیرهٔ دارای مالکیت، ریسهٔ فراخواننده تا پایان ریسهٔ متناظر منتظر می‌ماند. قطعه‌کد ۱۶-۲ نشان می‌دهد چگونه با دستگیرهٔ ریسهٔ ساخته‌شده در قطعه‌کد ۱۶-۱، پایان آن را پیش از خروج از `main` تضمین کنیم.

<Listing number="16-2" file-name="src/main.rs" caption="نگه داشتن JoinHandle برای انتظار تا پایان ریسه">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-02/src/main.rs}}
```

</Listing>

فراخوانی `join` ریسهٔ فعلی را تا پایان ریسه‌ای که دستگیره نمایندگی می‌کند *مسدود* می‌کند. ریسهٔ مسدود در این مدت نمی‌تواند به کار بعدی برسد یا خارج شود. چون `join` را پس از حلقهٔ `for` ریسهٔ اصلی گذاشته‌ایم، خروجی قطعه‌کد ۱۶-۲ ممکن است چنین باشد:

```text
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 1 from the spawned thread!
hi number 3 from the main thread!
hi number 2 from the spawned thread!
hi number 4 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
```

خروجی دو ریسه در هم می‌آمیزد. ریسهٔ اصلی به‌دلیل فراخوانی `handle.join()` تا پایان ریسهٔ تازه منتظر می‌ماند.

حالا ببینیم اگر `handle.join()` را پیش از حلقهٔ `for` در `main` بگذاریم، چه اتفاقی می‌افتد:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/no-listing-01-join-too-early/src/main.rs}}
```

</Listing>

ریسهٔ اصلی ابتدا منتظر پایان ریسهٔ تازه می‌ماند و سپس حلقهٔ خودش را اجرا می‌کند. در نتیجه خروجی دو ریسه دیگر در هم نمی‌آمیزد:

```text
hi number 1 from the spawned thread!
hi number 2 from the spawned thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 3 from the main thread!
hi number 4 from the main thread!
```

حتی جزئی کوچکی مانند محل فراخوانی `join` می‌تواند تعیین کند که بخش‌های مورد نظر از دو ریسه هم‌زمان اجرا شوند یا پی‌درپی.

<a id="using-move-closures-with-threads"></a>

### استفاده از بستارهای `move` با ریسه‌ها

اغلب برای بستاری که به `thread::spawn` می‌دهیم از کلیدواژهٔ `move` استفاده می‌کنیم تا بستار مقادیرِ گرفته‌شده از محیط را با مالکیت در اختیار بگیرد و همراه خود به ریسهٔ تازه ببرد. در فصل ۱۳، بخش [«گرفتن مرجع یا انتقال مالکیت»][capture]<!-- ignore -->، کاربرد `move` در بستارها را بررسی کردیم. اینجا بر کاربرد آن با `thread::spawn` تمرکز می‌کنیم.

در قطعه‌کد ۱۶-۱، بستاری که به `thread::spawn` می‌دهیم آرگومانی ندارد و از محیط ریسهٔ اصلی هم داده‌ای نمی‌گیرد. برای استفاده از دادهٔ ریسهٔ اصلی، بستار باید مقادیر مورد نیاز را از محیط بگیرد. قطعه‌کد ۱۶-۳ تلاش می‌کند برداری را در ریسهٔ اصلی بسازد و در ریسهٔ تازه از آن استفاده کند. این نسخه هنوز کامپایل نمی‌شود.

<Listing number="16-3" file-name="src/main.rs" caption="تلاش برای استفاده از بردار ساخته‌شده در ریسهٔ اصلی، در ریسه‌ای دیگر">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-03/src/main.rs}}
```

</Listing>

بستار از `v` استفاده می‌کند، پس آن را از محیط می‌گیرد. از آنجا که `thread::spawn` بستار را در ریسه‌ای تازه اجرا می‌کند، انتظار داریم در آن ریسه به `v` دسترسی داشته باشیم. بااین‌حال، کامپایلر این خطا را گزارش می‌کند:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-03/output.txt}}
```

راست شیوهٔ گرفتن `v` را استنباط می‌کند. چون `println!` فقط به مرجع نیاز دارد، بستار تلاش می‌کند `v` را قرض بگیرد. کامپایلر نمی‌تواند زمان پایان ریسهٔ تازه را تعیین کند و در نتیجه نمی‌تواند معتبر ماندن مرجع به `v` را تضمین کند.

قطعه‌کد ۱۶-۴ موقعیتی را نشان می‌دهد که در آن مرجع به `v` ممکن است نامعتبر شود.

<Listing number="16-4" file-name="src/main.rs" caption="تلاش برای گرفتن مرجع به v در حالی که ریسهٔ اصلی آن را پاک‌سازی می‌کند">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-04/src/main.rs}}
```

</Listing>

اگر اجرای چنین کدی مجاز بود، ممکن بود ریسهٔ تازه بلافاصله پس از ساخت از نوبت اجرا کنار برود. این ریسه مرجعی به `v` دارد، اما ریسهٔ اصلی فوراً با تابع `drop` که در فصل ۱۵ دیدیم، `v` را پاک‌سازی می‌کند. وقتی ریسهٔ تازه شروع به اجرا کند، دیگر نه `v` و نه مرجع به آن معتبر خواهد بود.

برای رفع خطای قطعه‌کد ۱۶-۳، می‌توانیم پیشنهاد کامپایلر را به کار بگیریم:

```text
help: to force the closure to take ownership of `v` (and any other referenced variables), use the `move` keyword
  |
6 |     let handle = thread::spawn(move || {
  |                                ++++
```

با نوشتن `move` پیش از بستار، آن را وادار می‌کنیم مقادیر مورد استفاده را با مالکیت بگیرد و صرفاً آن‌ها را قرض نگیرد. تغییر نشان‌داده‌شده در قطعه‌کد ۱۶-۵ کامپایل می‌شود و مطابق انتظار اجرا خواهد شد.

<Listing number="16-5" file-name="src/main.rs" caption="گرفتن مالکیت مقادیر مورد استفادهٔ بستار با move">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-05/src/main.rs}}
```

</Listing>

شاید بخواهیم قطعه‌کد ۱۶-۴ را هم که در آن ریسهٔ اصلی `drop` را فراخوانی می‌کند، به همین شیوه اصلاح کنیم. اما با افزودن `move`، مالکیت `v` به محیط بستار منتقل می‌شود و دیگر نمی‌توانیم آن را در ریسهٔ اصلی به `drop` بدهیم. این بار خطای زیر را می‌گیریم:

```console
{{#include ../listings/ch16-fearless-concurrency/output-only-01-move-drop/output.txt}}
```

در قطعه‌کد ۱۶-۳، قرض گرفتن `v` می‌توانست مرجعی بسازد که ریسهٔ اصلی آن را نامعتبر کند. با انتقال مالکیت `v` به ریسهٔ تازه، تضمین می‌کنیم ریسهٔ اصلی دیگر از آن استفاده نکند. در قطعه‌کد ۱۶-۴، اگر همان تغییر را بدهیم و همچنان در ریسهٔ اصلی از `v` استفاده کنیم، قواعد مالکیت نقض می‌شوند. `move` شیوهٔ گرفتن مقدار را از قرض‌گیری به گرفتن با مالکیت تغییر می‌دهد و قواعد مالکیت همچنان برقرارند.

حالا که با ریسه‌ها و امکانات API آن‌ها آشنا شدیم، چند کاربردشان را بررسی می‌کنیم.

[capture]: ch13-01-closures.html#capturing-references-or-moving-ownership
