# 5. Objects That Earn Their Keep: Value Objects and Nil

[Back to Capability Map](capability-map.html)

**The situation:** FileMaker trained you to think in records and fields — flat, mutable, schema-defined, addressed by a layout. In Ruby the interesting question is never "which table" but "does this concept deserve a name". Meanwhile <code>nil</code> is a real object with real methods, which is elegant and also the reason nil bugs surface in production rather than in a type error. The default failure mode of a Ruby codebase written by someone from a records background is a sprawl of hashes with stringly-typed keys and <code>if x &amp;&amp; x.foo</code> everywhere.

**Coming from your background:** <strong>Transfers:</strong> your data-modelling instinct is a genuine asset — FileMaker forces you to think about relationships and cardinality earlier than most developers do. <strong>Doesn't transfer:</strong> that the schema is where the model lives. In Ruby the model lives in classes you write by hand, and a hash is not a record — it is an unnamed type with no validations and no methods. <code>nil</code> is also different from FileMaker's empty field: it is a singleton object, it responds to <code>to_s</code> and <code>to_a</code>, and it therefore propagates silently where you expected an exception.

**What changes:** You reach for <code>Data.define</code> and <code>Struct</code> where you would previously have passed a hash. You treat nil at boundaries deliberately rather than defensively: absent, intentionally empty, and unknown are three different states and you stop collapsing them into one. You apply Sandi Metz's rules as heuristics that tell you when a class is trying to be two things, not as laws. You know when a hash is genuinely the right answer — and it sometimes is.

**You're ready when:** You can look at a method taking an options hash and say whether it wants a value object, and name the first method that object would have. You can list three distinct ways nil enters a Ruby program and the discipline for each. You can disagree with a design rule you understand instead of following one you do not.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [class Data and class Struct](https://docs.ruby-lang.org/en/4.0/Data.html) — Ruby core docs | Article | 20 min | Read both, and read why <code>Data</code> exists (immutable by default, introduced in Ruby 3.2). For new value objects this is the default choice; <code>Struct</code> remains for the mutable and the legacy. |
| [Practical Object-Oriented Design, 2nd ed (“POODR”)](https://www.poodr.com/) — Sandi Metz | Book | ~10 hrs | Still the best object-design book in any language, and the examples are Ruby. Read chapters 2–4 for single responsibility and dependency direction, then stop and go build something. |
| [class NilClass](https://docs.ruby-lang.org/en/4.0/NilClass.html) — Ruby core docs | Article | 10 min | Eleven methods. Knowing exactly what nil responds to is what lets you predict where it will propagate instead of raising — and where <code>&amp;.</code> will quietly hide a bug. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [99 Bottles of OOP, 2nd ed](https://sandimetz.com/products) — Sandi Metz & Katrina Owen | Book | ~12 hrs | One problem, refactored repeatedly, with the reasoning made explicit. The best available training for the judgement this capability is about — but do it after you have written something you are unhappy with. |
| [Sandi Metz — writing](https://sandimetz.com/blog) — Sandi Metz | Article | varies | Short, high-density posts; the origin of the "rules" people quote at you. Read the source before accepting the summary. She is consistently clearer about when the rules do not apply than the people citing her. |
| [Polished Ruby Programming — value objects and immutability](https://www.amazon.com/Polished-Ruby-Programming-maintainable-high-performance/dp/1801072728) — Jeremy Evans | Book | ~3 hrs (chapters) | Overlaps POODR but from an implementer's angle: frozen strings, <code>#freeze</code>, immutable value semantics, and the performance consequences. Useful because you are also the person who will maintain the thing. |

### Practice This

Find a hash-heavy method in your own code — or a FileMaker script that builds a dict of parameters — and refactor it to a <code>Data.define</code> value object with two or three behavioural methods. Then write the three nil-boundary cases as a table: absent, empty, unknown, and what the caller sees in each. Add a test for each. If the refactor makes the call site longer, say so and revert it — that is a real finding.
