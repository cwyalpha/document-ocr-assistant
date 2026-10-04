#!/usr/bin/env python3
"""Bundle the non-glibc ELF dependency closure needed by portable Linux builds."""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
from collections import deque
from pathlib import Path


CORE_SYSTEM_LIBRARIES = {
    "ld-linux-x86-64.so.2",
    "libc.so.6",
    "libdl.so.2",
    "libgcc_s.so.1",
    "libm.so.6",
    "libpthread.so.0",
    "libresolv.so.2",
    "librt.so.1",
    "libstdc++.so.6",
    "libutil.so.1",
}
DEPENDENCY_PATTERN = re.compile(r"(?:=>\s*)?(/[^\s(]+)")


def is_elf(path: Path) -> bool:
    if not path.is_file():
        return False
    try:
        with path.open("rb") as stream:
            return stream.read(4) == b"\x7fELF"
    except OSError:
        return False


def dependencies(path: Path, library_path: str) -> tuple[set[Path], set[str]]:
    environment = os.environ.copy()
    environment["LD_LIBRARY_PATH"] = library_path
    completed = subprocess.run(
        ["ldd", str(path)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        check=False,
        env=environment,
    )
    resolved: set[Path] = set()
    missing: set[str] = set()
    for line in completed.stdout.splitlines():
        if "=> not found" in line:
            missing.add(line.split("=>", 1)[0].strip())
            continue
        match = DEPENDENCY_PATTERN.search(line)
        if match:
            candidate = Path(match.group(1))
            if candidate.is_file():
                resolved.add(candidate)
    return resolved, missing


def bundle(package_root: Path) -> int:
    package_root = package_root.resolve()
    internal = package_root / "_internal"
    libreoffice_program = package_root / "bin" / "libreoffice" / "program"
    roots = [
        internal / "cv2" / "cv2.abi3.so",
        internal / "PySide6" / "Qt" / "plugins" / "platforms" / "libqxcb.so",
        internal / "PySide6" / "Qt" / "plugins" / "platforms" / "libqoffscreen.so",
        libreoffice_program / "oosplash",
        libreoffice_program / "soffice.bin",
    ]
    absent = [str(path) for path in roots if not path.is_file()]
    if absent:
        raise FileNotFoundError("Missing runtime roots: " + ", ".join(absent))

    library_path = os.pathsep.join((str(internal), str(libreoffice_program)))
    queue = deque(roots)
    visited: set[Path] = set()
    copied: set[str] = set()
    unresolved: set[str] = set()
    while queue:
        binary = queue.popleft()
        key = binary.resolve()
        if key in visited or not is_elf(binary):
            continue
        visited.add(key)
        found, missing = dependencies(binary, library_path)
        unresolved.update(missing)
        for source in found:
            if source.name in CORE_SYSTEM_LIBRARIES:
                continue
            try:
                source.resolve().relative_to(package_root)
            except ValueError:
                target = internal / source.name
                if not target.exists():
                    shutil.copy2(source.resolve(), target)
                    copied.add(source.name)
                queue.append(target)
            else:
                queue.append(source)

    if unresolved:
        raise RuntimeError(
            "Unresolved Linux runtime libraries: " + ", ".join(sorted(unresolved))
        )
    print(
        f"[runtime] bundled {len(copied)} Linux libraries; "
        f"scanned {len(visited)} ELF files"
    )
    return len(copied)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package_root", type=Path)
    args = parser.parse_args()
    bundle(args.package_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
