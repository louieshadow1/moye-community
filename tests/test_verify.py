"""Regression checks for the offline verifier. Only disposable copies are edited."""
# Copyright (c) 2026 louieshadow1
# SPDX-License-Identifier: LicenseRef-MITNC-1.0

import shutil
import tempfile
import unittest
from pathlib import Path

import verify


class ReleaseChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.root = Path(temp.name)
        for name in ("README.md", "GUIDE.md", "CONTRIBUTING.md", "LICENSE", "SHA256SUMS", verify.STUDY):
            shutil.copyfile(verify.ROOT / name, cls.root / name)
        for name in ("gallery", "dist", "docs"):
            shutil.copytree(verify.ROOT / name, cls.root / name)

        verify.verify(cls.root)

    def test_checked_archive(self):
        self.assertEqual(set(verify.verify(self.root)), {Path(p).name for p in verify.PRESETS})

    def must_reject(self, path, data):
        file = self.root / path
        original = file.read_bytes()
        self.assertNotEqual(original, data)
        try:
            file.write_bytes(data)
            with self.assertRaises(ValueError):
                verify.verify(self.root)
        finally:
            file.write_bytes(original)

    def test_readme_errors(self):
        readme = (self.root / "README.md").read_text(encoding="utf-8")
        for old, new in [
            (verify.TAG, "v8.8.8-preview"),
            (verify.IMPORT_DIR, "missing/"),
            (verify.RAW + verify.GALLERY, verify.RAW + "wrong.zip"),
            (verify.RAW + verify.PRESETS[0], verify.RAW + verify.PRESETS[1]),
            ("docs/images/rihe.jpg", "docs/images/liubai.jpg"),
            ("gallery/README.md#english", "gallery/README.md#missing"),
            ("(GUIDE.md)", "(missing.md)"),
            (verify.PINS[verify.GALLERY], "0" * 64),
        ]:
            with self.subTest(old=old):
                self.must_reject("README.md", readme.replace(old, new, 1).encode("utf-8"))

    def test_altered_files(self):
        for path in [*verify.PRESETS, *verify.PINS, "LICENSE", "SHA256SUMS", "gallery/README.md"]:
            with self.subTest(path=path):
                self.must_reject(path, (self.root / path).read_bytes() + b"\n")
