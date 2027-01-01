"""預覽分類。--copy 僅在計畫一致時複製到全新的資料夾。"""
import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import unicodedata

MEDIA = set("jpg jpeg png heic heif webp tiff tif avif gif raw cr2 cr3 arw nef dng mov mp4 m4v mkv avi webm xmp aae".split())
CATEGORIES = {
    "簡報": "ppt pptx key odp",
    "文件": "doc docx odt txt md pdf rtf pages",
    "表格": "ods csv tsv xls xlsx xlsm numbers",
    "錄音": "wav mp3 m4a aiff flac ogg opus",
    "壓縮檔": "zip 7z rar gz tar",
}
SKIP = {".app", ".photoslibrary", ".photolibrary", ".bundle", ".framework", ".pkg", ".git"}


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for piece in iter(lambda: f.read(1024 * 1024), b""):
            h.update(piece)
    return h.hexdigest()


def excluded(p):
    flags = getattr(p.lstat(), "st_file_attributes", 0)
    return (p.name.startswith(".") or p.suffix.lower() in SKIP or p.is_symlink()
            or flags & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 1024))


def month(path):
    text = path.stem
    source = "filename"
    if path.suffix.lower() in {".jpg", ".jpeg", ".tif", ".tiff"}:
        try:
            from PIL import Image
            with Image.open(path) as image:
                exif = image.getexif()
                shot = exif.get(36867) or exif.get_ifd(34665).get(36867)
                if shot:
                    text, source = str(shot), "EXIF"
        except (ImportError, OSError, ValueError, KeyError, TypeError, AttributeError):
            pass
    m = re.search(r"(?<!\d)((?:19|20)\d{2})[-_.:]?(\d{2})[-_.:]?(\d{2})(?!\d)", text)
    if m:
        try:
            return datetime.date(*map(int, m.groups())).strftime("%Y-%m"), source
        except ValueError:
            pass
    return "日期待確認", "unknown"


def fail(error):
    raise error


def plan(root):
    rows, seen, reserved = [], {}, set()
    for base, dirs, names in os.walk(root, onerror=fail, followlinks=False):
        base = Path(base)
        dirs[:] = sorted(d for d in dirs if not excluded(base / d))
        for name in sorted(names):
            src = base / name
            if excluded(src) or not src.is_file():
                continue
            suffix = src.suffix.lower().lstrip(".")
            if suffix in MEDIA:
                date, by = month(src)
                category = Path("照片與影片") / date
            else:
                category = Path(next((k for k, v in CATEGORIES.items() if suffix in v.split()), "其他"))
                by = "extension"
            rel = src.relative_to(root).as_posix()
            # 保留來源子路徑，方便核對同名檔與素材組。
            target = category / rel
            key = unicodedata.normalize("NFC", target.as_posix()).casefold()
            if key in reserved:
                raise SystemExit("有跨平台同名檔，請先人工確認：" + rel)
            reserved.add(key)
            fingerprint = digest(src)
            rows.append(dict(source=rel, target=target.as_posix(), bytes=src.stat().st_size,
                             date_source=by, sha256=fingerprint, same_as=seen.get(fingerprint)))
            seen.setdefault(fingerprint, rel)
    return dict(version=1, files=rows)


def copy_verified(root, dest, data):
    required = sum(r["bytes"] for r in data["files"])
    if required > shutil.disk_usage(dest.parent).free:
        raise SystemExit("空間不足")
    dest.mkdir(exist_ok=False)
    for row in data["files"]:
        src, dst = root / row["source"], dest / row["target"]
        if excluded(src) or root not in src.resolve(strict=True).parents:
            raise SystemExit("來源已變更，請重新預覽")
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dest not in dst.resolve().parents:
            raise SystemExit("輸出路徑已變更")
        with src.open("rb") as i, dst.open("xb") as o:
            shutil.copyfileobj(i, o)
        if digest(dst) != row["sha256"]:
            raise SystemExit("副本校驗未通過，停止於 " + row["target"])
        shutil.copystat(src, dst)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--copy", type=Path, metavar="NEW_FOLDER")
    a = parser.parse_args()
    root, manifest = a.source.resolve(), a.manifest.resolve()
    if (not root.is_dir() or root.parent == root or root == Path.home().resolve()
            or root.suffix.lower() in SKIP or root in manifest.parents):
        parser.error("請指定一般素材資料夾，並將計畫放在該資料夾外")
    if a.manifest.is_symlink():
        parser.error("計畫不可為連結")
    if a.copy is not None:
        dest = a.copy.resolve()
        if dest.exists() or a.copy.is_symlink() or not dest.parent.is_dir() or root in dest.parents:
            parser.error("目的地需為來源以外的新資料夾，且上一層必須存在")
    elif manifest.exists():
        parser.error("計畫已存在，請改用新檔名")
    data = plan(root)
    if a.copy is None:
        with manifest.open("x", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print("已建立預覽，尚未複製")
    else:
        if json.loads(manifest.read_text(encoding="utf-8")) != data:
            raise SystemExit("計畫與現況不符，未複製。請重新產生預覽。")
        copy_verified(root, dest, data)
        print("已完成副本校驗")
    print("檔案數", len(data["files"]), "內容相同的額外檔案", sum(r["same_as"] is not None for r in data["files"]))


if __name__ == "__main__":
    main()
