import json
import os
import sys
import urllib.request
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
TEXT_DIR = DATA_DIR / "text"
IMAGES_DIR = DATA_DIR / "images"
MUSIC_DIR = DATA_DIR / "music"

for d in [TEXT_DIR, IMAGES_DIR, MUSIC_DIR]:
    os.makedirs(d, exist_ok=True)

sys.stdout.reconfigure(encoding="utf-8") if hasattr(sys.stdout, "reconfigure") else None


def save_json(data, filename):
    path = TEXT_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  [OK] Saved: {filename}")


def save_music(data, filename):
    path = MUSIC_DIR / filename
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  [OK] Saved: {filename}")


def download_image(url, filename, subdir=""):
    target_dir = IMAGES_DIR / subdir
    os.makedirs(target_dir, exist_ok=True)
    filepath = target_dir / filename

    if filepath.exists():
        return str(filepath)

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }

    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
        with open(filepath, "wb") as f:
            f.write(data)
        print(f"  [OK] Image: {filename}")
        return str(filepath)
    except Exception as e:
        print(f"  [FAIL] Image {filename}: {e}")
        return None
