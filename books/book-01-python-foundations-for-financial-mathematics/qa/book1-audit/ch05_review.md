# Chapter 5 review · 23 December 2026

**Publication remains on hold.** Starting [revision e5e85be](https://github.com/sssamant21/python-financial-mathematics/commit/e5e85be0285054f8a7aa8d337a40d73917bcc83f). Scope covers Sections 5.1–5.13 and the companion. The chapter index and historical completion labels now distinguish manuscript coverage from independent approval.

## Findings and evidence

| Section | Finding and verification |
|---|---|
| 5.1 | A list subclass overriding iteration to yield nothing turned an invalid holding into an empty snapshot. The new check rejects container and string-key subclasses before selection, consistent with Chapter 4. Zero remains valid. |
| 5.2 | The three import styles agree on quantity validation. Tests distinguish module identity, rebinding a name and changing a shared object. |
| 5.3 | JSON duplicate detection and calendar parsing precede schedule construction. The synthetic signed amounts sum to 40 USD before discounting. |
| 5.4 | All six permutations from 5.3 retain E1 and E2 on the inclusive leap-day boundary. An event list hiding its rows now fails. The parser supplies the investor perspective. |
| 5.5 | The package facade and relative imports agree. The holdings validator now enforces the same container rules as 5.1. |
| 5.6 | Removing the fixture dependency triggered the expected pip check failure. Reinstallation restored behavior. This tests dependency metadata and selected behavior separately. |
| 5.7 | Two virtual environments resolved distinct markers. Recreating the first environment removed its marker while preserving the second. |
| 5.8 | Two installs reproduced the selected result. A deliberately altered local wheel was rejected when checked against the original digest. No public index was needed. |
| 5.9 | The flat-layout CLI works with external input paths. The public helper now rejects hidden rows. The wire quantity is a string here, unlike the Decimal object in 5.1. |
| 5.10 | Previously, passing --currency BAD --currency=EUR returned success with EUR. The CLI now collects occurrences and rejects repeats of all four options before precedence resolution. Tests check exit code 2 and empty stdout. This single-occurrence rule is a change in CLI behavior. |
| 5.11 | The 30.010 example distinguishes rounding stages. New totals 1.005 and 1.015 distinguish half-even from half-up and truncation. The text gives the precision bound and amount grammar. |
| 5.12 | A wheel built with pip 26.3 and setuptools 84.2.1 passed eight installed tests. Both entry points agreed on USD 30.01. Missing arguments failed without a report. The verifier checks the backend pin. Checking the builder pip version remains a preparation step. |
| 5.13 | All 20 numbered prompts match solution headings. The rubric totals 100 points. Written answers require human assessment. |
| Solutions | The expanded installed suite passed 12 tests, including four additions on import silence, CLI failure, external file paths and byte identity. The other eight repeat the base suite. |

## Reproduction

Linux CPython 3.12.16 and mypy 2.5.0. Run from Book 1 in a disposable environment containing the reviewed build tools. Expose the user site through PYTHONPATH if mypy is installed there because the runner changes HOME.

```sh
python qa/book1-audit/ch05_modules.py
python qa/book1-audit/labs.py
python qa/book1-audit/package.py
python qa/book1-audit/ch05_checks.py
```

[Module runs](ch05_modules.log) · [Environment labs](ch05_labs.log) · [Installed and research tests](ch05_package.log) · [Independent results](ch05_checks.log). The labs and package scripts write labs.log and package.log. The chapter copies preserve this run separately. Inspect every exit code. All 38 Python blocks compiled. Each of 13 runnable assemblies passed strict mypy. The 88 test executions represent 80 distinct methods. The three environment scripts have workflow checks and still have no embedded unittest suite.

[Independent checks](ch05_checks.py) compute cents from integer ten-thousandths using quotient, remainder and parity. The 1,103 inputs per implementation include 1,000 consecutive values, three aggregation cases and 100 seeded baskets. The two implementations share code, so agreement alone would provide weak evidence. These checks are separate from earlier benchmark counts. The script also demonstrates wrong answers from two temporary rounding substitutions.

[Source register](ch05_sources.tsv) covers 33 retrieved pages. Selected claims were checked against [argparse append](https://docs.python.org/3/library/argparse.html), [Decimal contexts](https://docs.python.org/3/library/decimal.html), [hash checking](https://pip.pypa.io/en/stable/topics/secure-installs/), and the [pip](https://github.com/advisories/GHSA-qwm4-qh6w-59xr) and [setuptools](https://github.com/advisories/GHSA-xmj3-9gf7-h52w) version ranges. Individual anchors and every claim have no blanket certification.

The [record script](ch05_record.py) validates the [manifest](ch05_manifest.txt) before restoring these rows. Run it after earlier tracker phases and then run editorial_queue.py. Windows and macOS execution, other Python versions, interactive rendering, independent review and the final whole-book regression remain open.
