#!/usr/bin/env python3
"""Generate dist/*.html, capability markdown sources, and the graph from a single
source of truth (this file).

Same pipeline as tl-learning-plan / rails-capability-map: patch a vendored copy of
the capability-map.html shell, swap in the Ruby DATA array, mermaid graph,
header/legend/books, and add one new per-card section ("Coming from your
background") that the upstream shell does not have.

Run:  python3 scripts/gen.py
"""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SHELL = ROOT / "shell" / "capability-map.html"
DIST = ROOT / "dist"
# GitHub Pages on a user site only serves from `/` or `/docs`, and the repo root is
# already busy, so `docs/` is the published copy. gen.py writes both so the two can
# never drift: always run the generator, never hand-copy.
DOCS = ROOT / "docs"
OUT_DIRS = (DIST, DOCS)

REPO = "https://github.com/cristoslc/ruby-capability-map"
D = "https://docs.ruby-lang.org/en/4.0"


def R(title, author, url, fmt, time, desc):
    return {"title": title, "author": author, "url": url, "format": fmt,
            "time": time, "desc": desc}


CAPS = [
    # ------------------------------------------------------------------ 1
    dict(
        id=1, cls="c1", title="Build the Object Model Mental Model",
        situation=(
            "In FileMaker an \"object\" is a record, a field, or a layout element — things that live in a "
            "schema someone else defined. In Python and C# a class is a template and method resolution is a "
            "single line of inheritance plus interfaces. Ruby is neither. Every value is an instance of a "
            "class, classes are open at runtime, and the method lookup chain runs through anonymous "
            "singleton classes and mixed-in modules before it reaches anything you wrote. Until this chain is "
            "a thing you can picture, every Ruby file you read is partly guesswork — and the first time "
            "someone reopens a core class you will assume it's a bug."
        ),
        bridge=(
            "<strong>Transfers:</strong> your instinct that data has a shape and that shape belongs in one "
            "place. Python's MRO as a starting image for what an ancestor chain is. "
            "<strong>Doesn't transfer:</strong> the idea that a class definition is where methods live. In "
            "Ruby a method can be defined in the class, in a module the class includes, in a module it "
            "prepends, or on one single object. <code>obj.class</code> will not tell you where a method came "
            "from; <code>obj.method(:name).owner</code> will."
        ),
        changes=(
            "You can predict method resolution instead of testing it. You know what <code>include</code>, "
            "<code>extend</code>, and <code>prepend</code> each do to the ancestor chain, and why their "
            "differences are about <code>self</code> rather than about the method itself. You understand that "
            "<code>attr_accessor</code> is a method call that defines methods, not a declaration — which is "
            "the single idea that makes the rest of Ruby legible. <code>self</code> becomes a stack you can "
            "trace rather than a keyword you hope about."
        ),
        ready=(
            "Given a snippet where the same method name is defined in a class, a module included in it, a "
            "prepended module, and on a single object, you can name which definition wins for a given receiver "
            "and say why without running it. You can explain the difference between "
            "<code>obj.class</code> and <code>obj.singleton_class</code>, and why "
            "<code>Object.instance_methods</code> returns so much."
        ),
        practice=(
            "Define one method four ways on the same object: in the class body, by reopening the class, in a "
            "module you <code>include</code>, and as a singleton method on one instance. After each step print "
            "<code>obj.method(:foo).owner</code> and <code>obj.singleton_class.ancestors</code> and predict "
            "the answer before you press enter. Then do the same with <code>prepend</code> and note what "
            "changes. Write the winning order on paper first — the point is to be wrong on paper, not in "
            "production."
        ),
        start=[
            R("Ruby from Other Languages", "ruby-lang.org",
              "https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/", "article", "30 min",
              "The official translation document — written explicitly for people arriving from Python, Java, "
              "C++, Perl, and PHP. Covers symbols, everything-is-an-object, open classes, method_missing, and "
              "the access-modifier rules that surprise everyone. Read this before any book."),
            R("class Object / class Module / class BasicObject", "Ruby core docs",
              f"{D}/Object.html", "article", "40 min",
              "The actual method tables. Skim <code>Object</code> for the protocol methods you will "
              "implement by accident, then read <code>BasicObject</code> to see what the root of the chain "
              "really is (it is almost nothing — which is the point)."),
            R("The Well-Grounded Rubyist, 4th edition", "David A. Black & Joseph Leo III",
              "https://www.manning.com/books/the-well-grounded-rubyist-fourth-edition", "book", "~12 hrs",
              "The canonical \"think like a Rubyist\" book, and the 4th edition (July 2026) is current. Not a "
              "reference — it teaches the object model, blocks, and modules as one connected idea. If you read "
              "one Ruby book, this is it."),
        ],
        deeper=[
            R("Deep Ruby — garden path", "Avdi Grimm / Graceful.Dev",
              "https://graceful.dev/courses/deep-ruby/", "video", "~4 hrs",
              "Internals and language extension. The object model episodes are the ones that convert "
              "\"I memorised the ancestor chain\" into \"I can reason about a new case\". Subscription; the "
              "free courses cover enough to judge it."),
            R("Ruby Under a Microscope", "Pat Shaughnessy",
              "https://patshaughnessy.net/ruby-under-a-microscope", "book", "~10 hrs",
              "How the VM actually implements objects, method lookup, and constants. Optional for daily work, "
              "clarifying the first time you hit a performance question or a truly surprising bug."),
            R("class Module — the methods that define methods", "Ruby core docs",
              f"{D}/Module.html", "article", "30 min",
              "Read <code>attr_accessor</code>, <code>define_method</code>, <code>included</code>, "
              "<code>prepended</code>, <code>module_function</code>. This is the page that turns "
              "\"declarations\" into ordinary code."),
        ]),

    # ------------------------------------------------------------------ 2
    dict(
        id=2, cls="c2", title="Blocks, Procs, and the Implicit Protocol",
        situation=(
            "JavaScript passes callbacks. Python passes functions and decorators. Ruby passes a "
            "<em>block</em>: an implicit, unnamed, optional argument with its own syntax, which may only be "
            "one per method call. Alongside it sit three real callable object types — <code>Proc</code>, "
            "<code>lambda</code>, and <code>Method</code> — that differ in arity checking and in what "
            "<code>return</code> does. FileMaker has no analogue at all; <em>Perform Script</em> is a jump, "
            "not a value. This is the concept that most separates Ruby code from code that merely runs in Ruby."
        ),
        bridge=(
            "<strong>Transfers:</strong> closures as a concept — you already know a JS arrow function "
            "captures its surrounding scope, and that intuition is correct here. "
            "<strong>Doesn't transfer:</strong> everything about how they are <em>passed</em>. There is no "
            "positional callback argument. A block is not an argument you name; it is a second channel. And "
            "<code>return</code> inside a non-lambda <code>Proc</code> returns from the method that "
            "<em>defined</em> it, which has no Python or JS equivalent and will produce bugs that look like "
            "control-flow gremlins."
        ),
        changes=(
            "You use <code>yield</code> when the block is the point of the method and <code>&block</code> "
            "only when you need the block as an object. You know why <code>&:name</code> works and what it "
            "expands to. You can say precisely when a lambda's arity check will save you and when it will "
            "annoy you. Most importantly you can read a block-based API — every gem's configuration DSL, "
            "every iterator, every RSpec example — and see the structure rather than the punctuation."
        ),
        ready=(
            "You can write one method three ways (implicit <code>yield</code>, explicit "
            "<code>&block</code>, and taking a <code>lambda</code> argument) and explain the arity and "
            "<code>return</code> differences between <code>Proc.new</code>, <code>lambda</code>, and "
              "<code>method(:x)</code>. Given a JS callback chain you can produce the idiomatic Ruby version "
            "with fewer intermediate variables."
        ),
        practice=(
            "Build a 30-line assertion library with a block-based DSL — <code>test \"name\" do ... end</code> "
            "with <code>assert_equal</code>, no gems, no Rails. Then break it deliberately: capture the block "
            "with <code>&b</code> and call it in another method, and watch <code>return</code> behave "
            "differently from a lambda. Finally explain to a rubber duck why <code>&:upcase</code> works, "
            "using the words <em>Symbol</em>, <em>to_proc</em>, and <em>implicit block conversion</em>."
        ),
        start=[
            R("class Proc / Kernel#lambda / Kernel#proc", "Ruby core docs",
              f"{D}/Proc.html", "article", "30 min",
              "Read <code>Proc#arity</code>, <code>Proc#lambda?</code>, <code>Proc#curry</code>, and the "
              "notes on <code>return</code>. The whole proc/lambda distinction is about fifteen minutes of "
              "reading and about a year of remembering."),
            R("Blocks and iterators — the official comparison", "ruby-lang.org",
              "https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/", "article", "15 min",
              "The blocks-and-iterators section of the same translation doc, read now with the object model "
              "in hand. Short, and it names the C/Python/Java contrast directly."),
            R("Exercism — Ruby track", "Exercism",
              "https://exercism.org/tracks/ruby", "exercise", "~20 hrs",
              "121 exercises with mentor review, free. This is where fluency actually forms — do the "
              "concept exercises on blocks and enumeration rather than grinding easy ones. The value is the "
              "review, not the passing test."),
        ],
        deeper=[
            R("Crystaline Ruby — garden path", "Avdi Grimm / Graceful.Dev",
              "https://graceful.dev/courses/crystaline-ruby/", "video", "~3 hrs",
              "Rated mature, i.e. finished. \"Enrich your vocabulary and speak Ruby as a native\" is the "
              "actual goal of this capability. The five-minute-episode format suits a working engineer who "
              "cannot block out three hours."),
            R("Collected Ruby — garden path", "Avdi Grimm / Graceful.Dev",
              "https://graceful.dev/courses/collected-ruby/", "video", "~4 hrs",
              "The Enumerable companion to this capability and the next one. Method-oriented episodes, each "
              "one idea."),
            R("The Magic Tricks of Testing", "Sandi Metz (RailsConf 2013)",
              "https://www.youtube.com/watch?v=URSWYvyc42M", "video", "40 min",
              "Filed here on purpose: her message-vs-query distinction is really a statement about blocks "
              "and protocols. Still the clearest 40 minutes on what a unit test is for."),
        ]),

    # ------------------------------------------------------------------ 3
    dict(
        id=3, cls="c3", title="Make Enumerable Your Working Vocabulary",
        situation=(
            "Python gave you comprehensions and you are fast with them. Ruby has no comprehension syntax — "
            "it has <code>Enumerable</code>, a 50-plus-method mixin that lands on every Array, Hash, Range, "
            "and Enumerator in the language. Idiomatic Ruby is mostly method chains over collections. Without "
            "<code>map</code>, <code>select</code>, <code>reduce</code>, <code>group_by</code>, "
            "<code>tally</code>, and <code>each_with_object</code> at reflex level you will write correct "
            "code that reads like translated Python, and you will misread other people's chains."
        ),
        bridge=(
            "<strong>Transfers:</strong> almost all of your comprehension intuition — <code>map</code> is a "
            "list comprehension's expression, <code>select</code> is its <code>if</code>. "
            "<strong>Doesn't transfer:</strong> that a collection method returns a collection. In Ruby "
            "<code>each</code> returns the <em>receiver</em>, not the result, which is why "
            "<code>.each { }</code> at the end of a chain silently returns what you started with. Also "
            "missing from your toolkit: <code>group_by</code>, <code>partition</code>, <code>tally</code>, "
            "<code>each_with_object</code>, <code>filter_map</code> — you have been writing loops to do work "
            "Ruby considers a method call."
        ),
        changes=(
            "You write chains that read like the domain sentence they implement, and you know which ones "
            "return an <code>Enumerator</code> so you can reason about laziness and about "
            "<code>.with_index</code> / <code>.each_slice</code>. You know that <code>inject(:+)</code> and "
            "<code>reduce</code> are the same method under two names, and that "
            "<code>each_with_object</code> is usually the honest tool where you were about to reach for "
            "<code>inject</code> with a mutable accumulator. You can translate an arbitrary comprehension on "
            "sight, in both directions."
        ),
        ready=(
            "Given a nested loop or a comprehension, you produce the idiomatic chain; given a chain from a "
            "codebase you have never seen, you can say what it returns line by line and where it materialises "
            "an array it did not need to. You know when a plain <code>each</code> is more honest than a "
            "clever chain — and you know that <code>filter_map</code> replaces the "
            "<code>map { }.compact</code> pattern you would otherwise write for a year."
        ),
        practice=(
            "Take three comprehensions out of your existing Python code and rewrite each as an Enumerable "
            "chain. Then reverse it: open a mid-sized Ruby repo, pick a chain with four or more links, and "
            "insert a <code>p</code> between every link to watch the value change shape. Finally solve one "
            "Exercism exercise twice — once with loops, once with <code>Enumerable</code> — and keep the "
            "second."
        ),
        start=[
            R("module Enumerable", "Ruby core docs",
              f"{D}/Enumerable.html", "article", "60 min",
              "The highest-leverage 60 minutes in this whole course. Read every method signature once, and "
              "read <code>each_with_object</code>, <code>group_by</code>, <code>tally</code>, "
              "<code>partition</code>, <code>filter_map</code>, and <code>each_slice</code> twice."),
            R("class Hash", "Ruby core docs",
              f"{D}/Hash.html", "article", "25 min",
              "Hashes are Enumerable too, and <code>transform_values</code>, <code>transform_keys</code>, "
              "<code>fetch</code> with a default block, and <code>dig</code> are where FileMaker's "
              "record-shaped data actually lands in Ruby."),
            R("Collected Ruby — garden path", "Avdi Grimm / Graceful.Dev",
              "https://graceful.dev/courses/collected-ruby/", "video", "~4 hrs",
              "\"Build, retrieve, search, transform, and reduce over collections in fluent, idiomatic "
              "Ruby.\" Explicitly method-by-method, which is exactly the shape of the gap."),
        ],
        deeper=[
            R("Ruby One-Liners Guide", "Sundeep Agarwal",
              "https://learnbyexample.github.io/learn_ruby_oneliners/", "book", "~5 hrs",
              "Free online. Command-line Ruby for text processing — the best forced practice for "
              "<code>map</code>/<code>select</code>/<code>each_with_object</code> fluency, because a one-liner "
              "has nowhere to hide a loop."),
            R("Understanding Enumerator::Lazy", "Ruby core docs",
              f"{D}/Enumerator/Lazy.html", "article", "20 min",
              "The escape hatch when a chain over a large or infinite collection would materialise arrays. "
              "You will not need it often; you will need to recognise it when someone else used it."),
            R("Ruby from Other Languages — iteration section", "ruby-lang.org",
              "https://www.ruby-lang.org/en/documentation/ruby-from-other-languages/", "article", "10 min",
              "Two paragraphs that name the exact habit you are breaking: looping over an index or a list "
              "instead of sending a message to the collection."),
        ]),

    # ------------------------------------------------------------------ 4
    dict(
        id=4, cls="c4", title="Duck Typing, Contracts, and Failing Loudly",
        situation=(
            "C# gave you <code>interface</code> and a compiler that enforces it. TypeScript gave you "
            "structural types checked at build time. Python gave you duck typing with a strong cultural "
            "norm of type hints and a mature checker. Ruby gives you duck typing with none of that by "
            "default: no compiler, no interface keyword, and a contract that exists only in the caller's "
            "head. Meanwhile FileMaker taught you that \"type\" means field type — text, number, date — which "
            "is a container type, not a behavioural one."
        ),
        bridge=(
            "<strong>Transfers:</strong> your C# instinct that a boundary should be explicit and that a "
            "collaborator should be substitutable. That instinct is correct and Ruby rewards it — it just "
            "does not enforce it for you. "
            "<strong>Doesn't transfer:</strong> that declaring a type is how you make a contract real. In "
            "Ruby the contract is the set of messages the caller sends. <code>respond_to?</code> is the "
            "runtime check, implicit protocols (<code>to_s</code>, <code>to_str</code>, <code>to_ary</code>, "
            "<code>to_proc</code>, <code>call</code>, <code>each</code>, <code>&lt;=&gt;</code>) are the "
            "real interface system, and <code>is_a?</code> is usually the wrong question to ask."
        ),
        changes=(
            "You can name the implicit protocol behind a piece of code and know why some are "
            "<em>conversion</em> protocols that fail loudly (<code>to_str</code>) and some are "
            "<em>representation</em> protocols that never do (<code>to_s</code>). You design collaborators "
            "so misuse raises early instead of returning nil three layers down. And you have an informed "
            "position on RBS versus Sorbet versus runtime assertions — including when adding a type checker "
            "to a small codebase is a net loss."
        ),
        ready=(
            "You can explain why <code>Array#flatten</code> calls <code>to_ary</code> rather than "
            "<code>to_a</code>, and what bug that prevents. You can design a two-method collaborator "
            "boundary with a comment-level protocol that a new teammate could satisfy without asking you. "
            "You can add RBS signatures to one class in a real project and articulate what the checker caught "
            "and what it cost."
        ),
        practice=(
            "Write two unrelated classes — say <code>Invoice</code> and <code>Shipment</code> — that both "
            "satisfy a protocol you write down in a comment (<code>#total_cents</code>, "
            "<code>#line_items</code>). Then write a third class that delegates to either via "
            "<code>SimpleDelegator</code>. Add RBS signatures and run <code>rbs validate</code>, then "
            "<code>steep check</code>. Write one paragraph on whether the checker earned its keep for a "
            "codebase that size — that paragraph is the actual deliverable."
        ),
        start=[
            R("Object#respond_to? and the conversion protocols", "Ruby core docs",
              f"{D}/Object.html", "article", "30 min",
              "Search this page for every method ending in <code>_str</code> and <code>_ary</code>. The "
              "distinction between conversion protocols (which must raise if they cannot convert) and "
              "representation protocols (which never raise) is the heart of Ruby's accidental interface "
              "system."),
            R("RBS — type signatures for Ruby", "Ruby core team",
              "https://github.com/ruby/rbs", "guide", "~3 hrs",
              "The standard-library-adjacent answer: gradual, optional, no runtime cost. Start with the "
              "README and the <code>rbs validate</code> workflow rather than the full spec."),
            R("Sorbet", "Stripe",
              "https://sorbet.org/", "guide", "~4 hrs",
              "The heavier, faster, more opinionated answer. Worth knowing because you will meet it in "
              "larger codebases, and because comparing it to RBS clarifies what each is actually buying."),
        ],
        deeper=[
            R("Polished Ruby Programming, 2nd edition", "Jeremy Evans",
              "https://www.amazon.com/Polished-Ruby-Programming-maintainable-high-performance/dp/1801072728",
              "book", "~14 hrs",
              "Written for people who already program and want the Ruby-specific judgement. Chapter on "
              "API design and the one on duck typing are the ones that pay for this capability; the "
              "second edition is the current one."),
            R("TypeProf — type inference from running code", "Ruby core team",
              "https://github.com/ruby/typeprof", "guide", "1 hr",
              "Bundled with Ruby. Generates a first-draft RBS from existing code — the cheapest way to see "
              "what your implicit contracts actually are, which is often worse than you assumed."),
            R("Steep — the type checker you will run in Practice This", "Soutaro Matsumoto",
              "https://github.com/soutaro/steep", "guide", "2 hrs",
              "RBS signatures are inert without a checker. Steep is the reference implementation of the "
              "gradual-typing pipeline: it consumes the same <code>.rbs</code> files RBS generates and "
              "reports violations. Read the why and a short tutorial before you try it on real code."),
        ]),

    # ------------------------------------------------------------------ 5
    dict(
        id=5, cls="c5", title="Objects That Earn Their Keep: Value Objects and Nil",
        situation=(
            "FileMaker trained you to think in records and fields — flat, mutable, schema-defined, addressed "
            "by a layout. In Ruby the interesting question is never \"which table\" but \"does this concept "
            "deserve a name\". Meanwhile <code>nil</code> is a real object with real methods, which is "
            "elegant and also the reason nil bugs surface in production rather than in a type error. The "
            "default failure mode of a Ruby codebase written by someone from a records background is a "
            "sprawl of hashes with stringly-typed keys and <code>if x &amp;&amp; x.foo</code> everywhere."
        ),
        bridge=(
            "<strong>Transfers:</strong> your data-modelling instinct is a genuine asset — FileMaker forces "
            "you to think about relationships and cardinality earlier than most developers do. "
            "<strong>Doesn't transfer:</strong> that the schema is where the model lives. In Ruby the model "
            "lives in classes you write by hand, and a hash is not a record — it is an unnamed type with no "
            "validations and no methods. <code>nil</code> is also different from FileMaker's empty field: it "
            "is a singleton object, it responds to <code>to_s</code> and <code>to_a</code>, and it therefore "
            "propagates silently where you expected an exception."
        ),
        changes=(
            "You reach for <code>Data.define</code> and <code>Struct</code> where you would previously have "
            "passed a hash. You treat nil at boundaries deliberately rather than defensively: absent, "
            "intentionally empty, and unknown are three different states and you stop collapsing them into "
            "one. You apply Sandi Metz's rules as heuristics that tell you when a class is trying to be two "
            "things, not as laws. You know when a hash is genuinely the right answer — and it sometimes is."
        ),
        ready=(
            "You can look at a method taking an options hash and say whether it wants a value object, and "
            "name the first method that object would have. You can list three distinct ways nil enters a "
            "Ruby program and the discipline for each. You can disagree with a design rule you understand "
            "instead of following one you do not."
        ),
        practice=(
            "Find a hash-heavy method in your own code — or a FileMaker script that builds a dict of "
            "parameters — and refactor it to a <code>Data.define</code> value object with two or three "
            "behavioural methods. Then write the three nil-boundary cases as a table: absent, empty, "
            "unknown, and what the caller sees in each. Add a test for each. If the refactor makes the call "
            "site longer, say so and revert it — that is a real finding."
        ),
        start=[
            R("class Data and class Struct", "Ruby core docs",
              f"{D}/Data.html", "article", "20 min",
              "Read both, and read why <code>Data</code> exists (immutable by default, introduced in Ruby "
              "3.2). For new value objects this is the default choice; <code>Struct</code> remains for the "
              "mutable and the legacy."),
            R("Practical Object-Oriented Design, 2nd ed (\u201cPOODR\u201d)", "Sandi Metz",
              "https://www.poodr.com/", "book", "~10 hrs",
              "Still the best object-design book in any language, and the examples are Ruby. Read chapters "
              "2\u20134 for single responsibility and dependency direction, then stop and go build something."),
            R("class NilClass", "Ruby core docs",
              f"{D}/NilClass.html", "article", "10 min",
              "Eleven methods. Knowing exactly what nil responds to is what lets you predict where it will "
              "propagate instead of raising — and where <code>&amp;.</code> will quietly hide a bug."),
        ],
        deeper=[
            R("99 Bottles of OOP, 2nd ed", "Sandi Metz & Katrina Owen",
              "https://sandimetz.com/products", "book", "~12 hrs",
              "One problem, refactored repeatedly, with the reasoning made explicit. The best available "
              "training for the judgement this capability is about — but do it after you have written "
              "something you are unhappy with."),
            R("Sandi Metz — writing", "Sandi Metz",
              "https://sandimetz.com/blog", "article", "varies",
              "Short, high-density posts; the origin of the \"rules\" people quote at you. Read the source "
              "before accepting the summary. She is consistently clearer about when the rules do not apply "
              "than the people citing her."),
            R("Polished Ruby Programming — value objects and immutability", "Jeremy Evans",
              "https://www.amazon.com/Polished-Ruby-Programming-maintainable-high-performance/dp/1801072728",
              "book", "~3 hrs (chapters)",
              "Overlaps POODR but from an implementer's angle: frozen strings, <code>#freeze</code>, "
              "immutable value semantics, and the performance consequences. Useful because you are also the "
              "person who will maintain the thing."),
        ]),

    # ------------------------------------------------------------------ 6
    dict(
        id=6, cls="c6", title="Gems, Bundler, and the Shape of a Ruby Project",
        situation=(
            "FileMaker ships a <code>.fmp12</code> and the platform is the unit of deployment. Python gave "
            "you virtualenv, pip, and requirements files; Node gave you package.json and node_modules. Ruby "
            "has a different shape: a <code>Gemfile</code> for your application's dependencies, a "
            "<code>.lock</code> file that is committed and authoritative, a <code>gemspec</code> for "
            "libraries, and a strong cultural norm that internal libraries are also gems. "
            "<code>bundle exec</code> exists for a reason that is genuinely non-obvious the first time, and "
            "pessimistic version constraints are a syntax you have to learn rather than guess."
        ),
        bridge=(
            "<strong>Transfers:</strong> requirements.txt / package.json instincts — pinning, lockfiles, and "
            "the difference between declared and resolved dependencies are the same idea. "
            "<strong>Doesn't transfer:</strong> the installation model. Ruby has no per-project "
            "<code>node_modules</code> by default; gems install globally and bundler constrains which "
            "versions your process loads at runtime. That is why <code>bundle exec</code> changes behaviour "
            "and why a second project can \"break\" the first only at the moment it runs — not at install "
            "time."
        ),
        changes=(
            "You can read a <code>Gemfile</code> and predict what <code>bundle install</code> will resolve, "
            "including <code>~&gt;</code> semantics, which surprise nearly everyone. You know why "
            "<code>bundle exec</code> exists and when omitting it produces a bug that cannot happen on a "
            "teammate's machine. You can scaffold a gem, know which four files matter, and reference it from "
            "another project by <code>path:</code> without publishing anything. You know what a binstub is "
            "for."
        ),
        ready=(
            "Given a <code>Gemfile.lock</code> you can trace a single gem's resolved version back to the "
            "constraint that allowed it. You can create a gem, use it locally via <code>path:</code>, then "
            "introduce a deliberate version conflict and read the resolver error until you can explain it "
            "without help. You can say what <code>bundle update</code> does that "
            "<code>bundle install</code> does not."
        ),
        practice=(
            "Run <code>bundle gem</code> and build one real class with one real test. Reference it from a "
            "second project with <code>gem \"thing\", path: \"../thing\"</code>. Then pin a transitive "
            "dependency to an impossible version and read the resolver output carefully until the conflict "
            "report makes sense — this is the skill, not the scaffold. Finally run "
            "<code>bundle exec ruby -e \"puts Gem.loaded_specs.keys\"</code> and compare to what the Gemfile "
            "says."
        ),
        start=[
            R("Gemfile — the reference", "Bundler",
              "https://bundler.io/guides/gemfile.html", "article", "30 min",
              "Every directive, including <code>group</code>, <code>platforms</code>, and the "
              "<code>~&gt;</code> operator with worked examples. Read the pessimistic-constraint section "
              "twice; getting it wrong is a classic first-year Ruby mistake."),
            R("RubyGems Guides", "RubyGems team",
              "https://guides.rubygems.org/", "guide", "~2 hrs",
              "The gem format itself: naming, versioning, executables, the gemspec, and how a gem is found. "
              "Read \"Patterns\" and \"Gemspec\" and skip the publishing walkthrough until you need it."),
            R("Bundler — how it works", "Bundler",
              "https://bundler.io/", "article", "45 min",
              "The conceptual pages, especially on the lockfile and on <code>bundle exec</code>. This is "
              "the document that explains the thing you would otherwise cargo-cult for two years."),
        ],
        deeper=[
            R("RubyGems.org", "RubyGems community",
              "https://www.rubygems.org/", "reference", "varies",
              "Read a gem's page properly once — downloads, dependencies, required Ruby version, source "
              "link, maintenance recency. Judging whether a gem is alive is a real skill and this is where "
              "you practise it."),
            R("Ruby Toolbox", "Ruby Toolbox",
              "https://www.ruby-toolbox.com/", "reference", "varies",
              "Category-by-category comparison with maintenance signals. Useful for \"which of these five "
              "gems do people actually use\" questions, and honest about the ones with no clear winner."),
            R("Creating a gem", "Bundler",
              "https://bundler.io/guides/creating_gem.html", "guide", "1 hr",
              "The scaffold walkthrough, including the parts of <code>bundle gem</code> output that confuse "
              "everyone (why there is both a Gemfile and a gemspec in the same repo)."),
        ]),

    # ------------------------------------------------------------------ 7
    dict(
        id=7, cls="c7", title="Make Testing a Reflex, Not a Project",
        situation=(
            "FileMaker development has essentially no automated testing culture — you click through layouts "
            "and check, and the platform encourages it. That works at FileMaker scale and stops working the "
            "moment logic moves into a language with branches and collaborators. Python and JS at least gave "
            "you pytest and jest. Ruby's testing story is unusually mature and unusually split: Minitest "
            "ships with the language and is plain Ruby; RSpec is a DSL people either love or find "
            "impenetrable. Choosing badly, or skipping the choice, is how a Ruby codebase ends up with no "
            "tests at all."
        ),
        bridge=(
            "<strong>Transfers:</strong> the mechanics of arrange/act/assert, fixtures, and the idea that a "
            "test is executable documentation — pytest and jest get you most of the way. "
            "<strong>Doesn't transfer:</strong> the FileMaker habit of verifying through the UI. Ruby tests "
            "run against objects, not screens, and the value is in the object boundary rather than the "
            "click path. The other gap is cultural: Ruby developers write tests first more often than in "
            "most ecosystems, so reading a Ruby repo without being able to read its specs leaves half the "
            "design invisible."
        ),
        changes=(
            "You can read both RSpec and Minitest fluently, which matters because you will be handed both. "
            "You write tests first when the design is unclear and afterwards when it is not, and you can say "
            "which you are doing. You understand test doubles well enough to know that over-mocking is the "
            "dominant failure mode. You know what a unit test buys versus a request or integration test, and "
            "you know which of your tests would not catch a real bug."
        ),
        ready=(
            "Given an untested class, you produce a meaningful suite in under an hour that a colleague would "
            "trust. You can rewrite a Minitest suite in RSpec and explain what each style makes easy and "
            "hard. You can point at a test you wrote and say what it would <em>not</em> catch — the "
            "meta-skill this capability is actually for."
        ),
        practice=(
            "Take the value object from Capability 5 and write it test-first in Minitest. Then port the same "
            "suite to RSpec and note which version you would want to maintain for two years. Finally break "
            "the implementation in three ways and check which breaks your tests catch — the number is "
            "usually lower than expected, and that number is the lesson."
        ),
        start=[
            R("Minitest", "Seattle.rb / Minitest team",
              "https://github.com/seattlerb/minitest", "guide", "2 hrs",
              "Ships with Ruby, zero DSL, plain assertions. Start here even if you will use RSpec — it is "
              "the smaller thing to learn and it makes RSpec's magic legible rather than mysterious."),
            R("RSpec documentation", "RSpec team",
              "https://rspec.info/documentation/", "guide", "~4 hrs",
              "The dominant Ruby testing DSL and the one you will read most often. Focus on "
              "<code>describe</code>/<code>context</code>/<code>let</code> and on doubles; skim the matcher "
              "list, which you will absorb by use."),
            R("Better Specs", "Better Specs contributors",
              "https://www.betterspecs.org/", "article", "45 min",
              "Community guidelines on RSpec structure, with the reasoning attached. Opinionated and "
              "occasionally dated, but it is how Ruby developers actually argue about test shape."),
        ],
        deeper=[
            R("The Magic Tricks of Testing", "Sandi Metz (RailsConf 2013)",
              "https://www.youtube.com/watch?v=URSWYvyc42M", "video", "40 min",
              "Message-vs-query analysis that tells you when a test is testing the wrong thing. Twelve "
              "years old and still the reference point for the conversation."),
            R("thoughtbot Playbook — testing", "thoughtbot",
              "https://thoughtbot.com/playbook", "article", "1 hr",
              "A consultancy's working conventions, written for people joining their projects. Concrete "
              "enough to copy, and explicit about trade-offs."),
            R("class Exception — what you are actually asserting on", "Ruby core docs",
              f"{D}/Exception.html", "article", "20 min",
              "Read the class hierarchy once. Knowing that <code>StandardError</code> sits below "
              "<code>Exception</code> is what stops you writing a <code>rescue</code> that swallows "
              "<code>Interrupt</code> — a mistake that is easy to test around and hard to notice."),
        ]),

    # ------------------------------------------------------------------ 8
    dict(
        id=8, cls="c8", title="Read the Magic: Metaprogramming Literacy and Debugging",
        situation=(
            "You will open a Ruby file and find a method that does not exist, called from a method you "
            "cannot find, configured by a DSL with no obvious implementation. This is not obfuscation — it "
            "is <code>method_missing</code>, <code>define_method</code>, <code>const_missing</code>, and "
            "blocks evaluated with <code>instance_eval</code>. It is also the reason Rails feels like magic "
            "to newcomers and like a well-built machine to people who can read it. The other half of this "
            "capability is debugging: FileMaker's Script Debugger is better than what most Ruby developers "
            "use by default, and you should not regress."
        ),
        bridge=(
            "<strong>Transfers:</strong> your debugging discipline. You already step through scripts, "
            "inspect variable state, and watch a call stack — that is exactly the right instinct and Ruby "
            "rewards it. "
            "<strong>Doesn't transfer:</strong> the assumption that the code you are reading contains the "
            "logic. In FileMaker a script is a linear list of steps you can read top to bottom. In Ruby a "
            "method can be generated at load time, and the fastest way to find it is often the debugger "
            "rather than the source tree."
        ),
        changes=(
            "You can find the method that defines another method, in one file-open, using "
            "<code>method(:x).source_location</code> or a breakpoint. You know where to look when something "
            "\"just works\" — <code>included</code> hooks, <code>const_missing</code>, "
            "<code>respond_to_missing?</code>. You stop fearing monkeypatches in gems and start reading them "
            "as normal Ruby with normal trade-offs. You debug with breakpoints and <code>binding.irb</code>, "
            "and you know when a <code>puts</code> is honestly faster."
        ),
        ready=(
            "Given a DSL you have never seen, you can trace a single directive to its definition in one "
            "file-open and explain the mechanism without running the code. You can set a breakpoint, step "
            "into a generated method, and inspect the call stack. You can write a five-line reproduction of "
            "a metaprogramming trick from scratch — which is the difference between having read about it and "
            "knowing it."
        ),
        practice=(
            "Pick a gem with a configuration DSL. Find where its directives are defined, then reproduce the "
            "mechanism in five lines: a class method that stores a config hash, a block evaluated with "
            "<code>instance_eval</code>, and a <code>method_missing</code> that reads from it. Then set a "
            "breakpoint inside your reproduction with the <code>debug</code> gem, step through, and print "
            "<code>caller</code>. Read a backtrace you did not write and explain every frame."
        ),
        start=[
            R("Metaprogramming Ruby 2", "Paolo Perrotta",
              "https://pragprog.com/titles/ppmetr2/metaprogramming-ruby-2/", "book", "~12 hrs",
              "Still the standard text, and the right one for you because it is structured as patterns to "
              "<em>recognise</em> rather than tricks to perform. Read it to demystify code you did not "
              "write, not to start writing DSLs."),
            R("debug — the built-in debugger", "Ruby core team",
              "https://github.com/ruby/debug", "guide", "1 hr",
              "Bundled with Ruby. <code>binding.break</code>, <code>break</code>, <code>step</code>, "
              "<code>info</code>. This is the Script Debugger replacement, and it is close enough that the "
              "transition is short."),
            R("class BasicObject — method_missing and friends", "Ruby core docs",
              f"{D}/BasicObject.html", "article", "20 min",
              "The root of the object hierarchy and the home of <code>method_missing</code>, "
              "<code>instance_eval</code>, and <code>const_missing</code>. Twenty minutes here explains most "
              "of the \"magic\" you will meet."),
        ],
        deeper=[
            R("Pry", "Pry team",
              "https://github.com/pry/pry", "guide", "1 hr",
              "The older, richer REPL — <code>cd</code> into objects, <code>ls</code> to see methods, "
              "<code>find-method</code>. Still common in existing projects, and its introspection commands "
              "are a fast way to answer \"where is this defined\"."),
            R("Rebuilding Rails", "Noah Gibbs",
              "https://rebuilding-rails.com/", "book", "~20 hrs",
              "Build a miniature Rails to see why the framework's magic works. Arguably the single best "
              "answer to \"why does Rails feel like magic\" — but it is a project, not a read, so schedule "
              "it rather than starting it casually."),
            R("IRB — introspection from the prompt", "Ruby core team",
              "https://github.com/ruby/irb", "guide", "30 min",
              "The default REPL in modern Ruby, now with a real command set. Cheapest possible habit: keep "
              "one open and answer questions by asking the object instead of searching the web."),
        ]),
]

