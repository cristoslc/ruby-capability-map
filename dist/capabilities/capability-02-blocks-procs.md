# 2. Blocks, Procs, and the Implicit Protocol

[Back to Capability Map](capability-map.html)

**The situation:** JavaScript passes callbacks. Python passes functions and decorators. Ruby passes a <em>block</em>: an implicit, unnamed, optional argument with its own syntax, which may only be one per method call. Alongside it sit three real callable object types — <code>Proc</code>, <code>lambda</code>, and <code>Method</code> — that differ in arity checking and in what <code>return</code> does. FileMaker has no analogue at all; <em>Perform Script</em> is a jump, not a value. This is the concept that most separates Ruby code from code that merely runs in Ruby.

**Coming from your background:** <strong>Transfers:</strong> closures as a concept — you already know a JS arrow function captures its surrounding scope, and that intuition is correct here. <strong>Doesn't transfer:</strong> everything about how they are <em>passed</em>. There is no positional callback argument. A block is not an argument you name; it is a second channel. And <code>return</code> inside a non-lambda <code>Proc</code> returns from the method that <em>defined</em> it, which has no Python or JS equivalent and will produce bugs that look like control-flow gremlins.

**What changes:** You use <code>yield</code> when the block is the point of the method and <code>&block</code> only when you need the block as an object. You know why <code>&:name</code> works and what it expands to. You can say precisely when a lambda's arity check will save you and when it will annoy you. Most importantly you can read a block-based API — every gem's configuration DSL, every iterator, every RSpec example — and see the structure rather than the punctuation.

**You're ready when:** You can write one method three ways (implicit <code>yield</code>, explicit <code>&block</code>, and taking a <code>lambda</code> argument) and explain the arity and <code>return</code> differences between <code>Proc.new</code>, <code>lambda</code>, and <code>method(:x)</code>. Given a JS callback chain you can produce the idiomatic Ruby version with fewer intermediate variables.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [class Proc / Kernel#lambda / Kernel#proc](https://docs.ruby-lang.org/en/4.0/Proc.html) — Ruby core docs | Article | 30 min | Read <code>Proc#arity</code>, <code>Proc#lambda?</code>, <code>Proc#curry</code>, and the notes on <code>return</code>. The whole proc/lambda distinction is about fifteen minutes of reading and about a year of remembering. |
| [Blocks and iterators — the official comparison](https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/) — ruby-lang.org | Article | 15 min | The blocks-and-iterators section of the same translation doc, read now with the object model in hand. Short, and it names the C/Python/Java contrast directly. |
| [Exercism — Ruby track](https://exercism.org/tracks/ruby) — Exercism | Exercise | ~20 hrs | 121 exercises with mentor review, free. This is where fluency actually forms — do the concept exercises on blocks and enumeration rather than grinding easy ones. The value is the review, not the passing test. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [Crystaline Ruby — garden path](https://graceful.dev/courses/crystaline-ruby/) — Avdi Grimm / Graceful.Dev | Video | ~3 hrs | Rated mature, i.e. finished. "Enrich your vocabulary and speak Ruby as a native" is the actual goal of this capability. The five-minute-episode format suits a working engineer who cannot block out three hours. |
| [Collected Ruby — garden path](https://graceful.dev/courses/collected-ruby/) — Avdi Grimm / Graceful.Dev | Video | ~4 hrs | The Enumerable companion to this capability and the next one. Method-oriented episodes, each one idea. |
| [The Magic Tricks of Testing](https://www.youtube.com/watch?v=URSWYvyc42M) — Sandi Metz (RailsConf 2013) | Video | 40 min | Filed here on purpose: her message-vs-query distinction is really a statement about blocks and protocols. Still the clearest 40 minutes on what a unit test is for. |

### Practice This

Build a 30-line assertion library with a block-based DSL — <code>test "name" do ... end</code> with <code>assert_equal</code>, no gems, no Rails. Then break it deliberately: capture the block with <code>&b</code> and call it in another method, and watch <code>return</code> behave differently from a lambda. Finally explain to a rubber duck why <code>&:upcase</code> works, using the words <em>Symbol</em>, <em>to_proc</em>, and <em>implicit block conversion</em>.
