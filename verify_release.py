"""Offline integrity check. No account, installer, dependency or device access."""
import csv
import hashlib
import io
from collections import Counter
from pathlib import Path, PurePosixPath
import struct
import zipfile

p = Path(__file__).parent
for line in (p / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines():
    digest, name = line.split(maxsplit=1)
    assert hashlib.sha256((p / name).read_bytes()).hexdigest() == digest, name

face = (p / "Wisp_9Pro_AOD.face").read_bytes()
assert len(face) == 258_897
assert face[:4] == bytes.fromhex("5aa53412")
assert face[0x68:0x68 + 60].split(b"\0", 1)[0] == b"Wisp"
assert (p / "Wisp_Pixel_SC.ttf").read_bytes()[:4] == bytes.fromhex("00010000")

with zipfile.ZipFile(p / "Wisp_Font.zip") as z:
    assert z.testzip() is None
    for name in ("Wisp_Pixel_SC.ttf", "OFL.txt"):
        assert z.read(name) == (p / name).read_bytes(), name

with zipfile.ZipFile(p / "Wisp_Icons.zip") as z:
    assert z.testzip() is None
    paths = [PurePosixPath(f) for f in z.namelist() if f.endswith(".png")]
    assert len(paths) == 77 and len({f.name for f in paths}) == 77
    assert Counter(f.parts[0] for f in paths) == dict(desktop=25, control=10, settings=14, system=28)
    for f in paths:
        b = z.read(str(f))
        assert b[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
        w, h = struct.unpack(">II", b[16:24])
        assert b[24:26] == b"\x08\x06", f
        allowed = {"desktop": {(100, 100)}, "control": {(64, 64), (48, 48)},
                   "settings": {(64, 64)}, "system": {(48, 48), (64, 56)}}
        assert (w, h) in allowed[f.parts[0]], (f, w, h)
print("OK: face header and display name, checksums, TTF + OFL, 77 unique PNGs and group sizes.")