GRAPH = """%%{init: {
  'theme': 'base',
  'themeVariables': {
    'primaryColor': '#eef0fa',
    'primaryBorderColor': '#00049E',
    'primaryTextColor': '#00049E',
    'lineColor': '#706F6F',
    'fontSize': '13px',
    'fontFamily': 'Arial, sans-serif',
    'edgeLabelBackground': '#ffffff'
  }
}}%%
graph TD
    C1["1. Object Model"]
    C2["2. Blocks &amp; Procs"]
    C3["3. Enumerable"]
    C4["4. Duck Typing"]
    C5["5. Value Objects &amp; Nil"]
    C6["6. Gems &amp; Bundler"]
    C7["7. Testing"]
    C8["8. Reading Magic"]

    C1 --> C2
    C1 --> C4
    C1 --> C6
    C1 --> C7
    C2 --> C3
    C2 --> C8
    C3 --> C5
    C4 --> C5
    C5 --> C7
    C7 --> C8
    C6 --> C7

    classDef default fill:#eef0fa,stroke:#00049E,stroke-width:2px,color:#00049E,font-weight:700,rx:20,ry:20
    classDef alongside fill:#f8f8f8,stroke:#706F6F,stroke-width:1.5px,stroke-dasharray:5 4,color:#4a4a49,font-weight:600,rx:20,ry:20

    style C1 fill:#eef0fa,stroke:#00049E,color:#00049E
    style C2 fill:#e6f7f7,stroke:#006b6b,color:#005555
    style C3 fill:#ededfc,stroke:#1a1f99,color:#1a1f99
    style C4 fill:#e6f4fa,stroke:#00698f,color:#005a7a
    style C5 fill:#f2f0f8,stroke:#5a4a8a,color:#4a3d75
    style C6 fill:#fef3e6,stroke:#8a4500,color:#6b3600
    style C7 fill:#edf7f1,stroke:#2d7a4a,color:#1f6338
    style C8 fill:#f8edf4,stroke:#7a2d5a,color:#5e1d45
"""

