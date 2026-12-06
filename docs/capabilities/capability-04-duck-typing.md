# 4. Duck Typing, Contracts, and Failing Loudly

[Back to Capability Map](capability-map.html)

**The situation:** C# gave you <code>interface</code> and a compiler that enforces it. TypeScript gave you structural types checked at build time. Python gave you duck typing with a strong cultural norm of type hints and a mature checker. Ruby gives you duck typing with none of that by default: no compiler, no interface keyword, and a contract that exists only in the caller's head. Meanwhile FileMaker taught you that "type" means field type — text, number, date — which is a container type, not a behavioural one.

**Coming from your background:** <strong>Transfers:</strong> your C# instinct that a boundary should be explicit and that a collaborator should be substitutable. That instinct is correct and Ruby rewards it — it just does not enforce it for you. <strong>Doesn't transfer:</strong> that declaring a type is how you make a contract real. In Ruby the contract is the set of messages the caller sends. <code>respond_to?</code> is the runtime check, implicit protocols (<code>to_s</code>, <code>to_str</code>, <code>to_ary</code>, <code>to_proc</code>, <code>call</code>, <code>each</code>, <code>&lt;=&gt;</code>) are the real interface system, and <code>is_a?</code> is usually the wrong question to ask.

**What changes:** You can name the implicit protocol behind a piece of code and know why some are <em>conversion</em> protocols that fail loudly (<code>to_str</code>) and some are <em>representation</em> protocols that never do (<code>to_s</code>). You design collaborators so misuse raises early instead of returning nil three layers down. And you have an informed position on RBS versus Sorbet versus runtime assertions — including when adding a type checker to a small codebase is a net loss.

**You're ready when:** You can explain why <code>Array#flatten</code> calls <code>to_ary</code> rather than <code>to_a</code>, and what bug that prevents. You can design a two-method collaborator boundary with a comment-level protocol that a new teammate could satisfy without asking you. You can add RBS signatures to one class in a real project and articulate what the checker caught and what it cost.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [Object#respond_to? and the conversion protocols](https://docs.ruby-lang.org/en/4.0/Object.html) — Ruby core docs | Article | 30 min | Search this page for every method ending in <code>_str</code> and <code>_ary</code>. The distinction between conversion protocols (which must raise if they cannot convert) and representation protocols (which never raise) is the heart of Ruby's accidental interface system. |
| [RBS — type signatures for Ruby](https://github.com/ruby/rbs) — Ruby core team | Guide | ~3 hrs | The standard-library-adjacent answer: gradual, optional, no runtime cost. Start with the README and the <code>rbs validate</code> workflow rather than the full spec. |
| [Sorbet](https://sorbet.org/) — Stripe | Guide | ~4 hrs | The heavier, faster, more opinionated answer. Worth knowing because you will meet it in larger codebases, and because comparing it to RBS clarifies what each is actually buying. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [Polished Ruby Programming, 2nd edition](https://www.amazon.com/Polished-Ruby-Programming-maintainable-high-performance/dp/1801072728) — Jeremy Evans | Book | ~14 hrs | Written for people who already program and want the Ruby-specific judgement. Chapter on API design and the one on duck typing are the ones that pay for this capability; the second edition is the current one. |
| [TypeProf — type inference from running code](https://github.com/ruby/typeprof) — Ruby core team | Guide | 1 hr | Bundled with Ruby. Generates a first-draft RBS from existing code — the cheapest way to see what your implicit contracts actually are, which is often worse than you assumed. |
| [Steep — the type checker you will run in Practice This](https://github.com/soutaro/steep) — Soutaro Matsumoto | Guide | 2 hrs | RBS signatures are inert without a checker. Steep is the reference implementation of the gradual-typing pipeline: it consumes the same <code>.rbs</code> files RBS generates and reports violations. Read the why and a short tutorial before you try it on real code. |

### Practice This

Write two unrelated classes — say <code>Invoice</code> and <code>Shipment</code> — that both satisfy a protocol you write down in a comment (<code>#total_cents</code>, <code>#line_items</code>). Then write a third class that delegates to either via <code>SimpleDelegator</code>. Add RBS signatures and run <code>rbs validate</code>, then <code>steep check</code>. Write one paragraph on whether the checker earned its keep for a codebase that size — that paragraph is the actual deliverable.
