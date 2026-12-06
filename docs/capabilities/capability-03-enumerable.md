# 3. Make Enumerable Your Working Vocabulary

[Back to Capability Map](capability-map.html)

**The situation:** Python gave you comprehensions and you are fast with them. Ruby has no comprehension syntax — it has <code>Enumerable</code>, a 50-plus-method mixin that lands on every Array, Hash, Range, and Enumerator in the language. Idiomatic Ruby is mostly method chains over collections. Without <code>map</code>, <code>select</code>, <code>reduce</code>, <code>group_by</code>, <code>tally</code>, and <code>each_with_object</code> at reflex level you will write correct code that reads like translated Python, and you will misread other people's chains.

**Coming from your background:** <strong>Transfers:</strong> almost all of your comprehension intuition — <code>map</code> is a list comprehension's expression, <code>select</code> is its <code>if</code>. <strong>Doesn't transfer:</strong> that a collection method returns a collection. In Ruby <code>each</code> returns the <em>receiver</em>, not the result, which is why <code>.each { }</code> at the end of a chain silently returns what you started with. Also missing from your toolkit: <code>group_by</code>, <code>partition</code>, <code>tally</code>, <code>each_with_object</code>, <code>filter_map</code> — you have been writing loops to do work Ruby considers a method call.

**What changes:** You write chains that read like the domain sentence they implement, and you know which ones return an <code>Enumerator</code> so you can reason about laziness and about <code>.with_index</code> / <code>.each_slice</code>. You know that <code>inject(:+)</code> and <code>reduce</code> are the same method under two names, and that <code>each_with_object</code> is usually the honest tool where you were about to reach for <code>inject</code> with a mutable accumulator. You can translate an arbitrary comprehension on sight, in both directions.

**You're ready when:** Given a nested loop or a comprehension, you produce the idiomatic chain; given a chain from a codebase you have never seen, you can say what it returns line by line and where it materialises an array it did not need to. You know when a plain <code>each</code> is more honest than a clever chain — and you know that <code>filter_map</code> replaces the <code>map { }.compact</code> pattern you would otherwise write for a year.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [module Enumerable](https://docs.ruby-lang.org/en/4.0/Enumerable.html) — Ruby core docs | Article | 60 min | The highest-leverage 60 minutes in this whole course. Read every method signature once, and read <code>each_with_object</code>, <code>group_by</code>, <code>tally</code>, <code>partition</code>, <code>filter_map</code>, and <code>each_slice</code> twice. |
| [class Hash](https://docs.ruby-lang.org/en/4.0/Hash.html) — Ruby core docs | Article | 25 min | Hashes are Enumerable too, and <code>transform_values</code>, <code>transform_keys</code>, <code>fetch</code> with a default block, and <code>dig</code> are where FileMaker's record-shaped data actually lands in Ruby. |
| [Collected Ruby — garden path](https://graceful.dev/courses/collected-ruby/) — Avdi Grimm / Graceful.Dev | Video | ~4 hrs | "Build, retrieve, search, transform, and reduce over collections in fluent, idiomatic Ruby." Explicitly method-by-method, which is exactly the shape of the gap. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [Ruby One-Liners Guide](https://learnbyexample.github.io/learn_ruby_oneliners/) — Sundeep Agarwal | Book | ~5 hrs | Free online. Command-line Ruby for text processing — the best forced practice for <code>map</code>/<code>select</code>/<code>each_with_object</code> fluency, because a one-liner has nowhere to hide a loop. |
| [Understanding Enumerator::Lazy](https://docs.ruby-lang.org/en/4.0/Enumerator/Lazy.html) — Ruby core docs | Article | 20 min | The escape hatch when a chain over a large or infinite collection would materialise arrays. You will not need it often; you will need to recognise it when someone else used it. |
| [Ruby from Other Languages — iteration section](https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/) — ruby-lang.org | Article | 10 min | Two paragraphs that name the exact habit you are breaking: looping over an index or a list instead of sending a message to the collection. |

### Practice This

Take three comprehensions out of your existing Python code and rewrite each as an Enumerable chain. Then reverse it: open a mid-sized Ruby repo, pick a chain with four or more links, and insert a <code>p</code> between every link to watch the value change shape. Finally solve one Exercism exercise twice — once with loops, once with <code>Enumerable</code> — and keep the second.
