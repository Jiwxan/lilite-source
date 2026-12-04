#!/usr/bin/env python3
"""把 liuliuya2333/LiLite 的每个 Release 转成全能签/轻松签软件源。

输入：GitHub Releases API（在线）或本地 JSON（LILITE_INPUT_FILE，便于离线生成）
输出：docs/appstore.json
"""
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

OWNER = os.environ.get("LILITE_OWNER", "liuliuya2333")
REPO = os.environ.get("LILITE_REPO", "LiLite")
API = f"https://api.github.com/repos/{OWNER}/{REPO}/releases?per_page=100"
BUNDLE_ID = os.environ.get("LILITE_BUNDLE_ID", "com.liuliuya.PiliNative")
APP_NAME = os.environ.get("LILITE_APP_NAME", "轻哩 LiLite")
SOURCE_NAME = os.environ.get("LILITE_SOURCE_NAME", "LiLite 轻哩 软件源")
SOURCE_ID = os.environ.get("LILITE_SOURCE_ID", "https://github.com/Jiwxan/lilite-source")
ICON_URL = os.environ.get(
    "LILITE_ICON_URL",
    "https://raw.githubusercontent.com/liuliuya2333/LiLite/main/Resources/Brand/icon.png",
)
OUT = Path(os.environ.get("LILITE_OUT", "docs/appstore.json"))


def load_releases():
    input_file = os.environ.get("LILITE_INPUT_FILE")
    if input_file:
        with open(input_file, encoding="utf-8") as f:
            return json.load(f)
    req = Request(API, headers={
        "User-Agent": "lilite-source-sync/1.0",
        "Accept": "application/vnd.github+json",
    })
    with urlopen(req, timeout=30) as resp:
        return json.load(resp)


def norm_version(tag):
    return re.sub(r"^v", "", tag or "").strip()


def parse_date(value):
    if not value:
        return ""
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone().isoformat(timespec="seconds")
    except Exception:
        return value


def main():
    releases = load_releases()
    apps_by_version = {}

    for rel in releases:
        if rel.get("draft") or rel.get("prerelease"):
            continue
        version = norm_version(rel.get("tag_name"))
        if not version:
            continue
        ipa = next((a for a in rel.get("assets", [])
                    if a.get("name", "").lower().endswith(".ipa")), None)
        if not ipa:
            continue
        url = ipa.get("browser_download_url", "")
        if not url:
            continue
        notes = (rel.get("body") or "未签名 IPA，请自行签名安装。").strip()
        published = rel.get("published_at") or rel.get("created_at")
        apps_by_version[version] = {
            "name": APP_NAME,
            "version": version,
            "versionDate": parse_date(published),
            "versionDescription": notes,
            "downloadURL": url,
            "size": str(ipa.get("size", "")),
            "iconURL": ICON_URL,
            "tintColor": "#3F8DF5",
            "bundleIdentifier": BUNDLE_ID,
            "identifier": BUNDLE_ID,
        }

    def sort_key(v):
        parts = re.findall(r"\d+", v)
        return tuple(int(p) for p in parts) if parts else (0,)

    apps = [apps_by_version[v] for v in sorted(apps_by_version, key=sort_key, reverse=True)]
    source = {
        "name": SOURCE_NAME,
        "message": "轻哩 LiLite —— iOS/iPadOS B 站第三方客户端，未签名 IPA，请用全能签/轻松签签名安装。\n源地址：https://github.com/Jiwxan/lilite-source",
        "identifier": SOURCE_ID,
        "sourceURL": SOURCE_ID,
        "sourceicon": ICON_URL,
        "apps": apps,
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已写入 {OUT}，共 {len(apps)} 个版本，最新：{apps[0]['version'] if apps else '无'}")


if __name__ == "__main__":
    main()
