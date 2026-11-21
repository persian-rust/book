<a id="کامنتها"></a>

## توضیح‌های کد

همهٔ برنامه‌نویسان می‌کوشند کد خوانا بنویسند، اما گاهی توضیح
بیشتری لازم است. در این موارد در کد منبع *توضیح* (comment)
می‌نویسیم. کامپایلر توضیح‌ها را نادیده می‌گیرد، اما برای
خوانندگان کد سودمندند.

این یک توضیح ساده است.

```rust
// hello, world
```

شیوهٔ رایج در Rust این است که توضیح را با دو خط مورب
شروع کنیم. توضیح تا پایان همان خط ادامه دارد. برای توضیح
چندخطی، در آغاز هر خط `//` می‌گذاریم.

```rust
// اینجا کار پیچیده‌ای انجام می‌دهیم و توضیحش چند خط طول می‌کشد.
// امیدواریم این توضیح روشن کند که کد چه کاری انجام می‌دهد.
```

توضیح می‌تواند در انتهای خطی بیاید که کد هم دارد.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-24-comments-end-of-line/src/main.rs}}
```

اما بیشتر اوقات توضیح را در خطی جداگانه، بالای کدی که
توصیف می‌کند، می‌نویسیم.

<span class="filename">نام فایل: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-25-comments-above-line/src/main.rs}}
```

Rust نوع دیگری از توضیح به نام *توضیح مستندات* (documentation
comment) هم دارد. در بخش
[«انتشار crate در Crates.io»][publishing]<!-- ignore -->
از فصل ۱۴ به آن می‌پردازیم.

[publishing]: ch14-02-publishing-to-crates-io.html
