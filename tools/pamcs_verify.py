#!/usr/bin/env python3
"""Locally verify and summarize a PAMCS AES-256-GCM + zlib snapshot.

No network access. The key is requested through getpass (not argv or shell history).
The script never writes plaintext and never modifies the input snapshot.
Requires: Python 3.10+ and the 'cryptography' package.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import json
import sys
import zlib
from pathlib import Path

MAX_PLAINTEXT = 10 * 1024 * 1024
EXPECTED_FORMAT = "PAMCS-AES-256-GCM+ZLIB"


def fail(message: str, code: int = 1) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)


def safe_summary(payload: dict) -> dict:
    # Deliberately excludes identity/contact fields, private paths, codewords,
    # key material, and the full raw archive.
    summary = {
        "archive": payload.get("archive"),
        "version": payload.get("version"),
        "created": payload.get("created"),
        "purpose": payload.get("purpose"),
        "guiding_principle": payload.get("guiding_principle"),
        "projects": payload.get("projects"),
        "methodology": payload.get("methodology"),
        "foundational_protocols": payload.get("foundational_protocols"),
        "working_preferences": payload.get("working_preferences"),
        "limitations": payload.get("limitations"),
    }
    return {k: v for k, v in summary.items() if v is not None}


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Authenticate, decompress, validate, and summarize a PAMCS snapshot."
    )
    parser.add_argument("snapshot", type=Path, help="Path to the encrypted PAMCS JSON file")
    args = parser.parse_args()

    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        fail("Python package 'cryptography' is missing. Do not enter the key; use an approved environment with this package.")

    try:
        wrapper = json.loads(args.snapshot.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Could not read/parse snapshot wrapper: {type(exc).__name__}: {exc}")

    if wrapper.get("format") != EXPECTED_FORMAT:
        fail("Unexpected or unsupported PAMCS format.")
    if wrapper.get("version") != 2 or wrapper.get("compression") != "zlib":
        fail("Unsupported payload version or compression setting.")
    if wrapper.get("kdf") != "none; raw 256-bit key supplied separately":
        fail("Unexpected key-derivation metadata; stop and review the format specification.")

    try:
        nonce = base64.b64decode(wrapper["nonce_b64"], validate=True)
        ciphertext = base64.b64decode(wrapper["ciphertext_b64"], validate=True)
        aad = wrapper["aad"].encode("utf-8")
    except Exception as exc:
        fail(f"Invalid base64 or metadata: {type(exc).__name__}: {exc}")

    if len(nonce) != 12:
        fail("AES-GCM nonce must be exactly 12 bytes for this archive format.")

    key_hex = getpass.getpass("PAMCS 256-bit key (hidden input): ").strip()
    try:
        key = bytes.fromhex(key_hex)
    except ValueError:
        fail("Key must be 64 hexadecimal characters.")
    if len(key) != 32:
        fail("Key must decode to exactly 32 bytes.")

    try:
        compressed = AESGCM(key).decrypt(nonce, ciphertext, aad)
    except Exception:
        fail("AES-GCM authentication failed. The key, nonce, AAD, or ciphertext may not match. No plaintext was accepted.")

    decompressor = zlib.decompressobj()
    try:
        plaintext = decompressor.decompress(compressed, MAX_PLAINTEXT + 1)
        if len(plaintext) > MAX_PLAINTEXT or decompressor.unconsumed_tail:
            fail("Decompressed payload exceeds the 10 MiB safety limit.")
        plaintext += decompressor.flush(MAX_PLAINTEXT + 1 - len(plaintext))
        if len(plaintext) > MAX_PLAINTEXT:
            fail("Decompressed payload exceeds the 10 MiB safety limit.")
        if not decompressor.eof or decompressor.unused_data:
            fail("Compressed stream is incomplete or contains unexpected trailing data.")
    except zlib.error as exc:
        fail(f"zlib decompression failed: {exc}")

    try:
        payload = json.loads(plaintext.decode("utf-8"))
    except Exception as exc:
        fail(f"Decrypted payload is not valid UTF-8 JSON: {type(exc).__name__}: {exc}")
    if not isinstance(payload, dict):
        fail("Decrypted JSON root must be an object.")

    print("\nSUCCESS: AES-256-GCM authentication passed.")
    print("SUCCESS: zlib decompression passed.")
    print("SUCCESS: UTF-8 and JSON validation passed.")
    print(f"Decompressed bytes: {len(plaintext)}")
    print(f"Top-level sections: {len(payload)}")
    print("\n--- LIMITED PROJECT-CONTEXT SUMMARY ---")
    print(json.dumps(safe_summary(payload), ensure_ascii=False, indent=2))
    print("\nReview this summary before sharing it with an AI assistant.")
    print("No plaintext file was written; no network or repository changes were made.")


if __name__ == "__main__":
    main()