HEADER_P = (
    "An accelerated Ruby course for an engineer arriving from FileMaker, Python, TypeScript, and a "
    "little C#. Each capability names <em>what transfers</em> and <em>what breaks</em> in your existing "
    "mental model, then gives you the smallest honest set of resources and a practice exercise. This is "
    "the language, not Rails &mdash; <a href=\"https://cristoslc.github.io/rails-capability-map/"
    "capability-map.html\">the Rails map</a> covers the framework once this is solid. Start with "
    "<strong>Capability 1</strong>, which is the gateway."
)

LEGEND = (
    "<strong>1. Object Model</strong> is the gateway and feeds almost everything: <strong>2. Blocks</strong> "
    "and <strong>4. Duck Typing</strong> both rest on knowing where methods live. "
    "<strong>2. Blocks</strong> unlocks <strong>3. Enumerable</strong> (every Enumerable method is a block "
    "API) and, later, <strong>8. Reading Magic</strong> (DSLs are blocks plus <code>instance_eval</code>). "
    "<strong>3</strong> and <strong>4</strong> converge on <strong>5. Value Objects &amp; Nil</strong> &mdash; "
    "you cannot design a value object without both a collection vocabulary and a contract discipline. "
    "<strong>6. Gems &amp; Bundler</strong> is deliberately early and deliberately independent: you need it "
    "to work on anything real. <strong>5</strong> feeds <strong>7. Testing</strong> (the first thing worth "
    "testing is a value object) and <strong>6</strong> feeds <strong>7</strong> (you cannot run a suite "
    "without bundler). <strong>7</strong> feeds <strong>8</strong>: you can only safely change code you can "
    "check, which is what makes reading generated code tractable."
)

