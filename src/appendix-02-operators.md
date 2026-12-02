<a id="appendix-b-operators-and-symbols"></a>

## ضمیمهٔ ب: عملگرها و نمادها

این ضمیمه واژه‌نامهٔ نحو راست است. عملگرها و نمادهایی را معرفی می‌کند که به‌تنهایی یا در مسیرها، جنریک‌ها، قیدهای تریت، ماکروها، صفت‌ها، توضیحات کد، تاپل‌ها و براکت‌ها به کار می‌روند.

<a id="operators"></a>

### عملگرها

جدول ب-۱ عملگرهای راست را همراه با نمونه‌ای از کاربرد و توضیح کوتاهی نشان می‌دهد. اگر بتوان عملگری را سربارگذاری کرد، تریت مربوط هم در جدول آمده است.

<span class="caption">جدول ب-۱: عملگرها</span>

| عملگر | نمونه | توضیح | تریت سربارگذاری |
| --- | --- | --- | --- |
| <bdi dir="ltr">`!`</bdi> | <bdi dir="ltr">`ident!(...)`</bdi>, <bdi dir="ltr">`ident!{...}`</bdi>, <bdi dir="ltr">`ident![...]`</bdi> | گسترش ماکرو |  |
| <bdi dir="ltr">`!`</bdi> | <bdi dir="ltr">`!expr`</bdi> | مکمل بیتی یا نقیض منطقی | <bdi dir="ltr">`Not`</bdi> |
| <bdi dir="ltr">`!=`</bdi> | <bdi dir="ltr">`expr != expr`</bdi> | مقایسهٔ نابرابری | <bdi dir="ltr">`PartialEq`</bdi> |
| <bdi dir="ltr">`%`</bdi> | <bdi dir="ltr">`expr % expr`</bdi> | باقی‌ماندهٔ تقسیم | <bdi dir="ltr">`Rem`</bdi> |
| <bdi dir="ltr">`%=`</bdi> | <bdi dir="ltr">`var %= expr`</bdi> | باقی‌ماندهٔ تقسیم و انتساب | <bdi dir="ltr">`RemAssign`</bdi> |
| <bdi dir="ltr">`&`</bdi> | <bdi dir="ltr">`&expr`</bdi>, <bdi dir="ltr">`&mut expr`</bdi> | قرض‌گیری |  |
| <bdi dir="ltr">`&`</bdi> | <bdi dir="ltr">`&type`</bdi>, <bdi dir="ltr">`&mut type`</bdi>, <bdi dir="ltr">`&'a type`</bdi>, <bdi dir="ltr">`&'a mut type`</bdi> | نوع ارجاع |  |
| <bdi dir="ltr">`&`</bdi> | <bdi dir="ltr">`expr & expr`</bdi> | «و» بیتی | <bdi dir="ltr">`BitAnd`</bdi> |
| <bdi dir="ltr">`&=`</bdi> | <bdi dir="ltr">`var &= expr`</bdi> | «و» بیتی و انتساب | <bdi dir="ltr">`BitAndAssign`</bdi> |
| <bdi dir="ltr">`&&`</bdi> | <bdi dir="ltr">`expr && expr`</bdi> | «و» منطقی با ارزیابی اتصال کوتاه |  |
| <bdi dir="ltr">`*`</bdi> | <bdi dir="ltr">`expr * expr`</bdi> | ضرب | <bdi dir="ltr">`Mul`</bdi> |
| <bdi dir="ltr">`*=`</bdi> | <bdi dir="ltr">`var *= expr`</bdi> | ضرب و انتساب | <bdi dir="ltr">`MulAssign`</bdi> |
| <bdi dir="ltr">`*`</bdi> | <bdi dir="ltr">`*expr`</bdi> | ارجاع‌زدایی | <bdi dir="ltr">`Deref`</bdi> |
| <bdi dir="ltr">`*`</bdi> | <bdi dir="ltr">`*const type`</bdi>, <bdi dir="ltr">`*mut type`</bdi> | نوع اشاره‌گر خام |  |
| <bdi dir="ltr">`+`</bdi> | <bdi dir="ltr">`trait + trait`</bdi>, <bdi dir="ltr">`'a + trait`</bdi> | قید ترکیبی نوع |  |
| <bdi dir="ltr">`+`</bdi> | <bdi dir="ltr">`expr + expr`</bdi> | جمع | <bdi dir="ltr">`Add`</bdi> |
| <bdi dir="ltr">`+=`</bdi> | <bdi dir="ltr">`var += expr`</bdi> | جمع و انتساب | <bdi dir="ltr">`AddAssign`</bdi> |
| <bdi dir="ltr">`,`</bdi> | <bdi dir="ltr">`expr, expr`</bdi> | جداساز آرگومان‌ها و عناصر |  |
| <bdi dir="ltr">`-`</bdi> | <bdi dir="ltr">`- expr`</bdi> | قرینهٔ عددی | <bdi dir="ltr">`Neg`</bdi> |
| <bdi dir="ltr">`-`</bdi> | <bdi dir="ltr">`expr - expr`</bdi> | تفریق | <bdi dir="ltr">`Sub`</bdi> |
| <bdi dir="ltr">`-=`</bdi> | <bdi dir="ltr">`var -= expr`</bdi> | تفریق و انتساب | <bdi dir="ltr">`SubAssign`</bdi> |
| <bdi dir="ltr">`->`</bdi> | <bdi dir="ltr">`fn(...) -> type`</bdi>, <bdi dir="ltr"><code>&vert;...&vert; -> type</code></bdi> | نوع بازگشتی تابع یا بستار |  |
| <bdi dir="ltr">`.`</bdi> | <bdi dir="ltr">`expr.ident`</bdi> | دسترسی به فیلد |  |
| <bdi dir="ltr">`.`</bdi> | <bdi dir="ltr">`expr.ident(expr, ...)`</bdi> | فراخوانی متد |  |
| <bdi dir="ltr">`.`</bdi> | <bdi dir="ltr">`expr.0`</bdi>, <bdi dir="ltr">`expr.1`</bdi>, and so on | اندیس‌گذاری تاپل |  |
| <bdi dir="ltr">`..`</bdi> | <bdi dir="ltr">`..`</bdi>, <bdi dir="ltr">`expr..`</bdi>, <bdi dir="ltr">`..expr`</bdi>, <bdi dir="ltr">`expr..expr`</bdi> | مقدار لفظی بازه با کران بالای خارج از بازه |  |
| <bdi dir="ltr">`..=`</bdi> | <bdi dir="ltr">`..=expr`</bdi>, <bdi dir="ltr">`expr..=expr`</bdi> | مقدار لفظی بازه با کران بالای داخل بازه |  |
| <bdi dir="ltr">`..`</bdi> | <bdi dir="ltr">`..expr`</bdi> | نحو به‌روزرسانی مقدار لفظی ساختار |  |
| <bdi dir="ltr">`..`</bdi> | <bdi dir="ltr">`variant(x, ..)`</bdi>, <bdi dir="ltr">`struct_type { x, .. }`</bdi> | الگوی «و بقیه» |  |
| <bdi dir="ltr">`...`</bdi> | <bdi dir="ltr">`expr...expr`</bdi> | الگوی بازه با کران بالای داخل بازه، منسوخ‌شده به سود <bdi dir="ltr">`..=`</bdi> |  |
| <bdi dir="ltr">`/`</bdi> | <bdi dir="ltr">`expr / expr`</bdi> | تقسیم | <bdi dir="ltr">`Div`</bdi> |
| <bdi dir="ltr">`/=`</bdi> | <bdi dir="ltr">`var /= expr`</bdi> | تقسیم و انتساب | <bdi dir="ltr">`DivAssign`</bdi> |
| <bdi dir="ltr">`:`</bdi> | <bdi dir="ltr">`pat: type`</bdi>, <bdi dir="ltr">`ident: type`</bdi> | قید یا مشخص کردن نوع |  |
| <bdi dir="ltr">`:`</bdi> | <bdi dir="ltr">`ident: expr`</bdi> | مقداردهی اولیه به فیلد ساختار |  |
| <bdi dir="ltr">`:`</bdi> | <bdi dir="ltr">`'a: loop {...}`</bdi> | برچسب حلقه |  |
| <bdi dir="ltr">`;`</bdi> | <bdi dir="ltr">`expr;`</bdi> | پایان دستور یا آیتم |  |
| <bdi dir="ltr">`;`</bdi> | <bdi dir="ltr">`[...; len]`</bdi> | بخشی از نحو آرایهٔ با طول ثابت |  |
| <bdi dir="ltr">`<<`</bdi> | <bdi dir="ltr">`expr << expr`</bdi> | شیفت به چپ | <bdi dir="ltr">`Shl`</bdi> |
| <bdi dir="ltr">`<<=`</bdi> | <bdi dir="ltr">`var <<= expr`</bdi> | شیفت به چپ و انتساب | <bdi dir="ltr">`ShlAssign`</bdi> |
| <bdi dir="ltr">`<`</bdi> | <bdi dir="ltr">`expr < expr`</bdi> | مقایسهٔ کوچک‌تر بودن | <bdi dir="ltr">`PartialOrd`</bdi> |
| <bdi dir="ltr">`<=`</bdi> | <bdi dir="ltr">`expr <= expr`</bdi> | مقایسهٔ کوچک‌تر یا مساوی بودن | <bdi dir="ltr">`PartialOrd`</bdi> |
| <bdi dir="ltr">`=`</bdi> | <bdi dir="ltr">`var = expr`</bdi>, <bdi dir="ltr">`ident = type`</bdi> | انتساب یا تعیین نوع برابر |  |
| <bdi dir="ltr">`==`</bdi> | <bdi dir="ltr">`expr == expr`</bdi> | مقایسهٔ برابری | <bdi dir="ltr">`PartialEq`</bdi> |
| <bdi dir="ltr">`=>`</bdi> | <bdi dir="ltr">`pat => expr`</bdi> | بخشی از نحو شاخهٔ <bdi dir="ltr">`match`</bdi> |  |
| <bdi dir="ltr">`>`</bdi> | <bdi dir="ltr">`expr > expr`</bdi> | مقایسهٔ بزرگ‌تر بودن | <bdi dir="ltr">`PartialOrd`</bdi> |
| <bdi dir="ltr">`>=`</bdi> | <bdi dir="ltr">`expr >= expr`</bdi> | مقایسهٔ بزرگ‌تر یا مساوی بودن | <bdi dir="ltr">`PartialOrd`</bdi> |
| <bdi dir="ltr">`>>`</bdi> | <bdi dir="ltr">`expr >> expr`</bdi> | شیفت به راست | <bdi dir="ltr">`Shr`</bdi> |
| <bdi dir="ltr">`>>=`</bdi> | <bdi dir="ltr">`var >>= expr`</bdi> | شیفت به راست و انتساب | <bdi dir="ltr">`ShrAssign`</bdi> |
| <bdi dir="ltr">`@`</bdi> | <bdi dir="ltr">`ident @ pat`</bdi> | بست الگو |  |
| <bdi dir="ltr">`^`</bdi> | <bdi dir="ltr">`expr ^ expr`</bdi> | «یا»ی انحصاری بیتی | <bdi dir="ltr">`BitXor`</bdi> |
| <bdi dir="ltr">`^=`</bdi> | <bdi dir="ltr">`var ^= expr`</bdi> | «یا»ی انحصاری بیتی و انتساب | <bdi dir="ltr">`BitXorAssign`</bdi> |
| <bdi dir="ltr"><code>&vert;</code></bdi> | <bdi dir="ltr"><code>pat &vert; pat</code></bdi> | گزینه‌های جایگزین در الگو |  |
| <bdi dir="ltr"><code>&vert;</code></bdi> | <bdi dir="ltr"><code>expr &vert; expr</code></bdi> | «یا»ی بیتی | <bdi dir="ltr">`BitOr`</bdi> |
| <bdi dir="ltr"><code>&vert;=</code></bdi> | <bdi dir="ltr"><code>var &vert;= expr</code></bdi> | «یا»ی بیتی و انتساب | <bdi dir="ltr">`BitOrAssign`</bdi> |
| <bdi dir="ltr"><code>&vert;&vert;</code></bdi> | <bdi dir="ltr"><code>expr &vert;&vert; expr</code></bdi> | «یا»ی منطقی با ارزیابی اتصال کوتاه |  |
| <bdi dir="ltr">`?`</bdi> | <bdi dir="ltr">`expr?`</bdi> | انتشار خطا |  |

