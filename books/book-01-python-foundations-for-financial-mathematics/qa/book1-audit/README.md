# Book 1 validation · phase 1

See the [29 December regression](REGRESSION-2026-12-29.md) for the current source hashes, suite counts and recovery notes. The phase 1 record below is historical.

Publication remains on hold. The starting revision is 2a567990d0ecdf9da5a94d263a312f49efc7b999. The locked table of contents and all 358 source files in base.json were checked against GitHub blob IDs. The tracker covers 322 numbered sections and eight solutions companions. Its blob column identifies the actual manuscript tested. Prior scoped credit for 51 sections comes from the historical tracker and does not confer new acceptance. No approval or merge is authorized.

From Book 1 root run python qa/book1-audit/audit.py followed by python qa/book1-audit/typecheck.py in the recorded environment. The latter replaces preliminary batch type results with isolated strict runs. Read runtime-* and mypy-* in numeric order to reconstruct runtime.log and isolated.log. The raw URL inventory in sources.tsv still requires substantive verification. No URL count certifies a claim.

All 276 extracted unittest suites passed with 2,997 tests. This covers the exact test blocks and dependencies assembled by audit.py, with fixtures in temporary directories. It excludes unassembled applications, platform exercises and listings outside those suites. Of 1,192 Python fences, 1,190 compiled standalone. The two break statements in 2.10 require their surrounding loop. Strict mypy 2.5.0 passed 23 isolated targets. The other 253 need investigation, including missing annotations, dependency stubs and argument types. Keep their diagnostics separate from runtime results. Chapter 4 fixture construction in 4.1 and 4.4 now avoids an incompatible dictionary unpack. Sections 4.11–4.14 and the companion explicitly reject custom container and field-key representations.

See ../RELEASE-SCOPE.md and ../VALIDATION-TRACKER.md for the binding gates. Mathematical, financial, pedagogical, reference and independent acceptance remain open until separately documented.