BOOKS = [
    "<em>The Well-Grounded Rubyist</em>, 4th ed &mdash; Black &amp; Leo III",
    "<em>Practical Object-Oriented Design</em>, 2nd ed &mdash; Metz",
    "<em>99 Bottles of OOP</em>, 2nd ed &mdash; Metz &amp; Owen",
    "<em>Polished Ruby Programming</em>, 2nd ed &mdash; Evans",
    "<em>Metaprogramming Ruby 2</em> &mdash; Perrotta",
    "<em>Ruby Under a Microscope</em> &mdash; Shaughnessy",
    "<em>Rebuilding Rails</em> &mdash; Gibbs",
]

SLUGS = [
    "object-model",
    "blocks-procs",
    "enumerable",
    "duck-typing",
    "value-objects-and-nil",
    "gems-and-bundler",
    "testing",
    "reading-magic",
]

BRIDGE_ANCHOR = """        <div class="section-label">The situation</div>
        <p class="prose">${cap.situation}</p>
        <div class="section-label">What changes</div>"""

BRIDGE_NEW = """        <div class="section-label">The situation</div>
        <p class="prose">${cap.situation}</p>
        ${cap.bridge ? `<div class="section-label">Coming from your background</div>
        <div class="bridge-box">${cap.bridge}</div>` : ''}
        <div class="section-label">What changes</div>"""

