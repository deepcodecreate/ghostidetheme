#!/usr/bin/env python3
import os
import json
from urllib.parse import quote

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
THEME_JSON = os.path.join(BASE_DIR, "theme.json")

REPO_OWNER = "deepcodecreate"
REPO_NAME = "ghostidetheme"
REPO_BRANCH = "main"
PATH_PREFIX = "themes/"

ICON_NAME = "icon.png"

WALLPAPER_NAMES = [
    "wallpaper.png",
    "wallpaper.jpg",
    "backgeound.png",
    "background.png",
    "backgeound.jpg",
]


def find_icon(folder_path):
    if os.path.isfile(os.path.join(folder_path, ICON_NAME)):
        return ICON_NAME
    return ""


def find_wallpaper(folder_path):
    for name in WALLPAPER_NAMES:
        if os.path.isfile(os.path.join(folder_path, name)):
            return name
    for fname in sorted(os.listdir(folder_path)):
        if fname.lower().startswith(("wallpaper", "backgeound")):
            return fname
    return ""


def find_gth(folder_path):
    for fname in sorted(os.listdir(folder_path)):
        if fname.lower().endswith(".gth"):
            try:
                with open(os.path.join(folder_path, fname), "r", encoding="utf-8") as f:
                    f.read()
                return fname
            except (UnicodeDecodeError, OSError):
                continue
    return ""


def find_doc(folder_path):
    for fname in sorted(os.listdir(folder_path)):
        if fname.lower().endswith(".md"):
            return fname
    return ""


def download_link(folder, file_name):
    if not file_name:
        return ""
    rel = quote(PATH_PREFIX + folder + "/" + file_name)
    return f"https://raw.githubusercontent.com/{REPO_OWNER}/{REPO_NAME}/{REPO_BRANCH}/{rel}"


def autoversion(current):
    try:
        return int(current) + 1
    except (TypeError, ValueError):
        return 1


def existing_entries():
    try:
        with open(THEME_JSON, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def main():
    previous = {e.get("name"): e for e in existing_entries() if isinstance(e, dict)}
    result = []

    for folder in sorted(os.listdir(BASE_DIR)):
        folder_path = os.path.join(BASE_DIR, folder)
        if not os.path.isdir(folder_path) or folder.startswith("."):
            continue

        wallpaper = find_wallpaper(folder_path)
        icon_name = find_icon(folder_path)
        gth_name = find_gth(folder_path)
        doc_name = find_doc(folder_path)

        old = previous.get(folder, {})
        entry = {
            "name": folder,
            "icon": download_link(folder, icon_name or wallpaper),
            "doc": download_link(folder, doc_name),
            "version": autoversion(old.get("version", 0)),
            "devname": "ghost",
            "linkdownload": download_link(folder, gth_name),
        }
        result.append(entry)

    with open(THEME_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"{len(result)} themes saved in {THEME_JSON}")
    for e in result:
        print(f"  - {e['name']}  (version {e['version']})")


if __name__ == "__main__":
    main()
