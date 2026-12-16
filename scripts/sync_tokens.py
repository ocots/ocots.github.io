#!/usr/bin/env python3
"""Copy the design tokens of ocots-style into the VitePress theme of this site.

Usage: python3 scripts/sync_tokens.py [path/to/ocots-style]
       (default: ~/Courses/ocourses/ocots-style, otherwise a temporary clone of
       github.com/ocots/ocots-style)

Runs `ocots-style build`, which writes vitepress/ocots-tokens.css (the variables of VitePress
from the roles of the tokens, and every token as --ocots-*, light and dark), and copies it to
docs/.vitepress/theme/ocots-tokens.css. The mapping lives in ocots-style, shared with the
documentations of code.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs/.vitepress/theme/ocots-tokens.css"


def root() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).expanduser()
    p = Path("~/Courses/ocourses/ocots-style").expanduser()
    if p.exists():
        return p
    d = Path(tempfile.mkdtemp()) / "ocots-style"
    subprocess.run(["git", "clone", "-q", "https://github.com/ocots/ocots-style", str(d)], check=True)
    return d


def main():
    r = root()
    subprocess.run([str(r / "bin/ocots-style"), "build"], check=True, cwd=r)
    shutil.copyfile(r / "vitepress/ocots-tokens.css", OUT)
    print("written:", OUT)


if __name__ == "__main__":
    main()
