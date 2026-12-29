"""Reference checks for manifest behavior."""

import subprocess
import sys
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from section_20_07 import input_digest, make_manifest, write_manifest


class EvidenceChecks(unittest.TestCase):
    def test_known_hash(self) -> None:
        self.assertEqual(
            input_digest(b"abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_bytes_required(self) -> None:
        with self.assertRaises(TypeError):
            input_digest("abc")

    def test_hash_changes(self) -> None:
        self.assertNotEqual(input_digest(b"a"), input_digest(b"b"))

    def test_empty_hash(self) -> None:
        self.assertEqual(input_digest(b""), hashlib.sha256(b"").hexdigest())

    def test_pending_execution(self) -> None:
        self.assertEqual(make_manifest(b"x")["execution_status"], "not run")

    def test_pending_review(self) -> None:
        self.assertEqual(make_manifest(b"x")["review_status"], "pending")

    def test_pending_approval(self) -> None:
        self.assertEqual(make_manifest(b"x")["approval_status"], "pending")

    def test_no_result_claim(self) -> None:
        self.assertIsNone(make_manifest(b"x")["actual_result"])

    def test_no_commit_claim(self) -> None:
        self.assertIsNone(make_manifest(b"x")["source_commit"])

    def test_expected_value(self) -> None:
        sample = make_manifest(b'{"amount":100,"rate":0,"years":2}')
        self.assertEqual(sample["expected_result"], 100)
        self.assertEqual(sample["tolerance"], 0)
        self.assertEqual(sample["comparison_status"], "not evaluated")
        self.assertIsNone(make_manifest(b"x")["expected_result"])
        self.assertIsNone(sample["started_utc"])
        self.assertIsNone(sample["duration_ns"])

    def test_json_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "evidence.json"
            write_manifest(p, b"sample")
            self.assertEqual(
                json.loads(p.read_text(encoding="utf-8"))["input_sha256"],
                input_digest(b"sample"),
            )

    def test_no_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "evidence.json"
            p.write_text("existing", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                write_manifest(p, b"sample")
            self.assertEqual(p.read_text(encoding="utf-8"), "existing")

    def test_worker_contract(self) -> None:
        source = Path(__file__).with_name("section_20_07.py")
        good = b'{"amount":100,"rate":0,"years":2}'
        for data in (
            good.ljust(4096),
            good.ljust(4097),
            b"{}",
            b"[]",
            b"invalid",
            b'{"amount":1,"amount":2,"rate":0,"years":2}',
            b'{"amount":1,"rate":1e-400,"years":2}',
            b'{"amount":1,"rate":0,"years":-1e-400}',
            b'{"amount":1e-400,"rate":0,"years":2}',
            b'{"amount":true,"rate":0,"years":2}',
            b'{"amount":NaN,"rate":0,"years":2}',
            b'{"amount":1e400,"rate":0,"years":2}',
        ):
            with self.subTest(data=data[:60], size=len(data)):
                result = subprocess.run(
                    [sys.executable, "-I", "-B", str(source), "--worker"],
                    input=data,
                    capture_output=True,
                    timeout=5,
                )
                if data == good.ljust(4096):
                    self.assertEqual(result.returncode, 0)
                    self.assertEqual(
                        json.loads(result.stdout), {"present_value": 100.0}
                    )
                else:
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, b"")
                    self.assertEqual(result.stderr, b"invalid zero-rate scenario\n")


if __name__ == "__main__":
    unittest.main()
