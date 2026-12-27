"""Candidate: framed blake2b digest. Same contract as vendored api.py, one-shot hashing."""

import hashlib

MAGIC = b"B2B1"
MAX_PAYLOAD = 1048576


def parse(frame):
    """Return the payload. TypeError on a non-bytes frame, ValueError('bad frame') otherwise."""
    if type(frame) is bytes:
        data = frame
    elif isinstance(frame, (bytes, bytearray)):
        data = bytes(frame)
    else:
        raise TypeError("frame must be bytes")
    if len(data) < 8 or not data.startswith(MAGIC):
        raise ValueError("bad frame")
    size = int.from_bytes(data[4:8], "big")
    if size > MAX_PAYLOAD or len(data) != 8 + size:
        raise ValueError("bad frame")
    return data[8:]


def digest(frame):
    """One blake2b update over the whole payload instead of one update per byte."""
    if type(frame) is bytes:
        data = frame
    elif isinstance(frame, (bytes, bytearray)):
        data = bytes(frame)
    else:
        raise TypeError("frame must be bytes")
    if len(data) < 8 or not data.startswith(MAGIC):
        raise ValueError("bad frame")
    size = int.from_bytes(data[4:8], "big")
    if size > MAX_PAYLOAD or len(data) != 8 + size:
        raise ValueError("bad frame")
    return hashlib.blake2b(memoryview(data)[8:]).digest()
