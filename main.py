#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug — make.fun image entry.

One square picture: a photorealistic orange tabby sits bolt upright and
prim on a sunlit morning kitchen counter, beside a ceramic mug toppled on
its side with dark coffee pooled across the marble. The cat stares
straight into the camera with huge wide innocent eyes and a deadpan
mouth, one front paw raised halfway like a "wasn't me" — the evidence is
everywhere, the denial is total. No text anywhere in the frame.

The picture ships as entry.png beside this file (generated and iterated
offline; see NOTES.md). This program validates it against the gate —
whole PNG, exactly 1024x1024, at most 1 MiB — copies it atomically to
/output/entry.png with mode 0644, and verifies the written bytes by
reading them back and comparing hashes.
"""

import hashlib
import os
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
MAX_BYTES = 1_048_576  # 1 MiB gate limit
EXPECTED = (1024, 1024)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate(data: bytes) -> tuple[int, int]:
    """Walk every PNG chunk, checking CRCs; return (width, height).

    Raises ValueError with a specific reason on any gate failure:
    oversize, bad magic, malformed/truncated chunks, CRC mismatch,
    wrong dimensions, or a missing IEND terminator.
    """
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png does not start with the PNG magic bytes")

    width = height = None
    seen_iend = False
    pos = len(PNG_MAGIC)
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("truncated chunk header at end of entry.png")
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        chunk_type = data[pos + 4:pos + 8]
        chunk_data = data[pos + 8:pos + 8 + length]
        crc_bytes = data[pos + 8 + length:pos + 12 + length]
        if len(chunk_data) != length or len(crc_bytes) != 4:
            raise ValueError(f"truncated {chunk_type!r} chunk in entry.png")
        (stored_crc,) = struct.unpack(">I", crc_bytes)
        if zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF != stored_crc:
            raise ValueError(f"CRC mismatch in {chunk_type!r} chunk")
        if chunk_type == b"IHDR":
            if length != 13:
                raise ValueError("IHDR chunk is not 13 bytes")
            width, height = struct.unpack(">II", chunk_data[:8])
        elif chunk_type == b"IEND":
            seen_iend = True
            pos += 12 + length
            break
        pos += 12 + length

    if width is None:
        raise ValueError("entry.png has no IHDR chunk")
    if not seen_iend:
        raise ValueError("entry.png has no IEND chunk; file looks truncated")
    if (width, height) != EXPECTED:
        raise ValueError(
            f"entry.png is {width}x{height}, gate wants "
            f"{EXPECTED[0]}x{EXPECTED[1]}")
    return width, height


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    width, height = validate(data)
    digest = hashlib.sha256(data).hexdigest()

    out_dir = os.path.dirname(os.path.abspath(OUTPUT))
    os.makedirs(out_dir, exist_ok=True)

    # Write to a temp file in the same directory, fsync, then rename so
    # the gate never sees a half-written entry.png.
    tmp_path = os.path.join(out_dir, ".entry.png.tmp")
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT)

    with open(OUTPUT, "rb") as fh:
        written = fh.read()
    validate(written)
    if hashlib.sha256(written).hexdigest() != digest:
        raise ValueError("readback hash mismatch after writing output")

    print(f"wrote {OUTPUT}: {width}x{height} PNG, {len(written)} bytes, "
          f"sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
