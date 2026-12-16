#!/usr/bin/env python3
"""Génère docs/.vitepress/theme/ocots-tokens.css depuis les design tokens de ocots-style.

Usage : python3 scripts/sync_tokens.py [chemin/vers/ocots-style]   (défaut : ~/Administrative/ocots-style,
        sinon clone temporaire de github.com/ocots/ocots-style)
Lance `ocots-style build`, lit les maps Sass résolues (_tokens.scss) et les traduit en variables VitePress.
"""
import re
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs/.vitepress/theme/ocots-tokens.css"

MAP = {  # variable VitePress -> rôle ocots
    "--vp-c-bg": "bg", "--vp-c-bg-alt": "bg-alt", "--vp-c-bg-soft": "bg-soft", "--vp-c-bg-elv": "bg-elv",
    "--vp-c-text-1": "text-1", "--vp-c-text-2": "text-2", "--vp-c-text-3": "text-3",
    "--vp-c-divider": "divider", "--vp-c-border": "border", "--vp-c-gutter": "divider",
    "--vp-c-brand-1": "brand", "--vp-c-brand-2": "brand-hover", "--vp-c-brand-3": "brand", "--vp-c-brand-soft": "brand-soft",
    "--vp-c-default-3": "neutral", "--vp-c-default-soft": "neutral-soft",
    "--vp-c-tip-1": "brand", "--vp-c-tip-soft": "brand-soft",
    "--vp-c-note-1": "brand", "--vp-c-note-soft": "brand-soft",
    "--vp-c-info-soft": "neutral-soft",
    "--vp-c-success-1": "definition", "--vp-c-success-soft": "definition-soft",
    "--vp-c-warning-1": "review", "--vp-c-warning-soft": "review-soft",
    "--vp-c-important-1": "lean", "--vp-c-important-soft": "lean-soft",
}


def root() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).expanduser()
    p = Path("~/Administrative/ocots-style").expanduser()
    if p.exists():
        return p
    d = Path(tempfile.mkdtemp()) / "ocots-style"
    subprocess.run(["git", "clone", "-q", "https://github.com/ocots/ocots-style", str(d)], check=True)
    return d


def maps(scss: str) -> dict[str, dict[str, str]]:
    out = {}
    for name, body in re.findall(r"\$ocots-(light|dark): \((.*?)\n\);", scss, re.S):
        out[name] = dict(re.findall(r"^\s+([\w-]+): (.+?),$", body, re.M))
    return out


def main():
    r = root()
    subprocess.run([str(r / "bin/ocots-style"), "build"], check=True, cwd=r)
    m = maps((r / "quarto/_tokens.scss").read_text())
    fonts = tomllib.load(open(r / "tokens.toml", "rb"))["fonts"]
    css = ["/* Généré par scripts/sync_tokens.py depuis ocots-style : ne pas éditer. */",
           f"@import url('{fonts['base-url']}');", ""]
    for sel, theme in ((":root", "light"), (".dark", "dark")):
        css.append(f"{sel} {{")
        css += [f"  {v}: {m[theme][k]};" for v, k in MAP.items()]
        if theme == "light":
            css += [f"  --vp-font-family-base: {fonts['base']};", f"  --vp-font-family-mono: {fonts['mono']};"]
        css += ["}", ""]
    OUT.write_text("\n".join(css))
    print("écrit :", OUT)


if __name__ == "__main__":
    main()