<a id="non-operator-symbols"></a>

### نمادهای غیرعملگر

در جدول‌های بعد نمادهایی را می‌بینید که نقش عملگر ندارند و مانند فراخوانی تابع یا متد رفتار نمی‌کنند. جدول ب-۲ نمادهایی را نشان می‌دهد که مستقل ظاهر می‌شوند و در جاهای مختلف معتبرند.

<span class="caption">جدول ب-۲: نحو مستقل</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`'ident`</bdi> | طول عمر نام‌دار یا برچسب حلقه |
| رقم‌هایی که بی‌فاصله پس از آن‌ها <bdi dir="ltr">`u8`</bdi>، <bdi dir="ltr">`i32`</bdi>، <bdi dir="ltr">`f64`</bdi>، <bdi dir="ltr">`usize`</bdi> یا پسوندی مشابه می‌آید | مقدار لفظی عددی با نوع مشخص |
| <bdi dir="ltr">`"..."`</bdi> | مقدار لفظی رشته |
| <bdi dir="ltr">`r"..."`</bdi>, <bdi dir="ltr">`r#"..."#`</bdi>, <bdi dir="ltr">`r##"..."##`</bdi>, and so on | مقدار لفظی رشتهٔ خام، بدون پردازش نویسه‌های گریز |
| <bdi dir="ltr">`b"..."`</bdi> | مقدار لفظی رشتهٔ بایتی، سازندهٔ آرایه‌ای از بایت‌ها |
| <bdi dir="ltr">`br"..."`</bdi>, <bdi dir="ltr">`br#"..."#`</bdi>, <bdi dir="ltr">`br##"..."##`</bdi>, and so on | مقدار لفظی رشتهٔ بایتی خام، با ترکیب ویژگی‌های رشتهٔ خام و رشتهٔ بایتی |
| <bdi dir="ltr">`'...'`</bdi> | مقدار لفظی نویسه |
| <bdi dir="ltr">`b'...'`</bdi> | مقدار لفظی بایت اسکی |
| <bdi dir="ltr"><code>&vert;...&vert; expr</code></bdi> | بستار |
| <bdi dir="ltr">`!`</bdi> | نوع تهی و بی‌مقدار برای تابع‌هایی که برنمی‌گردند |
| <bdi dir="ltr">`_`</bdi> | الگوی نادیده‌گیری یا جداکنندهٔ رقم‌ها برای خواناتر کردن مقدارهای لفظی صحیح |