BRIDGE_CSS_ANCHOR = """  .format-badge.research { background: var(--c2-light); color: var(--c2-on-light); }"""

BRIDGE_CSS_NEW = """  .format-badge.research { background: var(--c2-light); color: var(--c2-on-light); }
  .format-badge.exercise { background: var(--c7-light); color: var(--c7-on-light); }
  .format-badge.reference { background: var(--bg); color: var(--text-secondary); border: 1px solid var(--border); }

  .bridge-box {
    background: var(--surface);
    border-left: 3px solid var(--accent);
    border-top: 1px solid var(--border);
    border-right: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
    padding: 0.6rem 0.85rem;
    border-radius: 0 var(--radius) var(--radius) 0;
    font-size: 0.85rem;
    color: var(--text);
    margin-top: 0.3rem;
    line-height: 1.55;
  }"""


def cap_to_markdown(cap):
    lines = [
        f"# {cap['id']}. {cap['title']}", "",
        "[Back to Capability Map](capability-map.html)", "",
        f"**The situation:** {cap['situation']}", "",
        f"**Coming from your background:** {cap['bridge']}", "",
        f"**What changes:** {cap['changes']}", "",
        f"**You're ready when:** {cap['ready']}", "",
        "### Start here", "",
        "| Resource | Format | Time | Why this one |",
        "|----------|--------|------|-------------|",
    ]
    for r in cap["startResources"]:
        lines.append(f"| [{r['title']}]({r['url']}) — {r['author']} | {r['format'].title()} | "
                     f"{r['time']} | {r['desc']} |")
    lines += ["", "### Go deeper", "",
              "| Resource | Format | Time | What it adds |",
              "|----------|--------|------|-------------|"]
    for r in cap["deeperResources"]:
        lines.append(f"| [{r['title']}]({r['url']}) — {r['author']} | {r['format'].title()} | "
                     f"{r['time']} | {r['desc']} |")
    lines += ["", "### Practice This", "", cap["practice"], ""]
    return "\n".join(lines)


