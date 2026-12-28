"""Verify a Moye Gallery checkout without executing Lua, extracting files or going online."""
# Copyright (c) 2026 louieshadow1
# SPDX-License-Identifier: LicenseRef-MITNC-1.0

import hashlib
import io
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TAG = "v0.3.0-preview"
RAW = f"https://raw.githubusercontent.com/louieshadow1/moye-community/{TAG}/"
IMPORT_DIR = "settings/simpleui/sui_presets/sui_presets_import/"
STUDY = "moye_sui_hs.lua"
THEMES = ("liubai", "cangshu", "rihe")
PRESETS = [f"gallery/moye_{key}_sui_hs.lua" for key in THEMES] + [STUDY]
ORIGINAL = "dist/Moye-Home-Preset-v0.2.0-preview-MITNC-1.0.zip"
GALLERY = f"dist/Moye-Gallery-{TAG}-MITNC-1.0.zip"
PINS = {
    ORIGINAL: "c8d21d74d396a30218151684cf674b508427e55cee92035a4b1e5a14ccc16f69",
    GALLERY: "75143f0f7f52c1510af95ec1f358c267f7f3429303c103e58f5a662ac2649d1d",
}


def digest(content):
    return hashlib.sha256(content).hexdigest()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def read_archive(files, path, presets, guide):
    check(digest(files[path]) == PINS[path], f"Unexpected archive: {path}")
    members = {Path(p).name: p for p in presets}
    members.update({"README.md": guide, "LICENSE": "LICENSE"})
    with zipfile.ZipFile(io.BytesIO(files[path])) as archive:
        check(sorted(archive.namelist()) == sorted(members), f"Unexpected ZIP members: {path}")
        result = {}
        for name, source in members.items():
            data = archive.read(name)
            check(data == files[source], f"Archive differs from {source}")
            if name.endswith(".lua"):
                result[name] = data
    return result


def check_docs(root, files):
    readme = (root / "README.md").read_text(encoding="utf-8")
    guide = files["gallery/README.md"].decode("utf-8")
    for name, doc in (("README.md", readme), ("gallery/README.md", guide)):
        paths = re.findall(r"`(settings/[^\n`]+)`", doc)
        check(paths and set(paths) == {IMPORT_DIR}, f"Incorrect import path: {name}")
        check(f"**{TAG}**" in doc, f"Missing {TAG} in {name}")
    links = re.findall(r"\]\(([^)]+)\)", readme)
    downloads = [url for url in links if url.startswith("https://raw.githubusercontent.com/")]
    expected = [RAW + path for path in [GALLERY, *PRESETS]]
    check(sorted(downloads) == sorted(expected), "Check tagged ZIP and Lua download links")
    for path in PRESETS:
        check(path in links, f"Missing source link: {path}")
    images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", readme)
    for key in (*THEMES, "moye-gallery"):
        image = f"docs/images/{key}.jpg"
        check(image in images and (root / image).read_bytes().startswith(b"\xff\xd8"),
              f"Missing JPEG preview: {image}")
    for link in links:
        path, _, anchor = link.partition("#")
        if path and not path.startswith("https://"):
            target = (root / path).resolve()
            check(target.is_relative_to(root.resolve()) and target.is_file(), f"Broken link: {link}")
            if path == "gallery/README.md" and anchor:
                headings = [line.lstrip("# ").lower() for line in guide.splitlines() if line.startswith("#")]
                check(anchor in headings, f"Broken guide link: {link}")
        elif not path:
            check(f'<a name="{anchor}">' in readme, f"Missing gallery anchor: {link}")
    for doc, path in ((readme, GALLERY), (files["GUIDE.md"].decode("utf-8"), STUDY)):
        hashes = re.findall(r"^[0-9a-f]{64}$", doc, re.MULTILINE)
        check(hashes == [digest(files[path])], f"Check documented hash for {path}")
    listed = re.findall(r"^([0-9a-f]{64})  (\S+)$", guide, re.MULTILINE)
    check(listed == [(digest(files[p]), Path(p).name) for p in PRESETS],
          "Incorrect per-file hashes in gallery guide")


def verify(root):
    """Verify both releases and return the four checked Lua members of the new ZIP."""
    paths = [STUDY, "GUIDE.md", "LICENSE", ORIGINAL, *PRESETS[:-1], "gallery/README.md", GALLERY]
    files = {p: (root / p).read_bytes() for p in paths}
    sums = "".join(f"{digest(data)}  {p}\n" for p, data in files.items())
    check((root / "SHA256SUMS").read_bytes() == sums.encode("ascii"), "SHA256SUMS mismatch")
    read_archive(files, ORIGINAL, [STUDY], "GUIDE.md")
    archive = read_archive(files, GALLERY, PRESETS, "gallery/README.md")
    for name, data in archive.items():
        notice = b"\n".join(line.removeprefix(b"--").removeprefix(b" ")
                            for line in data.splitlines()[1:] if line.startswith(b"--"))
        check(notice == files["LICENSE"].rstrip(b"\n"), f"Embedded license mismatch: {name}")
    check_docs(root, files)
    return archive


if __name__ == "__main__":
    try:
        verify(ROOT)
    except (OSError, ValueError, zipfile.BadZipFile) as error:
        raise SystemExit(f"FAIL: {error}") from None
    print("PASS: 2 archives, 4 presets, hashes, licenses, guides, links and preview files")
