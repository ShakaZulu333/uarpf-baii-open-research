"""Synthetic regression tests for the PAMCS local verifier.

Run with: python -m unittest tools.test_pamcs_verify
These tests use a synthetic key and payload only; no real PAMCS key or data.
"""
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
import zlib
from pathlib import Path
from unittest import mock

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MODULE_PATH = Path(__file__).with_name("pamcs_verify.py")
SPEC = importlib.util.spec_from_file_location("pamcs_verify", MODULE_PATH)
verifier = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(verifier)


class PamcsVerifierRegressionTests(unittest.TestCase):
    def run_with_wrapper(self, wrapper_text):
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory) / "wrapper.json"
            snapshot.write_text(wrapper_text, encoding="utf-8")
            stderr = io.StringIO()
            with mock.patch.object(sys, "argv", ["pamcs_verify.py", str(snapshot)]):
                with mock.patch.object(verifier.getpass, "getpass") as get_key:
                    with contextlib.redirect_stderr(stderr):
                        with self.assertRaises(SystemExit) as raised:
                            verifier.main()
            return raised.exception.code, stderr.getvalue(), get_key

    def test_rejects_array_wrapper_before_key_prompt(self):
        self.assert_invalid_root("[]")

    def test_rejects_string_wrapper_before_key_prompt(self):
        self.assert_invalid_root('"not-an-object"')

    def test_rejects_number_wrapper_before_key_prompt(self):
        self.assert_invalid_root("42")

    def test_rejects_boolean_wrapper_before_key_prompt(self):
        self.assert_invalid_root("true")

    def test_rejects_null_wrapper_before_key_prompt(self):
        self.assert_invalid_root("null")

    def assert_invalid_root(self, text):
        code, error, get_key = self.run_with_wrapper(text)
        self.assertEqual(code, 1)
        self.assertIn("Snapshot wrapper JSON root must be an object.", error)
        get_key.assert_not_called()
        self.assertNotIn("Traceback", error)

    def test_nested_sensitive_values_never_appear_in_output(self):
        key = b"K" * 32
        nonce = b"N" * 12
        aad = b"PAMCS-SYNTHETIC-TEST"
        payload = {
            "archive": "SYNTHETIC_ARCHIVE_CANARY",
            "projects": {"private_note": "NESTED_PRIVATE_CANARY"},
            "methodology": [{"email": "PRIVATE_EMAIL_CANARY"}],
            "working_preferences": {"local_path": "PRIVATE_PATH_CANARY"},
        }
        compressed = zlib.compress(json.dumps(payload).encode("utf-8"))
        wrapper = {
            "format": verifier.EXPECTED_FORMAT,
            "version": 2,
            "compression": "zlib",
            "kdf": "none; raw 256-bit key supplied separately",
            "nonce_b64": __import__("base64").b64encode(nonce).decode("ascii"),
            "ciphertext_b64": __import__("base64").b64encode(AESGCM(key).encrypt(nonce, compressed, aad)).decode("ascii"),
            "aad": aad.decode("utf-8"),
        }
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory) / "synthetic-wrapper.json"
            snapshot.write_text(json.dumps(wrapper), encoding="utf-8")
            stdout, stderr = io.StringIO(), io.StringIO()
            with mock.patch.object(sys, "argv", ["pamcs_verify.py", str(snapshot)]):
                with mock.patch.object(verifier.getpass, "getpass", return_value=key.hex()):
                    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                        verifier.main()
            output = stdout.getvalue() + stderr.getvalue()
            for canary in ("SYNTHETIC_ARCHIVE_CANARY", "NESTED_PRIVATE_CANARY",
                           "PRIVATE_EMAIL_CANARY", "PRIVATE_PATH_CANARY"):
                self.assertNotIn(canary, output)
            self.assertIn("AES-256-GCM authentication passed", output)
            self.assertIn("Archive content summary: disabled", output)
            self.assertEqual([p.name for p in Path(directory).iterdir()],
                             ["synthetic-wrapper.json"])


if __name__ == "__main__":
    unittest.main()