جدول ب-۳ نمادهایی را نشان می‌دهد که در مسیر دسترسی به یک آیتم در سلسله‌مراتب ماژول‌ها به کار می‌روند.

<span class="caption">جدول ب-۳: نحو مسیرها</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`ident::ident`</bdi> | مسیر فضای نام |
| <bdi dir="ltr">`::path`</bdi> | مسیر مطلق. از ویرایش ۲۰۱۸، نام نخست باید نام یک کریت بیرونی باشد. در ویرایش ۲۰۱۵، از ریشهٔ کریت جاری آغاز می‌شود. |
| <bdi dir="ltr">`self::path`</bdi> | مسیر صریحاً نسبی به ماژول جاری |
| <bdi dir="ltr">`super::path`</bdi> | مسیر نسبی به ماژول والد |
| <bdi dir="ltr">`type::ident`</bdi>, <bdi dir="ltr">`<type as trait>::ident`</bdi> | ثابت‌ها، توابع و نوع‌های وابسته |
| <bdi dir="ltr">`<type>::...`</bdi> | آیتم وابسته برای نوعی که مستقیماً با یک نام ساده نوشته نمی‌شود، مانند <bdi dir="ltr">`<&T>::...`</bdi> یا <bdi dir="ltr">`<[T]>::...`</bdi> |
| <bdi dir="ltr">`trait::method(...)`</bdi> | رفع ابهام در فراخوانی متد با نام بردن از تریت تعریف‌کنندهٔ آن |
| <bdi dir="ltr">`type::method(...)`</bdi> | رفع ابهام در فراخوانی متد با نام بردن از نوعی که متد برای آن تعریف شده است |
| <bdi dir="ltr">`<type as trait>::method(...)`</bdi> | رفع ابهام در فراخوانی متد با نام بردن از نوع و تریت |

