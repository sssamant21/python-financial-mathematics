# F28 follow-up: real local environment checks

Pinned source 605017e9ab934efdb3ee51fb347e444970445cac; exact Chapter 1 setup manuscript blob caf837b6569031faeac08d63d0bd93fa3c0462e3. Python 3.12.16; temporary venv with system site packages enabled and additional nbclient 0.11.0, ipykernel 7.4.0 and JupyterLab 4.7.0. Inherited NumPy 2.3.5, pandas 2.2.3 and Matplotlib 3.10.8. This is a scoped Linux environment, not the original clean-environment profile or a supported-platform certification.

- **ENV-04 open.** Real TCP kernel failed before kernel_info (`Operation not permitted (src/ip_resolver.cpp:542)`). IPC kernel independently failed to bind its Unix socket (Operation not permitted). Both failures and empty check records retained: [TCP](tcp-failure.log) ([initial runner](notebook-tcp-initial.py)), [IPC](ipc-failure.log). No cell was executed.
- **ENV-05 partial.** Independent [authenticated server check](server-result.json): local lab HTML and status API returned 200; same API without an auth header returned 403. Server exited during cleanup. No browser UI or notebook execution. Credentials and server logs excluded.
- **ENV-06 scoped Linux pass.** [Actual wrong-interpreter example](wrong-environment.json) created a fresh env without NumPy, verified interpreter/pip identities, reproduced ModuleNotFoundError on the exact source cell, then switched to the intended environment and reran it. Cash-flow sum 100+120+150=370. No Windows/macOS claim.
- **ENV-01/02/03/07/08 remain open**. ENV-07 depends on a working kernel; supported-platform recreation needs actual platform hosts.

Reproduce using a venv with numpy, pandas, matplotlib, nbclient, ipykernel and jupyterlab:
```bash
python notebook.py PATH_TO_SECTION_1_05.md OUT_TCP caf837b6569031faeac08d63d0bd93fa3c0462e3 tcp
python notebook.py PATH_TO_SECTION_1_05.md OUT_IPC caf837b6569031faeac08d63d0bd93fa3c0462e3 ipc
python server.py
python wrong_environment.py PATH_TO_SECTION_1_05.md caf837b6569031faeac08d63d0bd93fa3c0462e3
```

The Chapter 19 and 21 manuscript blobs were independently verified as `4ca34078c5e53e82d7b0585e0205532ba7cead53` and `5945952f8167d6767689c7a8cf6495eb5e05f2a6`. [Full instrument replay output](instrument.log). The separate [Chapter 19 native pipeline run](pipeline-native.log) passed all 12 existing tests at this pin, not new unique methods. The [instrument isolation replay](../f32-imported-handoff/check_period_limit.py) confirmed two instruments sharing dates, cutoff and a 10% return remained separate keys and mixed pairs were rejected by the exact Chapter 19 listing. SQLite key handling is supplemental design evidence; F32 is not closed.
