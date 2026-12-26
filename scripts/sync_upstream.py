#!/usr/bin/env python3
"""Sync only narrowly-scoped ByteDance ad endpoints; never execute upstream content."""
import argparse
import re
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "HongGuo-AdBlock.yaml"
REPORT = ROOT / "UPSTREAM-REVIEW.md"
BEGIN = "# BEGIN V4.0 AUTO-SYNC (generated; do not edit)"
END = "# END V4.0 AUTO-SYNC"
SOURCES = {
    "home": ("https://raw.githubusercontent.com/abclq/home-dns-adblock/main/dist/adguard-dns.txt", "abp", 20),
    "awa": ("https://raw.githubusercontent.com/TG-Twilight/AWAvenue-Ads-Rule/main/AWAvenue-Ads-Rule.txt", "abp", 100),
    "cats": ("https://raw.githubusercontent.com/Cats-Team/AdRules/main/adrules_domainset.txt", "domain", 1000),
    "proxy": ("https://raw.githubusercontent.com/GooseAIAgent/ProxyRule/main/QuantumultX/hongguo-ads/hongguo-ads.list", "qx", 10),
}
# Explicit ByteDance owned/service-specific suffixes only; no broad parent blocks.
SCOPE = re.compile(r"(?:^|\.)(?:zijieapi\.com|snssdk\.com|fqnovel\.com|qznovelvod\.com|fqnovelpic\.com|byteimg\.com|bytegecko\.com|bytedance\.com|douyin\.com|douyinpic\.com|douyincdn\.com|amemv\.com|toutiao\.com|pstatp\.com|bytecdn\.cn|bytecdn\.com|bytednsdoc\.com|ecombdapi\.com|ecombdimg\.com|jinritemai\.com|pangolin-sdk-toutiao[a-z0-9-]*\.com|pglstatp-toutiao\.com|pangle\.io|byteurl\.cn|dig\.bdurl\.net|i-lq-snssdk\.com)$")
# Narrow, ad-specific hosts. Generic SDK, log, cloud control, image, security,
# transport, and commerce endpoints remain review-only (including flow-imagex).
AUTO = re.compile(r"^(?:api-access\.pangolin-sdk-toutiao[0-9]+\.com|(?:dsp|ad|adserver|ads)\.toutiao\.com|pangolin\.snssdk\.com|(?:ad|ads|adserver|ads[0-9]+-normal(?:-[a-z0-9-]+)?)\.zijieapi\.com|p[0-9]+-ad-sign\.byteimg\.com|v[0-9]+(?:-[a-z0-9-]+)?-reading-ad\.qznovelvod\.com)$")
PROTECTED = ("qznovelvod.com", "fqnovelpic.com", "bytefcdn.com", "volcgslb.com", "ixigua.com", "amemv.com", "is.snssdk.com", "gecko.snssdk.com", "api3-normal-sinfonlinea.fqnovel.com", "p3-novel-sign.byteimg.com", "p3-tt.byteimg.com", "v5-se-gddgtc-reading-video-a.qznovelvod.com", "tnc0-aliec2.zijieapi.com")
def read_source(name, url, snapshot):
    if snapshot:
        return (snapshot / (name + ".txt")).read_text(encoding="utf-8")
    with urlopen(Request(url, headers={"User-Agent":"android-adblock-v4-sync"}), timeout=45) as res:
        data = res.read(12_000_001)
    if len(data) > 12_000_000:
        raise ValueError(name + " exceeds size limit")
    return data.decode("utf-8-sig")