جدول ب-۴ نمادهای مربوط به پارامترهای نوع جنریک را نشان می‌دهد.

<span class="caption">جدول ب-۴: جنریک‌ها</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`path<...>`</bdi> | تعیین آرگومان‌های نوع جنریک در جایگاه نوع، مانند <bdi dir="ltr">`Vec<u8>`</bdi> |
| <bdi dir="ltr">`path::<...>`</bdi>, <bdi dir="ltr">`method::<...>`</bdi> | تعیین آرگومان‌های جنریک نوع، تابع یا متد در یک عبارت. به این نحو اغلب *turbofish* می‌گویند، مانند <bdi dir="ltr">`"42".parse::<i32>()`</bdi>. |
| <bdi dir="ltr">`fn ident<...> ...`</bdi> | تعریف تابع جنریک |
| <bdi dir="ltr">`struct ident<...> ...`</bdi> | تعریف ساختار جنریک |
| <bdi dir="ltr">`enum ident<...> ...`</bdi> | تعریف نوع شمارشی جنریک |
| <bdi dir="ltr">`impl<...> ...`</bdi> | تعریف پیاده‌سازی جنریک |
| <bdi dir="ltr">`for<...> type`</bdi> | قیدهای طول عمر مرتبه‌بالاتر |
| <bdi dir="ltr">`type<ident=type>`</bdi> | نوع جنریکی که برای یک یا چند نوع وابستهٔ آن، نوع مشخصی تعیین شده است، مانند <bdi dir="ltr">`Iterator<Item=T>`</bdi> |