def validate_css(shell):
    """Guard against a patch landing inside a CSS block and swallowing rules.

    This exact bug shipped once: a replacement inserted a `.practice-box {` opener
    just before the real `.practice-box` rule, so `.format-badge.book` and
    `.resource-info` became invalid nested declarations. Losing
    `.resource-info { flex-grow: 1; min-width: 0 }` silently collapsed the resource
    column and wrapped the time label. Braces still balanced, so nothing caught it.
    """
    css = re.search(r"<style>(.*?)</style>", shell, re.S)
    if not css:
        raise SystemExit("FAIL: no <style> block found")
    body = css.group(1)
    if body.count("{") != body.count("}"):
        raise SystemExit(f"FAIL: CSS braces unbalanced ({body.count('{')} open, "
                         f"{body.count('}')} close)")

    # Each must appear at least once as a top-level rule. (Some legitimately
    # repeat inside an @media block, so exact count is the wrong assertion.)
    required = [".resource-info", ".resource-time", ".resource-title",
                ".resource-author", ".resource-desc", ".format-badge.book",
                ".practice-box", ".bridge-box", ".subsection-body",
                ".ready-box", ".format-badge.exercise", ".format-badge.reference"]
    for sel in required:
        if not re.search(r"^\s*" + re.escape(sel) + r"\s*\{", body, re.M):
            raise SystemExit(f"FAIL: {sel} has no top-level CSS rule (swallowed by a bad patch?)")

    # The specific casualty of the bug that shipped: .resource-info lost its body,
    # which silently collapsed the resource column and wrapped the time label.
    m = re.search(r"^\s*\.resource-info\s*\{([^}]*)\}", body, re.M)
    if not m or "flex-grow" not in m.group(1):
        raise SystemExit("FAIL: .resource-info rule is missing its flex-grow declaration")

    # A rule body must not open a new selector directly.
    if re.search(r"\.practice-box\s*\{\s*\n\s*\.", body):
        raise SystemExit("FAIL: a selector is nested directly inside .practice-box")
    return True


