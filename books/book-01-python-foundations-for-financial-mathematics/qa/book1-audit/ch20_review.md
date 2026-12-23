# Chapter 20 · Testing and engineering financial Python · 23 December 2026

**Scoped review based on ea71d9d. Release on hold.** The [manifest](ch20_manifest.txt) pins 16 sections. Evidence covers selected mathematical and software contracts in one environment. Independent model acceptance, platform testing, packaging and release approval remain open.

## Reproducibility finding

Before this change, 20.13 converted arbitrary iterables to lists. With a 10% rate, the schedule [−100, 110] returned zero. Passing the mapping {110.0: −100.0, −100.0: 110.0} silently selected keys in insertion order and returned 19.090909090909093. Repeating the same input digest would preserve the error.

The revised example validates the rate before consuming payments, rejects direct mappings, sets, text and buffers, and accepts at most 1,000 finite built-in floats. It follows 20.8's collection policy while retaining the stricter float requirement. A single snapshot feeds both valuation and serialization. The four new tests cover collection types, read-ahead at the limit, invalid rates before consumption and order-sensitive valuation. The former repeat test compared a call with itself. It now checks literal expected JSON bytes and the corresponding digest for list and iterator inputs. An iterator may still conceal an unordered source. No check establishes upstream chronology or authenticity.

## Evidence by section

| Section | Selected verification |
|---|---|
| 20.1 | Checked periodic NPV against rational discounting and reversed the discount sign to test detection. |
| 20.2 | Compared decimal returns with 19.1. Checked the distinction between removable assertions and unittest checks. |
| 20.3 | Checked one-period PV, zero-period identities and scaled values at 550 periods. |
| 20.4 | Tested boundary rates, finite extremes and valid zero cases. |
| 20.5 | Verified inclusive reference-based tolerance. Changing its scale to the actual value broke the tests. |
| 20.6 | Verified 2.345 rounds to 2.34 half-even and 2.35 half-up. Forcing one policy was detected. |
| 20.7 | Verified the portfolio benchmark 0.25 × (−0.1) + 0.75 × 0.2 = 0.125 and NPV scaling assumptions. |
| 20.8 | Rechecked 26 input cases including buffers, late iterator errors, time ordering, USD and annual units. |
| 20.9 | Checked numerical failure classification separately from input rejection. |
| 20.10 | Ran event, result omission and invalid-run-ID tests. Production log sinks remain outside this exercise. |
| 20.11 | Checked runtime restrictions separately from static typing. |
| 20.12 | Compared the periodic timing convention with numerical results and invalid-input behavior. |
| 20.13 | Verified digest and order using independent expected bytes and six targeted faults. |
| 20.14 | Checked one-period discounting and distinguished formula verification from model suitability. |
| 20.15 | Staged the package, compiled it, ran the demo and discovered its tests. Timing, compounding and lost-rate faults were detected. Horner evaluation remains vulnerable to rounding, cancellation and underflow. |
| 20.16 | Verified the one-period payment example. An extra discount period failed three tests. |

## Reproduction and limits

Run trusted listings from the Book 1 root in a disposable checkout. Python 3.12.16, mypy 2.5.0 and Pandoc 3.1.11.1 were used. The shared input harness also updates the 2.12 row. Preserve its current chapter review when regenerating this chapter alone.

~~~sh
export PYTHONUSERBASE=$(python -m site --user-base)
q=qa/book1-audit
cp "$q/sections.csv" "$q/sections.before20"
python "$q/testing_review.py"
python "$q/testing_checks.py"
cp "$q/sections.csv" "$q/sections.after20"
python "$q/input_checks.py"
mv "$q/sections.after20" "$q/sections.csv"
python "$q/ch20_record.py"
python "$q/ch20_replay.py"
~~~

The [execution log](testing.log) covers 22 Python blocks, including four assembled package files, 16 strict type checks and 209 tests. The [optimized replay](ch20_replay.json) repeated the same 209 tests under Python -O. The [178 comparisons](testing_checks.csv) include 17 deliberate faults. The [additional probes](ch20_replay.py) detected eight more. One deliberately incorrect upper limit triggered a ValueError in the valid 1,000-item test. The probe recognizes that specific error as detection. The [input results](input_checks.csv) include 26 separate 20.8 cases. No Chapter 2 results count toward this total.

The [source map](ch20_sources.tsv) groups 17 retrieved pages. Selected comparisons covered Python assertion behavior, typing, unittest discovery and the Federal Reserve's SR 26-2 supersession of SR 11-7 and SR 21-8. The historical attachment remains labeled. This review does not establish regulatory applicability, complete fault coverage or correctness of every exercise.
