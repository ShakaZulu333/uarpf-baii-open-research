#!/usr/bin/env python3
"""Locally verify a PAMCS AES-256-GCM + zlib snapshot without displaying archive content.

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
MAX_WRAPPER_BYTES = 16 * 1024 * 1024
EXPECTED_FORMAT = "PAMCS-AES-256-GCM+ZLIB"


def fail(message: str, code: int = 1) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(code)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Authenticate, decompress, and validate a PAMCS snapshot without displaying archive content."
    )
    parser.add_argument("snapshot", type=Path, help="Path to the encrypted PAMCS JSON file")
    args = parser.parse_args()

    try:
        with args.snapshot.open("rb") as snapshot_file:
            wrapper_bytes = snapshot_file.read(MAX_WRAPPER_BYTES + 1)
        if len(wrapper_bytes) > MAX_WRAPPER_BYTES:
            fail("Snapshot wrapper exceeds the 16 MiB input safety limit.")
        wrapper = json.loads(wrapper_bytes.decode("utf-8"))
    except Exception:
        fail("Could not read or parse the snapshot wrapper.")

    if not isinstance(wrapper, dict):
        fail("Snapshot wrapper JSON root must be an object.")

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
    except Exception:
        fail("Invalid Base64 data or required snapshot metadata.")

    if len(nonce) != 12:
        fail("AES-GCM nonce must be exactly 12 bytes for this archive format.")

    try:
        from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    except ImportError:
        fail("Python package 'cryptography' is missing. Do not enter the key; use an approved environment with this package.")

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
    except zlib.error:
        fail("zlib decompression failed; no plaintext was accepted.")

    try:
        payload = json.loads(plaintext.decode("utf-8"))
    except Exception:
        fail("Decrypted payload is not valid UTF-8 JSON.")
    if not isinstance(payload, dict):
        fail("Decrypted JSON root must be an object.")

    print("\nSUCCESS: AES-256-GCM authentication passed.")
    print("SUCCESS: zlib decompression passed.")
    print("SUCCESS: UTF-8 and JSON validation passed.")
    print(f"Decompressed bytes: {len(plaintext)}")
    print("Archive content summary: disabled to prevent accidental disclosure.")
    print("No plaintext file was written; no network or repository changes were made.")


if __name__ == "__main__":
    main()
