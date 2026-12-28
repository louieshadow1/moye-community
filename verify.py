"""Check a Moye release checkout without extracting files or running Lua."""
# Copyright (c) 2026 louieshadow1
# SPDX-License-Identifier: LicenseRef-MITNC-1.0

import hashlib
import io
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PRESET = "moye_sui_hs.lua"
ZIP = "dist/Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip"
MEMBERS = {PRESET: PRESET, "README.md": "GUIDE.md", "LICENSE": "LICENSE"}
RELEASE_SHA256 = "c8d21d74d396a30218151684cf674b508427e55cee92035a4b1e5a14ccc16f69"


def digest(content):
    return hashlib.sha256(content).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def verify(root):
    files = {path: (root / path).read_bytes() for path in (*MEMBERS.values(), ZIP)}
    sums = "".join(f"{digest(content)}  {path}\n" for path, content in files.items())
    check((root / "SHA256SUMS").read_bytes() == sums.encode("ascii"), "SHA256SUMS mismatch")
    check(digest(files[ZIP]) == RELEASE_SHA256, "Unexpected release archive")
    with zipfile.ZipFile(io.BytesIO(files[ZIP])) as archive:
        check(sorted(archive.namelist()) == sorted(MEMBERS), "Unexpected ZIP member list")
        for name, path in MEMBERS.items():
            check(archive.read(name) == files[path], f"Archive differs from {path}")

    for doc, item in (("README.md", ZIP), ("GUIDE.md", PRESET)):
        hashes = re.findall(rb"^[0-9a-f]{64}$", (root / doc).read_bytes(), re.MULTILINE)
        check(hashes == [digest(files[item]).encode("ascii")], f"Check digest in {doc}")

    notice = b"\n".join(line.removeprefix(b"--").removeprefix(b" ")
                        for line in files[PRESET].splitlines()[1:]
                        if line.startswith(b"--"))
    check(notice == files["LICENSE"].rstrip(b"\n"), "Embedded license mismatch")


if __name__ == "__main__":
    try:
        verify(ROOT)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        raise SystemExit(f"FAIL: {error}") from None
    print("PASS: release digest, file hashes, ZIP contents, guides and license")