def build_html():
    shell = SHELL.read_text(encoding="utf-8")

    replacements = 0

    def sub_once(old, new, label):
        nonlocal shell, replacements
        if old not in shell:
            raise SystemExit(f"FAIL: anchor not found in shell: {label}")
        shell = shell.replace(old, new, 1)
        replacements += 1

    sub_once("<title>TL Capability Map</title>", "<title>Ruby Capability Map</title>", "title")
    sub_once("<h1>TL Capability Map", "<h1>Ruby Capability Map", "h1")
    sub_once("https://github.com/cristoslc/tl-learning-plan", REPO, "h1 github link")

    header_old = re.search(r"<p>A capability-based program.*?</p>", shell, re.S).group(0)
    sub_once(header_old, f"<p>{HEADER_P}</p>", "header paragraph")

    legend_old = re.search(r'<div class="map-legend">.*?</div>', shell, re.S).group(0)
    sub_once(legend_old, f'<div class="map-legend">\n{LEGEND}\n    </div>', "legend")

    books_old = re.search(r'<ul class="book-list">.*?</ul>', shell, re.S).group(0)
    books_html = "\n".join(f"        <li>{b}</li>" for b in BOOKS)
    sub_once(books_old, f'<ul class="book-list">\n{books_html}\n      </ul>', "books")

    books_heading_old = "<h2>Books (O'Reilly Learning)</h2>"
    sub_once(books_heading_old, "<h2>Key texts</h2>", "books heading")

    footer_old = re.search(r"<span>TL Development Program.*?</span>", shell, re.S).group(0)
    sub_once(
        footer_old,
        f"<span>Ruby Capability Map &mdash; December 2026 &middot; "
        f"<a href=\"{REPO}\" style=\"color: var(--accent);\">Source on GitHub</a></span>",
        "footer",
    )

    # The shell references its localStorage key twice (getItem and setItem).
    # Replace ALL occurrences or saves collide with the sibling maps' progress.
    key_hits = shell.count("'tl-cap-progress'")
    if key_hits != 2:
        raise SystemExit(f"FAIL: expected 2 localStorage key refs, found {key_hits}")
    shell = shell.replace("'tl-cap-progress'", "'ruby-cap-progress'")
    replacements += 1

    # New per-card section: "Coming from your background"
    sub_once(BRIDGE_ANCHOR, BRIDGE_NEW, "render cap-body bridge")
    sub_once(BRIDGE_CSS_ANCHOR, BRIDGE_CSS_NEW, "bridge + badge css")

    # Add filter buttons for the two formats this map uses that the shell lacks.
    filter_anchor = (
        '        <button class="filter-btn" aria-pressed="false" data-filter="book" '
        'aria-describedby="filter-label">Book</button>'
    )
    filter_new = filter_anchor + (
        '\n        <button class="filter-btn" aria-pressed="false" data-filter="guide" '
        'aria-describedby="filter-label">Guide</button>'
        '\n        <button class="filter-btn" aria-pressed="false" data-filter="exercise" '
        'aria-describedby="filter-label">Exercise</button>'
    )
    sub_once(filter_anchor, filter_new, "filter buttons")

    # DATA block
    i = shell.index("const DATA = [")
    j = shell.index("const CHEVRON_SVG")
    caps_json = json.dumps(CAPS, ensure_ascii=False, indent=2)
    shell = shell[:i] + "const DATA =\n" + caps_json + ";\n\n" + shell[j:]

    # Mermaid block
    i = shell.index('<pre class="mermaid">')
    j = shell.index("</pre>", i) + len("</pre>")
    shell = shell[:i] + '<pre class="mermaid">\n' + GRAPH + "</pre>" + shell[j:]

    validate_css(shell)
    (DIST / "capability-map.html").write_text(shell, encoding="utf-8")
    return replacements


