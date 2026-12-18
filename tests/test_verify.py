import struct
import tempfile
import unittest
import zlib
from pathlib import Path

from tools.verify import verify_png


def chunk(kind, data):
    payload = kind + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload))


def png(compressed):
    header = struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", compressed) + chunk(b"IEND", b""))


class PngVerificationTests(unittest.TestCase):
    def test_decoding_and_checksum(self):
        valid = png(zlib.compress(b"\x00\xff\x00\x00"))
        bad_crc = bytearray(valid)
        bad_crc[45] ^= 1  # IDAT data, with its original checksum
        cases = {
            "valid": (valid, True),
            "invalid deflate": (png(b"invalid compressed data"), False),
            "empty scanlines": (png(zlib.compress(b"")), False),
            "bad checksum": (bytes(bad_crc), False),
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.png"
            for name, (data, expected) in cases.items():
                with self.subTest(name=name):
                    path.write_bytes(data)
                    self.assertEqual(verify_png(path) is None, expected)


if __name__ == "__main__":
    unittest.main()
