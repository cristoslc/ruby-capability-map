# 7. Make Testing a Reflex, Not a Project

[Back to Capability Map](capability-map.html)

**The situation:** FileMaker development has essentially no automated testing culture — you click through layouts and check, and the platform encourages it. That works at FileMaker scale and stops working the moment logic moves into a language with branches and collaborators. Python and JS at least gave you pytest and jest. Ruby's testing story is unusually mature and unusually split: Minitest ships with the language and is plain Ruby; RSpec is a DSL people either love or find impenetrable. Choosing badly, or skipping the choice, is how a Ruby codebase ends up with no tests at all.

**Coming from your background:** <strong>Transfers:</strong> the mechanics of arrange/act/assert, fixtures, and the idea that a test is executable documentation — pytest and jest get you most of the way. <strong>Doesn't transfer:</strong> the FileMaker habit of verifying through the UI. Ruby tests run against objects, not screens, and the value is in the object boundary rather than the click path. The other gap is cultural: Ruby developers write tests first more often than in most ecosystems, so reading a Ruby repo without being able to read its specs leaves half the design invisible.

**What changes:** You can read both RSpec and Minitest fluently, which matters because you will be handed both. You write tests first when the design is unclear and afterwards when it is not, and you can say which you are doing. You understand test doubles well enough to know that over-mocking is the dominant failure mode. You know what a unit test buys versus a request or integration test, and you know which of your tests would not catch a real bug.

**You're ready when:** Given an untested class, you produce a meaningful suite in under an hour that a colleague would trust. You can rewrite a Minitest suite in RSpec and explain what each style makes easy and hard. You can point at a test you wrote and say what it would <em>not</em> catch — the meta-skill this capability is actually for.

### Start here

| Resource | Format | Time | Why this one |
|----------|--------|------|-------------|
| [Minitest](https://github.com/seattlerb/minitest) — Seattle.rb / Minitest team | Guide | 2 hrs | Ships with Ruby, zero DSL, plain assertions. Start here even if you will use RSpec — it is the smaller thing to learn and it makes RSpec's magic legible rather than mysterious. |
| [RSpec documentation](https://rspec.info/documentation/) — RSpec team | Guide | ~4 hrs | The dominant Ruby testing DSL and the one you will read most often. Focus on <code>describe</code>/<code>context</code>/<code>let</code> and on doubles; skim the matcher list, which you will absorb by use. |
| [Better Specs](https://www.betterspecs.org/) — Better Specs contributors | Article | 45 min | Community guidelines on RSpec structure, with the reasoning attached. Opinionated and occasionally dated, but it is how Ruby developers actually argue about test shape. |

### Go deeper

| Resource | Format | Time | What it adds |
|----------|--------|------|-------------|
| [The Magic Tricks of Testing](https://www.youtube.com/watch?v=URSWYvyc42M) — Sandi Metz (RailsConf 2013) | Video | 40 min | Message-vs-query analysis that tells you when a test is testing the wrong thing. Twelve years old and still the reference point for the conversation. |
| [thoughtbot Playbook — testing](https://thoughtbot.com/playbook) — thoughtbot | Article | 1 hr | A consultancy's working conventions, written for people joining their projects. Concrete enough to copy, and explicit about trade-offs. |
| [class Exception — what you are actually asserting on](https://docs.ruby-lang.org/en/4.0/Exception.html) — Ruby core docs | Article | 20 min | Read the class hierarchy once. Knowing that <code>StandardError</code> sits below <code>Exception</code> is what stops you writing a <code>rescue</code> that swallows <code>Interrupt</code> — a mistake that is easy to test around and hard to notice. |

### Practice This

Take the value object from Capability 5 and write it test-first in Minitest. Then port the same suite to RSpec and note which version you would want to maintain for two years. Finally break the implementation in three ways and check which breaks your tests catch — the number is usually lower than expected, and that number is the lesson.
