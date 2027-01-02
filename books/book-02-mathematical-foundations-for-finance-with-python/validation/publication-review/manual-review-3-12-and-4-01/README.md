# Manual editorial review of Book 1 Section 3.12 and Book 2 Section 4.1

[Previous review](../manual-review-3-11-and-3-10/README.md) · The sentence-by-sentence review covers 74 of 537 numbered sections, including 38 of 322 in Book 1 and 36 of 215 in Book 2.

## Editorial findings

- [Pure Functions and Reproducibility](https://sssamant21.github.io/python-financial-mathematics/chapter-03/3.12-pure-functions-and-reproducibility.html) explains why two analysts can obtain different results from identical inputs. The revised lab compares the caller’s settings, flags and traps after a successful valuation, invalid input and overflow. Starting with a DivisionByZero flag makes it possible to detect a new Inexact flag while checking that the old flag survives. Previously, the script could print a success message with zero doctests under -OO. It now stops when assertions are disabled or no examples run.
- [Exponential Growth and Decay](https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-04/4.01-exponential-growth-and-decay.html) distinguishes the model’s cumulative change from the undefined percentage return on a zero initial balance. The worked examples explain the difference between signed change and the magnitude of a decline, and why an irrational rate can still have a well-defined positive growth factor. The revised lab checks both growth and decay and preserves the ratio and period count for an irrational root. All seven worked answers were reviewed.

See [line edits](changes.csv), [Python revisions](snippets.csv) and [source and HTML identifiers](pages.csv). Independent approval remains pending.

## Verification

Run [review_checks.py](review_checks.py) with assertions enabled in a trusted checkout using Python 3.12 and mypy 2.5.0. The [Linux results](results.txt) include two doctests, optimization guards, strict type checking of five files and 12 caller contexts with five failure cases each. Discounting 1000 at 3.7% for 17 periods agreed with the rational benchmark within relative error 10⁻³⁸. A separate check verified final underflow to zero. The lab covers one thread of execution.

The Book 2 reference suite checks 364 forward values against repeated additions, recovers 252 rates and tests 2,570 integer root cases. The review also checked all four comparison rows, the worked examples and the exercise calculations. Both published companion scripts matched the tested copies.

All 15,020 internal references resolved in a local scan of 602 HTML pages with 18,516 math elements. [Chromium checks](layout.csv) found no horizontal page overflow or MathML errors at 375 and 1,280 pixels. All seven distinct external manuscript URLs returned HTTP 200 and the specified fragments were present. Testing used Linux and Python 3.12.16. Windows and physical phones were outside this pass.

## Publication

The [Pages commit](https://github.com/sssamant21/python-financial-mathematics/commit/7f0c0cb6adac4af5ba17355a06f5599a3b5173eb) changed only these two pages. Run [verify_publication.py](verify_publication.py) to compare the 51 previously checked pages and both revised pages with their expected HTML.
After [deployment](https://github.com/sssamant21/python-financial-mathematics/actions/runs/53227716868), all 53 [public responses](publication.csv) returned HTTP 200 and matched their expected Git blob IDs.