def main():
    for cap in CAPS:
        cap["startResources"] = cap.pop("start")
        cap["deeperResources"] = cap.pop("deeper")

    DIST.mkdir(parents=True, exist_ok=True)
    n = build_html()

    html = (DIST / "capability-map.html").read_text(encoding="utf-8")
    mmd = GRAPH
    md_files = {f"capability-{c['id']:02d}-{SLUGS[c['id'] - 1]}.md": cap_to_markdown(c)
                for c in CAPS}
    index = ('<!DOCTYPE html>\n<meta http-equiv="refresh" content="0;url=capability-map.html">\n'
             '<link rel="canonical" href="capability-map.html">\n')

    for out in OUT_DIRS:
        (out / "capabilities").mkdir(parents=True, exist_ok=True)
        (out / "capability-map.html").write_text(html, encoding="utf-8")
        (out / "capability-graph.mmd").write_text(mmd, encoding="utf-8")
        (out / "index.html").write_text(index, encoding="utf-8")
        for name, body in md_files.items():
            (out / "capabilities" / name).write_text(body, encoding="utf-8")

    print(f"OK: {len(CAPS)} capabilities, {n} shell patches, "
          f"{len(md_files)} markdown files x {len(OUT_DIRS)} output dirs "
          f"({', '.join(str(o.name) for o in OUT_DIRS)})")


if __name__ == "__main__":
    main()