def parse(text, kind):
    found = set()
    keywords = set()
    for line in text.splitlines():
        line = line.strip().lower()
        match = None
        if kind == "abp":
            match = re.fullmatch(r"\|\|([a-z0-9.-]+)\^", line)
        elif kind == "domain":
            match = re.fullmatch(r"\+\.([a-z0-9.-]+)", line)
        else:
            match = re.fullmatch(r"host(?:-suffix)?,([a-z0-9.-]+),reject", line)
            k = re.fullmatch(r"host-keyword,([a-z0-9.-]+),reject", line)
            if k:
                keywords.add(k.group(1))
        if match:
            host = match.group(1)
            if re.fullmatch(r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+", host):
                found.add(host)
    return found, keywords
def baseline(text):
    if text.count(BEGIN) != text.count(END) or text.count(BEGIN) > 1:
        raise ValueError("broken generated block")
    if BEGIN in text:
        text = re.sub(re.escape(BEGIN) + r"\n.*?\n" + re.escape(END) + r"\n", "", text, flags=re.S)
    return text
def matcher(text):
    rules = []
    for line in text.splitlines():
        if not line.startswith("- DOMAIN"):
            continue
        parts = line[2:].split(",")
        if len(parts) != 3:
            raise ValueError("unexpected rule: " + line)
        typ, val, action = parts
        if typ == "DOMAIN-REGEX":
            rule = re.compile(val)
            pred = lambda host, r=rule: bool(r.search(host))
        elif typ == "DOMAIN-SUFFIX":
            pred = lambda host, v=val: host == v or host.endswith("." + v)
        elif typ == "DOMAIN-KEYWORD":
            pred = lambda host, v=val: v in host
        elif typ == "DOMAIN":
            pred = lambda host, v=val: host == v
        else:
            continue
        rules.append((pred, action))
    return lambda host: next((action for pred, action in rules if pred(host)), "DIRECT")
def build(config, snapshot=None):
    base = baseline(config)
    if base.count("- MATCH,DIRECT") != 1:
        raise ValueError("expected exactly one final MATCH,DIRECT")
    if "- MATCH,DIRECT" != base.strip().splitlines()[-1]:
        raise ValueError("MATCH must be last")
    route = matcher(base)
    scope = {}
    counts = {}
    review_keywords = {}
    for name, (url, kind, minimum) in SOURCES.items():
        found, keywords = parse(read_source(name, url, snapshot), kind)
        if not snapshot and len(found) < minimum:
            raise ValueError(name + " empty/truncated feed")
        counts[name] = sum(bool(SCOPE.search(host)) for host in found)
        for host in found:
            if SCOPE.search(host):
                scope.setdefault(host, set()).add(name)
        for keyword in keywords:
            if keyword.endswith(".byteimg"):
                review_keywords.setdefault(keyword, set()).add(name)
    covered, approved, review = [], [], []
    for host, names in sorted(scope.items()):
        source = ", ".join(sorted(names))
        if route(host) in ("REJECT", "REJECT-DROP"):
            covered.append((host, source))
        elif (AUTO.fullmatch(host) and host not in PROTECTED
              and not any(p.endswith("." + host) for p in PROTECTED)
              and not any(host == p or host.endswith("." + p) for p in PROTECTED if p != "qznovelvod.com")):
            approved.append((host, source))
        else:
            review.append((host, source))
    # Exact host rules only. Add ahead of catch-all, after all existing rules.
    # Existing DIRECT exceptions therefore take precedence.
    if len(approved) > 100:
        raise ValueError("unusually large additions; manual review required")
    block = BEGIN + "\n" + "".join("- DOMAIN," + h + ",REJECT-DROP\n" for h, _ in approved) + END + "\n"
    config = base.replace("- MATCH,DIRECT", block + "- MATCH,DIRECT")
    config = re.sub(r"^# Android AdBlock V3\.2[^\n]*", "# Android AdBlock V4.0 - scoped upstream auto-sync", config, count=1, flags=re.M)
    newroute = matcher(config)
    for host in PROTECTED:
        if newroute(host) != route(host):
            raise ValueError("protected route changed: " + host)
    for host, _ in approved:
        if newroute(host) != "REJECT-DROP":
            raise ValueError("new rule ineffective: " + host)
    # Verify previously blocked families and user-confirmed leak.
    for host in ("gecko3-hl.zijieapi.com", "gecko5-hl.zijieapi.com", "p12-ad-sign.byteimg.com", "v6-reading-ad.qznovelvod.com"):
        if newroute(host) != "REJECT-DROP":
            raise ValueError("existing block lost: " + host)
    lines = ["# V4.0 上游规则差异报告", "", "只同步字节系广告专项域名。自动新增必须命中窄范围广告特征；不自动增加通用图片、配置、安全、传输或其他平台域名。", "", "## 上游范围内域名统计", "", "| 来源 | 范围内域名数 |", "|---|---:|"]
    lines += [f"| [{name}]({SOURCES[name][0]}) | {count} |" for name, count in counts.items()]
    lines += ["", f"去重后 {len(scope)} 个域名；已拦截 {len(covered)} 个；自动新增 {len(approved)} 个；待审核 {len(review)} 个。", "", "## 自动新增（精确域名）", "", "| 域名 | 来源 |", "|---|---|"]
    lines += [f"| `{h}` | {s} |" for h,s in approved]
    lines += ["", "## 待审核（不自动生效）", "", "| 域名 | 来源 |", "|---|---|"]
    lines += [f"| `{h}` | {s} |" for h,s in review]
    lines += ["", "### 关键词规则", "", "上游关键词仅供审核，不自动导入；例如 flow-imagex-sign 可能是共享图床。"]
    lines += [f"- `{k}` — {', '.join(sorted(v))}" for k,v in sorted(review_keywords.items())]
    lines += ["", "上游来源及许可：home-dns-adblock (MIT)、AWAvenue (GPL-3.0)、AdRules (生成规则沿用各上游许可)、ProxyRule（仅取公开域名事实作差异审核）。详见各项目原仓库；不复制全量规则库。", ""]
    return config, "\n".join(lines)
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--snapshot-dir", type=Path, help="Offline fixtures; skips feed-size validation")
    args = parser.parse_args()
    config, report = build(CONFIG.read_text(encoding="utf-8"), args.snapshot_dir)
    # All sources succeeded and checks passed before touching generated files.
    CONFIG.write_text(config, encoding="utf-8")
    REPORT.write_text(report, encoding="utf-8")
if __name__ == "__main__":
    main()
