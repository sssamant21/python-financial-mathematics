# Outstanding platform and environment checks

Platform acceptance remains open. The [2026-12-21 retry evidence](../chapter-01-environment-retry-2026-12-21/README.md) records partial Linux progress; no completion percentage is asserted.

| ID | Platform/workflow | Required evidence to close |
|---|---|---|
| ENV-01 | Windows launcher and venv | Actual py version/pip/create output and sys.executable from created environment |
| ENV-02 | Windows PowerShell and CMD activation | Both shells resolve the venv interpreter; direct python.exe works without activation; managed policy honored |
| ENV-03 | macOS bash/zsh | Actual environment creation, activation/direct execution and import outputs |
| ENV-04 | Notebook kernel | Successful real kernel startup, sys.executable matches selected venv; exact financial and NumPy cells executed, output retained |
| ENV-05 | JupyterLab server/UI — local authenticated HTTP verified, browser/kernel pending | Authenticated local server starts; browser opens notebook; cell execution and kernel selection verified; server cleanly stopped; credentials excluded from evidence |
| ENV-06 | Wrong interpreter/package troubleshooting — scoped Linux pass, other platforms unverified | Controlled import mismatch reproduced; interpreter/pip identified; repair verified in disposable environments |
| ENV-07 | Wrong notebook kernel troubleshooting | Controlled wrong kernel identified through sys.executable and corrected; outputs retained |
| ENV-08 | Recreate on supported platforms | Requirements/profile applied on each claimed OS/runtime; package check and smoke evidence retained; OS-specific dependency differences documented |

Linux setup and same-runtime recreation evidence do not close Windows/macOS or browser validation. Preserve the initial kernel failure when adding the successful follow-up.
