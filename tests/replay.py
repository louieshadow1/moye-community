"""Offline integration check. See CONTRIBUTING.md for sources and dependencies."""
# Copyright (c) 2026 louieshadow1
# SPDX-License-Identifier: LicenseRef-MITNC-1.0

import argparse
import hashlib
import sys
from pathlib import Path

from lupa.luajit21 import LuaRuntime

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from verify import verify

SETTINGS = "3483f15c8f3ec6a4e2a3a6196683f6446a91c5782acf6be375298a934ed91b8c"
SHARED = {
    "infra/sui_bento": "cdb04b57fba914989682173b120d26a682b6981cd96945843af8ba0640d29891",
    "infra/sui_layout": "27e44bce4a8624b8f925bc26289859b6bb9e0fcecffa32a0a8bac5418d633eae",
}
VERSIONS = {
    "3.2.0": {
        "infra/sui_config": "50077b106e6fabeae2a47924517a9b2cab2035b0d5976769d09c2224bd596ad3",
        "features/sui_presets": "c20cbb22e4e5d0841edd23a8943080965040aaaa285df52f106d95e2f56921f8",
    },
    "3.2.1": {
        "infra/sui_config": "9fade985fb7350e4529f28909ca06783a0f52a79dd844c20e30c65c0baa0465d",
        "features/sui_presets": "ec134e100abc4a34b22bb4f2d616854e84a908a765d2637ad02e5f4e0009730f",
    },
}


def checked(path, expected):
    data = path.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"Unexpected source: {path}")
    return data.decode("utf-8")


def replay(folder):
    # Run only the archive bytes that passed the release checks.
    files = {name: data.decode("utf-8") for name, data in verify(ROOT).items()}
    settings = checked(folder / "luasettings-v2026.07.1.lua", SETTINGS)
    harness = (HERE / "replay.lua").read_text(encoding="utf-8")
    for tag, hashes in VERSIONS.items():
        modules = {"luasettings": settings}
        for name, expected in (SHARED | hashes).items():
            modules[name] = checked(folder / tag / f"{name}.lua", expected)
        for legacy in (False, True):
            lua = LuaRuntime(unpack_returned_tuples=True)
            lua.execute(harness, lua.table_from(files), lua.table_from(modules), legacy)
            print(f"PASS SimpleUI {tag}, legacy widths={legacy}: "
                  "4 presets, 16 ordered pairs, restore after each pair")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local upstream input directory")
    replay(parser.parse_args().folder)
