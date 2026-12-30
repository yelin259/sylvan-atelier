#!/usr/bin/env python3
"""Compile Sylvan Atelier Obsidian theme (optionally embedding custom light/dark wallpapers)."""
import argparse
import base64
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SRC = os.path.join(ROOT, "src", "atelier-base.css")
DEFAULT_LIGHT_BG = os.path.join(ROOT, "assets", "atelier-light-bay.jpg")
DEFAULT_DARK_BG = os.path.join(ROOT, "assets", "atelier-dark-haibara.jpg")

MANIFEST = {
    "name": "Sylvan Atelier",
    "version": "1.3.0",
    "minAppVersion": "1.6.0",
    "author": "yelin259",
    "authorUrl": "https://github.com/yelin259",
}


def img_to_data_uri(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing background image: {path}")
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = "image/png" if ext == "png" else ("image/webp" if ext == "webp" else "image/jpeg")
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    return f'url("data:{mime};base64,{b64}")'


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Sylvan Atelier Obsidian theme.")
    parser.add_argument("--src", default=DEFAULT_SRC, help="Source CSS file")
    parser.add_argument("--light-bg", default=DEFAULT_LIGHT_BG, help="Light mode wallpaper path")
    parser.add_argument("--dark-bg", default=DEFAULT_DARK_BG, help="Dark mode wallpaper path")
    parser.add_argument(
        "--no-embed",
        action="store_true",
        help="Compile lightweight pure-CSS variant (~55 KB) using gradient backdrops instead of base64 wallpapers",
    )
    parser.add_argument(
        "--install",
        metavar="VAULT_PATH",
        default=os.environ.get("SYLVAN_OBSIDIAN_VAULT", ""),
        help="Optional path to an Obsidian vault root to also install compiled theme into .obsidian/themes/Sylvan Atelier/",
    )
    args = parser.parse_args()

    with open(args.src, "r", encoding="utf-8") as f:
        base_css = f.read()

    if base_css.count("{") != base_css.count("}"):
        print(
            f"ERROR: Brace mismatch: {{={base_css.count('{')} }}={base_css.count('}')}",
            file=sys.stderr,
        )
        return 1

    if args.no_embed:
        embedded = (
            "\n/* ---------------------------------------------------------------------------\n"
            "   99 Pure-CSS Gradient Backdrops (--no-embed lightweight build)\n"
            "   --------------------------------------------------------------------------- */\n"
            ".theme-light { --sa-bg-light-default: linear-gradient(145deg, #d7edf7 0%, #b8dce9 48%, #98c7de 100%); }\n"
            ".theme-dark { --sa-bg-dark-default: radial-gradient(ellipse at 60% 25%, #1d395c 0%, #0e1c30 62%, #08111e 100%); }\n"
        )
    else:
        light_uri = img_to_data_uri(args.light_bg)
        dark_uri = img_to_data_uri(args.dark_bg)
        embedded = (
            "\n/* ---------------------------------------------------------------------------\n"
            "   99 Embedded Default Wallpapers (safe from Electron file:// restrictions)\n"
            "   Run `python3 build.py --light-bg <path> --dark-bg <path>` to swap wallpapers\n"
            "   --------------------------------------------------------------------------- */\n"
            f".theme-light {{ --sa-bg-light-default: {light_uri}; }}\n"
            f".theme-dark {{ --sa-bg-dark-default: {dark_uri}; }}\n"
        )

    theme_path = os.path.join(ROOT, "theme.css")
    manifest_path = os.path.join(ROOT, "manifest.json")

    with open(theme_path, "w", encoding="utf-8") as f:
        f.write(base_css + embedded)

    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(MANIFEST, f, indent=2, ensure_ascii=False)
        f.write("\n")

    size_kb = os.path.getsize(theme_path) // 1024
    print(f"Built Sylvan Atelier -> {theme_path} ({size_kb} KB)")

    if args.install:
        target_dir = os.path.join(os.path.expanduser(args.install), ".obsidian", "themes", "Sylvan Atelier")
        os.makedirs(target_dir, exist_ok=True)
        shutil.copy2(theme_path, os.path.join(target_dir, "theme.css"))
        shutil.copy2(manifest_path, os.path.join(target_dir, "manifest.json"))
        print(f"Installed -> {target_dir}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