جدول ب-۵ نمادهای تعیین قید تریت برای پارامترهای نوع جنریک را نشان می‌دهد.

<span class="caption">جدول ب-۵: قیدهای تریت</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`T: U`</bdi> | مقید کردن <bdi dir="ltr">`T`</bdi> به نوع‌هایی که تریت <bdi dir="ltr">`U`</bdi> را پیاده می‌کنند |
| <bdi dir="ltr">`T: 'a`</bdi> | نوع جنریک <bdi dir="ltr">`T`</bdi> باید دست‌کم به‌اندازهٔ <bdi dir="ltr">`'a`</bdi> معتبر باشد. یعنی در هیچ لایه‌ای از آن ارجاعی با طول عمر کوتاه‌تر از <bdi dir="ltr">`'a`</bdi> وجود نداشته باشد. |
| <bdi dir="ltr">`T: 'static`</bdi> | نوع جنریک <bdi dir="ltr">`T`</bdi> ارجاع قرضی‌ای با طول عمر کوتاه‌تر از <bdi dir="ltr">`'static`</bdi> ندارد. |
| <bdi dir="ltr">`'b: 'a`</bdi> | طول عمر جنریک <bdi dir="ltr">`'b`</bdi> باید دست‌کم به‌اندازهٔ <bdi dir="ltr">`'a`</bdi> باشد. |
| <bdi dir="ltr">`T: ?Sized`</bdi> | اجازه می‌دهد پارامتر نوع جنریک نوعی با اندازهٔ پویا باشد. |
| <bdi dir="ltr">`'a + trait`</bdi>, <bdi dir="ltr">`trait + trait`</bdi> | قید ترکیبی نوع |

جدول ب-۶ نمادهای تعریف و فراخوانی ماکرو یا افزودن صفت به یک آیتم را نشان می‌دهد.

