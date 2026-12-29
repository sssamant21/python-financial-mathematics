"""Run against the trusted Book 1 checkout. Also exercise fallbacks without NumPy flags."""

import sys
import types
from contextlib import nullcontext
from pathlib import Path
from unittest import TestResult, defaultTestLoader
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path("qa/book1-audit").resolve()))
import audit

for mode in ("default", "ignore"):
    total = 0
    for i in (1, 5, 6, 7, 9, 10, 14):
        f = next(Path("chapter-06").glob(f"6.{i:02}-*.md"))
        s = f.read_text()
        files = audit.files_for(6, i, False, s, audit.blocks(s))
        for name, source in files.items():
            mod = types.ModuleType(name[:-3])
            sys.modules[name[:-3]] = mod
            exec(compile(source, name, "exec"), mod.__dict__)
        result = TestResult()
        suite = defaultTestLoader.loadTestsFromModule(sys.modules["test_section"])
        with np.errstate(all=mode) if mode == "ignore" else nullcontext():
            with (
                patch.object(np, "errstate", lambda **kwargs: nullcontext())
                if mode == "ignore"
                else nullcontext()
            ):
                suite.run(result)
        if not result.wasSuccessful() or result.testsRun != 8:
            raise RuntimeError(i, result.errors, result.failures)
        total += result.testsRun
    print(sys.version.split()[0], np.__version__, mode, total, "passed")
