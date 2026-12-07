"""Synthetic regression tests for the PAMCS local verifier.

Run with: python -m unittest tools.test_pamcs_verify -v
Only synthetic keys and payloads are used. Never use a real PAMCS key here.
"""
import base64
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

TEST_KEY = b"K" * 32
TEST_NONCE = b"N" * 12
TEST_AAD = b"PAMCS-SYNTHETIC-TEST"


def make_wrapper(compressed, key=TEST_KEY, nonce=TEST_NONCE, aad=TEST_AAD):
    return {
        "format": verifier.EXPECTED_FORMAT,
        "version": 2,
        "compression": "zlib",
        "kdf": "none; raw 256-bit key supplied separately",
        "nonce_b64": base64.b64encode(nonce).decode("ascii"),
        "ciphertext_b64": base64.b64encode(
            AESGCM(key).encrypt(nonce, compressed, aad)
        ).decode("ascii"),
        "aad": aad.decode("utf-8"),
    }


class PamcsVerifierRegressionTests(unittest.TestCase):
    def run_with_text(self, wrapper_text, key_text=None):
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory) / "wrapper.json"
            snapshot.write_text(wrapper_text, encoding="utf-8")
            stdout, stderr = io.StringIO(), io.StringIO()
            with mock.patch.object(sys, "argv", ["pamcs_verify.py", str(snapshot)]):
                with mock.patch.object(verifier.getpass, "getpass", return_value=key_text) as get_key:
                    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                        try:
                            verifier.main()
                            code = 0
                        except SystemExit as exc:
                            code = exc.code
            created_files = sorted(p.name for p in Path(directory).iterdir())
            return code, stdout.getvalue(), stderr.getvalue(), get_key, created_files

    def run_with_wrapper(self, wrapper, key_text=None):
        return self.run_with_text(json.dumps(wrapper), key_text)

    def assert_invalid_root(self, raw):
        code, _, error, get_key, _ = self.run_with_text(raw)
        self.assertEqual(code, 1)
        self.assertIn("Snapshot wrapper JSON root must be an object.", error)
        self.assertNotIn("Traceback", error)
        get_key.assert_not_called()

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

    def test_oversized_wrapper_is_rejected_before_key_prompt(self):
        with mock.patch.object(verifier, "MAX_WRAPPER_BYTES", 128):
            code, _, error, get_key, _ = self.run_with_text(" " * 129)
        self.assertEqual(code, 1)
        self.assertIn("Snapshot wrapper exceeds the 16 MiB input safety limit.", error)
        get_key.assert_not_called()

    def test_malformed_json_has_generic_error(self):
        code, _, error, get_key, _ = self.run_with_text('{"private":"DO_NOT_ECHO"')
        self.assertEqual(code, 1)
        self.assertIn("Could not read or parse the snapshot wrapper.", error)
        self.assertNotIn("DO_NOT_ECHO", error)
        get_key.assert_not_called()

    def test_valid_synthetic_snapshot_passes_without_plaintext_file(self):
        marker = "SYNTHETIC_ARCHIVE_CANARY"
        compressed = zlib.compress(json.dumps({"project": marker}).encode("utf-8"))
        code, output, error, _, directory = self.run_with_wrapper(
            make_wrapper(compressed), TEST_KEY.hex()
        )
        self.assertEqual(code, 0, error)
        self.assertIn("AES-256-GCM authentication passed", output)
        self.assertIn("zlib decompression passed", output)
        self.assertIn("UTF-8 and JSON validation passed", output)
        self.assertIn("Archive content summary: disabled", output)
        self.assertNotIn(marker, output + error)
        self.assertEqual(directory, ["wrapper.json"])

    def test_incorrect_key_is_rejected(self):
        compressed = zlib.compress(b'{"ok":true}')
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(compressed), (b"X" * 32).hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("AES-GCM authentication failed.", error)

    def test_malformed_key_is_rejected(self):
        compressed = zlib.compress(b'{"ok":true}')
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(compressed), "not-hex"
        )
        self.assertEqual(code, 1)
        self.assertIn("64 hexadecimal characters", error)

    def test_wrong_key_length_is_rejected(self):
        compressed = zlib.compress(b'{"ok":true}')
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(compressed), (b"X" * 31).hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("exactly 32 bytes", error)

    def test_invalid_nonce_length_is_rejected_before_key_prompt(self):
        wrapper = make_wrapper(zlib.compress(b'{"ok":true}'), nonce=b"12345678")
        code, _, error, get_key, _ = self.run_with_wrapper(wrapper)
        self.assertEqual(code, 1)
        self.assertIn("nonce must be exactly 12 bytes", error)
        get_key.assert_not_called()

    def test_unsupported_format_is_rejected_before_key_prompt(self):
        wrapper = make_wrapper(zlib.compress(b'{"ok":true}'))
        wrapper["format"] = "UNSUPPORTED"
        code, _, error, get_key, _ = self.run_with_wrapper(wrapper)
        self.assertEqual(code, 1)
        self.assertIn("unsupported PAMCS format", error)
        get_key.assert_not_called()

    def test_invalid_base64_is_rejected_before_key_prompt(self):
        wrapper = make_wrapper(zlib.compress(b'{"ok":true}'))
        wrapper["ciphertext_b64"] = "%%%invalid%%%"
        code, _, error, get_key, _ = self.run_with_wrapper(wrapper)
        self.assertEqual(code, 1)
        self.assertIn("Invalid Base64 data", error)
        get_key.assert_not_called()

    def test_invalid_compressed_data_is_rejected(self):
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(b"not a zlib stream"), TEST_KEY.hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("zlib decompression failed", error)

    def test_invalid_utf8_json_is_rejected(self):
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(zlib.compress(b"\xffnot-json")), TEST_KEY.hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("not valid UTF-8 JSON", error)

    def test_decrypted_non_object_json_is_rejected(self):
        for payload in (b"[]", b'"scalar"', b"17", b"true", b"null"):
            with self.subTest(payload=payload):
                code, _, error, _, _ = self.run_with_wrapper(
                    make_wrapper(zlib.compress(payload)), TEST_KEY.hex()
                )
                self.assertEqual(code, 1)
                self.assertIn("Decrypted JSON root must be an object.", error)

    def test_payload_over_10_mib_is_rejected(self):
        oversized = zlib.compress(b"A" * (verifier.MAX_PLAINTEXT + 1))
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(oversized), TEST_KEY.hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("exceeds the 10 MiB safety limit", error)

    def test_trailing_compressed_data_is_rejected(self):
        compressed = zlib.compress(b'{"ok":true}') + b"TRAILING"
        code, _, error, _, _ = self.run_with_wrapper(
            make_wrapper(compressed), TEST_KEY.hex()
        )
        self.assertEqual(code, 1)
        self.assertIn("unexpected trailing data", error)

    def test_nested_sensitive_values_never_appear_in_output(self):
        payload = {
            "archive": "SYNTHETIC_ARCHIVE_CANARY",
            "projects": {"private_note": "NESTED_PRIVATE_CANARY"},
            "methodology": [{"email": "PRIVATE_EMAIL_CANARY"}],
            "working_preferences": {"local_path": "PRIVATE_PATH_CANARY"},
        }
        compressed = zlib.compress(json.dumps(payload).encode("utf-8"))
        code, output, error, _, directory = self.run_with_wrapper(
            make_wrapper(compressed), TEST_KEY.hex()
        )
        self.assertEqual(code, 0, error)
        for marker in (
            "SYNTHETIC_ARCHIVE_CANARY",
            "NESTED_PRIVATE_CANARY",
            "PRIVATE_EMAIL_CANARY",
            "PRIVATE_PATH_CANARY",
        ):
            self.assertNotIn(marker, output + error)
        self.assertIn("Archive content summary: disabled", output)
        self.assertEqual(directory, ["wrapper.json"])


if __name__ == "__main__":
    unittest.main()
