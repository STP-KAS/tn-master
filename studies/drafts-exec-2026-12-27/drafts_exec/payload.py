"""38-byte classroom payload. Bulk bytes stay off chain.

Layout: 4 byte magic, 1 byte version, 1 byte kind, 32 byte SHA-256.
The hash is of an off-chain document. The document is not in the payload.
"""

from __future__ import annotations

import hashlib

MAGIC = b"KDES"
VERSION = 1
KIND_COMMITMENT = 1
KIND_NAME_ANCHOR = 2
KIND_HUNT = 3
KIND_PAYMENT_INTENT = 4
KINDS = {
    KIND_COMMITMENT: "commitment",
    KIND_NAME_ANCHOR: "name_anchor",
    KIND_HUNT: "hunt",
    KIND_PAYMENT_INTENT: "payment_intent",
}
PAYLOAD_LEN = 38


def document_hash(document: bytes) -> bytes:
    return hashlib.sha256(document).digest()


def build_payload(kind: int, document: bytes) -> bytes:
    if kind not in KINDS:
        raise ValueError("kind")
    digest = document_hash(document)
    payload = MAGIC + bytes((VERSION, kind)) + digest
    if len(payload) != PAYLOAD_LEN:
        raise RuntimeError("payload length drifted")
    return payload


def parse_payload(payload: bytes) -> dict:
    if len(payload) != PAYLOAD_LEN:
        raise ValueError("length")
    if payload[:4] != MAGIC:
        raise ValueError("magic")
    version = payload[4]
    kind = payload[5]
    if version != VERSION:
        raise ValueError("version")
    if kind not in KINDS:
        raise ValueError("kind")
    return {
        "version": version,
        "kind": kind,
        "kind_name": KINDS[kind],
        "digest": payload[6:],
    }


def matches(payload: bytes, document: bytes) -> bool:
    parsed = parse_payload(payload)
    return parsed["digest"] == document_hash(document)
