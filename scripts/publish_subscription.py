#!/usr/bin/env python3
"""Stamp a visible config fingerprint and verify fixed origin and CDN URLs."""
import argparse
import gzip
import hashlib
import io
import os
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "HongGuo-AdBlock.yaml"
VERSION = ROOT / "VERSION.txt"
BEGIN = "# BEGIN AUTO VERSION DISPLAY"
END = "# END AUTO VERSION DISPLAY"
SLOT = "proxy-groups: []"
PATH = "/gh/AidenArgents/android-adblock@main/HongGuo-AdBlock.yaml"
MIRRORS = {
    "GitHub origin": "https://raw.githubusercontent.com/AidenArgents/android-adblock/main/HongGuo-AdBlock.yaml",
    "Fastly": "https://fastly.jsdelivr.net" + PATH,
    "Gcore": "https://gcore.jsdelivr.net" + PATH,
}
PURGE = "https://purge.jsdelivr.net" + PATH
RELEASE_UA = "HongGuo-AdBlock-release-check/1.0"
ANDROID_UA = "ClashMetaForAndroid/2.11.37.Meta"
MAX_BODY = 1_000_000

def stamp(text):
    """Hash the actual config without the generated, non-routing display group."""
    if text.count(BEGIN) != text.count(END) or text.count(BEGIN) > 1:
        raise ValueError("invalid version display block")
    if BEGIN in text:
        text = re.sub(re.escape(BEGIN) + r"\n.*?\n" + re.escape(END),
                      SLOT, text, count=1, flags=re.S)
    if text.count(SLOT) != 1:
        raise ValueError("expected one empty proxy-groups slot")
    m = re.match(r"# Android AdBlock (V\d+(?:\.\d+)+)\b", text)
    if not m:
        raise ValueError("missing version header")
    # Any substantive config update, including automatic rule changes, gets a new fingerprint.
    fingerprint = hashlib.sha256(text.encode("utf-8")).hexdigest()[:8].upper()
    label = m.group(1) + "-" + fingerprint
    group = "\n".join([BEGIN, "proxy-groups:",
        '- name: "红果规则 ' + label + '"', "  type: select",
        "  proxies:", "  - DIRECT", "  hidden: false", END])
    return text.replace(SLOT, group, 1), label

def fetch(url, user_agent=RELEASE_UA, android=False):
    headers = {"User-Agent": user_agent}
    if android:
        # Match the CMFA v2.11.37 downloader UA and Go HTTP transport headers.
        headers.update({"Accept-Encoding": "gzip", "Connection": "close"})
    req = Request(url, headers=headers)
    with urlopen(req, timeout=15) as response:
        data = response.read(MAX_BODY + 1)
        encoding = response.headers.get("Content-Encoding", "").lower()
        if android:
            print("Android response:", response.status, "Age:", response.headers.get("Age", "-"),
                  "ETag:", response.headers.get("ETag", "-"),
                  "encoding:", encoding or "identity", "cache:", response.headers.get("X-Cache", "-"), flush=True)
    if len(data) > MAX_BODY:
        raise ValueError("oversize CDN response")
    if encoding == "gzip":
        with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
            data = stream.read(MAX_BODY + 1)
        if len(data) > MAX_BODY:
            raise ValueError("oversize decoded CDN response")
    return data


def fetch_android(url):
    return fetch(url, ANDROID_UA, android=True)

def verify(expected, label, fetcher=fetch, sleeper=time.sleep, android_fetcher=fetch_android):
    """Exact-byte comparison avoids success based only on an HTTP 200."""
    results = {}
    for i, delay in enumerate((0, 20, 40, 80, 120)):
        if delay:
            sleeper(delay)
        results = {}
        for endpoint, url in MIRRORS.items():
            for client, request in (("release check", fetcher), ("CMFA 2.11.37", android_fetcher)):
                name = endpoint + " / " + client
                try:
                    actual = request(url)
                    ok = actual == expected
                    found = re.search(rb"V\d+(?:\.\d+)+-[0-9A-F]{8}", actual)
                    legacy = re.search(rb"^# Android AdBlock (V\d+(?:\.\d+)+)\b", actual)
                    detail = found.group(0).decode() if found else (legacy.group(1).decode() if legacy else "unknown configuration")
                    results[name] = (ok, detail)
                except Exception as exc:
                    results[name] = (False, str(exc)[:250])
                print(f"{name}: {'verified' if results[name][0] else 'not ready'} ({results[name][1]})", flush=True)
        if all(ok for ok, _ in results.values()):
            break
        # The origin may remain stale temporarily. Recheck before a second purge.
        if i in (0, 2):
            try:
                print("jsDelivr purge:", fetcher(PURGE).decode("utf-8", "replace")[:2000], flush=True)
            except Exception as exc:
                print("Purge request failed:", exc, flush=True)
    lines = ["## Subscription release " + label, "",
             "| Fixed endpoint | Exact content verification | Returned version |",
             "| --- | --- | --- |"]
    for name, (ok, detail) in results.items():
        lines.append("| " + name + " | " + ("PASS" if ok else "FAIL") +
                     " | " + detail.replace("|", "/").replace("\n", " ") + " |")
    summary = "\n".join(lines) + "\n"
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary)
    return bool(results) and all(ok for ok, _ in results.values())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("stamp", "verify"))
    args = parser.parse_args()
    original = CONFIG.read_text(encoding="utf-8")
    expected, label = stamp(original)
    manifest = label + "\n"
    if args.command == "stamp":
        CONFIG.write_text(expected, encoding="utf-8")
        VERSION.write_text(manifest, encoding="utf-8")
        print("Visible config version:", label)
    else:
        if original != expected or VERSION.read_text(encoding="utf-8") != manifest:
            raise SystemExit("Configuration version marker is stale; stamp before publishing")
        if not verify(CONFIG.read_bytes(), label):
            raise SystemExit("One or more fixed subscription URLs are not current; review release check")
if __name__ == "__main__":
    main()
