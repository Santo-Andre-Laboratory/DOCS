#!/usr/bin/env python3
"""JCS (RFC 8785) canonicalization + SHA-256 hashing for LogLine Acts."""

import hashlib
import json
import sys
from collections import OrderedDict


def jcs_canonicalize(obj):
    """Produce JCS-canonicalized JSON bytes (RFC 8785)."""
    if obj is None:
        return b"null"
    if isinstance(obj, bool):
        return b"true" if obj else b"false"
    if isinstance(obj, int):
        return str(obj).encode("utf-8")
    if isinstance(obj, float):
        if obj == int(obj) and abs(obj) < 2**53:
            return str(int(obj)).encode("utf-8")
        return json.dumps(obj).encode("utf-8")
    if isinstance(obj, str):
        return json.dumps(obj, ensure_ascii=False).encode("utf-8")
    if isinstance(obj, list):
        parts = [jcs_canonicalize(item) for item in obj]
        return b"[" + b",".join(parts) + b"]"
    if isinstance(obj, dict):
        sorted_keys = sorted(obj.keys())
        parts = []
        for k in sorted_keys:
            key_bytes = json.dumps(k, ensure_ascii=False).encode("utf-8")
            val_bytes = jcs_canonicalize(obj[k])
            parts.append(key_bytes + b":" + val_bytes)
        return b"{" + b",".join(parts) + b"}"
    raise TypeError(f"Cannot canonicalize {type(obj)}")


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


TUPLE_SLOTS = ["who", "did", "this", "when", "confirmed_by",
               "if_ok", "if_doubt", "if_not", "status"]
META_KEYS = {"id", "hashes", "receipt_version", "json_canonicalization"}


def compute_hashes(act: dict) -> dict:
    """Compute tuple_hash and content_hash for a LogLine act."""
    tuple_obj = {k: act.get(k, "") for k in TUPLE_SLOTS}
    tuple_canon = jcs_canonicalize(tuple_obj)
    tuple_hash = sha256_hex(tuple_canon)

    content_obj = {k: v for k, v in act.items()
                   if k not in META_KEYS}
    content_canon = jcs_canonicalize(content_obj)
    content_hash = sha256_hex(content_canon)

    return {
        "tuple_hash": tuple_hash,
        "content_hash": content_hash,
        "tuple_canon_bytes": tuple_canon,
        "content_canon_bytes": content_canon,
    }


def build_act(slots: dict, aux_fields: dict) -> dict:
    """Build a complete LogLine Act with proper hashes."""
    act = {}
    for k in TUPLE_SLOTS:
        act[k] = slots.get(k, "")
    for k, v in sorted(aux_fields.items()):
        act[k] = v

    hashes = compute_hashes(act)
    act["receipt_version"] = "logline.receipt.v0"
    act["json_canonicalization"] = "jcs-rfc8785"
    act["hashes"] = {
        "algorithm": "sha256",
        "tuple_hash": hashes["tuple_hash"],
        "content_hash": hashes["content_hash"],
    }
    act["id"] = hashes["content_hash"]
    return act, hashes


if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1]) as f:
            act = json.load(f)
        hashes = compute_hashes(act)
        print(json.dumps({
            "tuple_hash": hashes["tuple_hash"],
            "content_hash": hashes["content_hash"],
        }, indent=2))
    else:
        print("Usage: jcs_hash.py <act.json>")