<span class="caption">جدول ب-۶: ماکروها و صفت‌ها</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`#[meta]`</bdi> | صفت بیرونی |
| <bdi dir="ltr">`#![meta]`</bdi> | صفت درونی |
| <bdi dir="ltr">`$ident`</bdi> | جای‌گذاری در ماکرو |
| <bdi dir="ltr">`$ident:kind`</bdi> | فرامتغیر ماکرو |
| <bdi dir="ltr">`$(...)...`</bdi> | تکرار در ماکرو |
| <bdi dir="ltr">`ident!(...)`</bdi>, <bdi dir="ltr">`ident!{...}`</bdi>, <bdi dir="ltr">`ident![...]`</bdi> | فراخوانی ماکرو |

جدول ب-۷ نشانه‌های نوشتن توضیح در کد را نشان می‌دهد.

<span class="caption">جدول ب-۷: توضیحات کد</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`//`</bdi> | توضیح تک‌خطی |
| <bdi dir="ltr">`//!`</bdi> | توضیح مستندات تک‌خطی درونی |
| <bdi dir="ltr">`///`</bdi> | توضیح مستندات تک‌خطی بیرونی |
| <bdi dir="ltr">`/*...*/`</bdi> | توضیح بلوکی |
| <bdi dir="ltr">`/*!...*/`</bdi> | توضیح مستندات بلوکی درونی |
| <bdi dir="ltr">`/**...*/`</bdi> | توضیح مستندات بلوکی بیرونی |

جدول ب-۸ کاربردهای پرانتز را نشان می‌دهد.

<span class="caption">جدول ب-۸: پرانتزها</span>

| نماد | توضیح |
| --- | --- |
| <bdi dir="ltr">`()`</bdi> | تاپل خالی یا واحد، هم مقدار لفظی و هم نوع |
| <bdi dir="ltr">`(expr)`</bdi> | عبارت داخل پرانتز |
| <bdi dir="ltr">`(expr,)`</bdi> | عبارت تاپل تک‌عضوی |
| <bdi dir="ltr">`(type,)`</bdi> | نوع تاپل تک‌عضوی |
| <bdi dir="ltr">`(expr, ...)`</bdi> | عبارت تاپل |
| <bdi dir="ltr">`(type, ...)`</bdi> | نوع تاپل |
| <bdi dir="ltr">`expr(expr, ...)`</bdi> | عبارت فراخوانی تابع. برای ساخت نمونه‌های ساختار تاپلی و گونه‌های تاپلی نوع شمارشی هم به کار می‌رود. |

جدول ب-۹ کاربردهای آکولاد را نشان می‌دهد.

<span class="caption">جدول ب-۹: آکولادها</span>

| بافت | توضیح |
| --- | --- |
| <bdi dir="ltr">`{...}`</bdi> | عبارت بلوک |
| <bdi dir="ltr">`Type {...}`</bdi> | مقدار لفظی ساختار |

جدول ب-۱۰ کاربردهای براکت را نشان می‌دهد.

<span class="caption">جدول ب-۱۰: براکت‌ها</span>

| بافت | توضیح |
| --- | --- |
| <bdi dir="ltr">`[...]`</bdi> | مقدار لفظی آرایه |
| <bdi dir="ltr">`[expr; len]`</bdi> | مقدار لفظی آرایه با <bdi dir="ltr">`len`</bdi> نسخه از <bdi dir="ltr">`expr`</bdi> |
| <bdi dir="ltr">`[type; len]`</bdi> | نوع آرایه با <bdi dir="ltr">`len`</bdi> عضو از نوع <bdi dir="ltr">`type`</bdi> |
| <bdi dir="ltr">`expr[expr]`</bdi> | اندیس‌گذاری مجموعه، قابل سربارگذاری با <bdi dir="ltr">`Index`</bdi> و <bdi dir="ltr">`IndexMut`</bdi> |
| <bdi dir="ltr">`expr[..]`</bdi>, <bdi dir="ltr">`expr[a..]`</bdi>, <bdi dir="ltr">`expr[..b]`</bdi>, <bdi dir="ltr">`expr[a..b]`</bdi> | برش مجموعه با اندیس‌گذاری و استفاده از <bdi dir="ltr">`Range`</bdi>، <bdi dir="ltr">`RangeFrom`</bdi>، <bdi dir="ltr">`RangeTo`</bdi> یا <bdi dir="ltr">`RangeFull`</bdi> به‌عنوان اندیس |
