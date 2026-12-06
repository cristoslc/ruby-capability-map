# 1. Build the Object Model Mental Model

[Back to Capability Map](capability-map.html)

**The situation:** In FileMaker an "object" is a record, a field, or a layout element — things that live in a schema someone else defined. In Python and C# a class is a template and method resolution is a single line of inheritance plus interfaces. Ruby is neither. Every value is an instance of a class, classes are open at runtime, and the method lookup chain runs through anonymous singleton classes and mixed-in modules before it reaches anything you wrote. Until this chain is a thing you can picture, every Ruby file you read is partly guesswork — and the first time someone reopens a core class you will assume it's a bug.

**Coming from your background:** <strong>Transfers:</strong> your instinct that data has a shape and that shape belongs in one place. Python's MRO as a starting image for what an ancestor chain is. <strong>Doesn't transfer:</strong> the idea that a class definition is where methods live. In Ruby a method can be defined in the class, in a module the class includes, in a module it prepends, or on one single object. <code>obj.class</code> will not tell you where a method came from; <code>obj.method(:name).owner</code> will.

**What changes:** You can predict method resolution instead of testing it. You know what <code>include</code>, <code>extend</code>, and <code>prepend</code> each do to the ancestor chain, and why their differences are about <code>self</code> rather than about the method itself. You understand that <code>attr_accessor</code> is a method call that defines methods, not a declaration — which is the single idea that makes the rest of Ruby legible. <code>self</code> becomes a stack you can trace rather than a keyword you hope about.

**You're ready when:** Given a snippet where the same method name is defined in a class, a module included in it, a prepended module, and on a single object, you can name which definition wins for a given receiver and say why without running it. You can explain the difference between <code>obj.class</code> and <code>obj.singleton_class</code>, and why <code>Object.instance_methods</code> returns so much.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [Ruby from Other Languages](https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/) — ruby-lang.org | Article | 30 min | The official translation document — written explicitly for people arriving from Python, Java, C++, Perl, and PHP. Covers symbols, everything-is-an-object, open classes, method_missing, and the access-modifier rules that surprise everyone. Read this before any book. |
| [class Object / class Module / class BasicObject](https://docs.ruby-lang.org/en/4.0/Object.html) — Ruby core docs | Article | 40 min | The actual method tables. Skim <code>Object</code> for the protocol methods you will implement by accident, then read <code>BasicObject</code> to see what the root of the chain really is (it is almost nothing — which is the point). |
| [The Well-Grounded Rubyist, 4th edition](https://www.manning.com/books/the-well-grounded-rubyist-fourth-edition) — David A. Black & Joseph Leo III | Book | ~12 hrs | The canonical "think like a Rubyist" book, and the 4th edition (July 2026) is current. Not a reference — it teaches the object model, blocks, and modules as one connected idea. If you read one Ruby book, this is it. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [Deep Ruby — garden path](https://graceful.dev/courses/deep-ruby/) — Avdi Grimm / Graceful.Dev | Video | ~4 hrs | Internals and language extension. The object model episodes are the ones that convert "I memorised the ancestor chain" into "I can reason about a new case". Subscription; the free courses cover enough to judge it. |
| [Ruby Under a Microscope](https://patshaughnessy.net/ruby-under-a-microscope) — Pat Shaughnessy | Book | ~10 hrs | How the VM actually implements objects, method lookup, and constants. Optional for daily work, clarifying the first time you hit a performance question or a truly surprising bug. |
| [class Module — the methods that define methods](https://docs.ruby-lang.org/en/4.0/Module.html) — Ruby core docs | Article | 30 min | Read <code>attr_accessor</code>, <code>define_method</code>, <code>included</code>, <code>prepended</code>, <code>module_function</code>. This is the page that turns "declarations" into ordinary code. |

### Practice This

Define one method four ways on the same object: in the class body, by reopening the class, in a module you <code>include</code>, and as a singleton method on one instance. After each step print <code>obj.method(:foo).owner</code> and <code>obj.singleton_class.ancestors</code> and predict the answer before you press enter. Then do the same with <code>prepend</code> and note what changes. Write the winning order on paper first — the point is to be wrong on paper, not in production.
