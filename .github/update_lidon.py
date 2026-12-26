"""Verify the public release without executing or extracting the app."""
import hashlib
import io
import json
import os
from pathlib import Path
import plistlib
import re
from urllib.request import urlopen
from zipfile import ZipFile

REPO = "ultimatevegance/lidon"
API = f"https://api.github.com/repos/{REPO}"
CASK = Path("Casks/lidon.rb")
VERSION = r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}"
BUILD = r"[1-9][0-9]{0,17}"
SHA = r"[0-9a-f]{64}"


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def fetch(url, limit=1_048_576):
    with urlopen(url, timeout=30) as response:
        data = response.read(limit + 1)
        require(response.status == 200 and len(data) <= limit, "Unexpected response")
        return data


def verify(version, build, sha):
    repo = json.loads(fetch(API))
    require(repo["id"] == 1512413178 and repo["owner"]["id"] == 9568495
            and repo["full_name"] == REPO and repo["private"] is False,
            "Unexpected release repository")
    latest = json.loads(fetch(API + "/releases/latest"))
    tag = f"v{version}"
    require(latest["tag_name"] == tag and latest["published_at"]
            and latest["draft"] is False and latest["prerelease"] is False,
            "Expected the latest published stable tag")
    name = f"LidOn-{version}-{build}-universal.zip"
    checksum = name + ".sha256"
    assets = latest["assets"]
    require(sorted(a["name"] for a in assets) == [name, checksum], "Unexpected assets")
    base = f"https://github.com/{REPO}/releases/download/{tag}/"
    for asset in assets:
        url = base + asset["name"]
        is_zip = asset["name"] == name
        require(asset["state"] == "uploaded" and asset["browser_download_url"] == url,
                "Unexpected asset state or URL")
        data = fetch(url, 64 * 1024 * 1024 if is_zip else 256)
        digest = hashlib.sha256(data).hexdigest()
        require(asset["digest"] == f"sha256:{digest}" and len(data) == asset["size"],
                "Asset differs from GitHub metadata")
        if is_zip:
            require(digest == sha, "ZIP checksum mismatch")
            with ZipFile(io.BytesIO(data)) as archive:
                path = "LidOn.app/Contents/Info.plist"
                require(archive.namelist().count(path) == 1, "Expected one LidOn plist")
                with archive.open(path) as stream:
                    info = plistlib.loads(stream.read(1_048_576))
                require(info["CFBundleIdentifier"] == "com.lidon.macos"
                        and info["CFBundleShortVersionString"] == version
                        and info["CFBundleVersion"] == build, "Unexpected app metadata")
        else:
            require(data == f"{sha}  {name}\n".encode(), "Invalid checksum file")


def update(version, build, sha):
    require(re.fullmatch(VERSION, version) and re.fullmatch(BUILD, build)
            and re.fullmatch(SHA, sha), "Invalid version, build or SHA-256")
    text = CASK.read_text()
    pattern = rf'^  version "({VERSION}),({BUILD})"\n  sha256 "({SHA})"$'
    matches = list(re.finditer(pattern, text, re.MULTILINE))
    require(len(matches) == 1, "Unexpected cask format")
    old_version, old_build, old_sha = matches[0].groups()
    same = (version, build, sha) == (old_version, old_build, old_sha)
    require(same or (tuple(map(int, version.split("."))) > tuple(map(int, old_version.split(".")))
                     and int(build) > int(old_build)), "Version and build must both advance")
    verify(version, build, sha)
    if not same:
        new = f'  version "{version},{build}"\n  sha256 "{sha}"'
        CASK.write_text(text.replace(matches[0][0], new, 1))


if __name__ == "__main__":
    update(os.environ["VERSION"], os.environ["BUILD"], os.environ["SHA256"])
