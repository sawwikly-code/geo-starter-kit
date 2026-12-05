#!/usr/bin/env python3
"""
GEO Audit CLI — Zero-dependency Python 3 checker for AI Search Visibility
Checks robots.txt AI bots, /llms.txt, Schema.org JSON-LD, FAQPage, SSR word count, and metadata.
Free Web Version + Live ChatGPT/Perplexity Prompt Tester: https://sawwikly.com/en/ai-visibility-checker
"""

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

TARGET_BOTS = ["OAI-SearchBot", "GPTBot", "Google-Extended", "PerplexityBot", "ClaudeBot"]


def fetch(url: str, timeout: int = 8):
    t0 = time.time()
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "GEOStarterKitCLI/1.0 (+https://sawwikly.com/en/ai-visibility-checker)",
            "Accept": "text/html,text/plain,*/*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(450_000).decode("utf-8", errors="ignore")
            return {
                "ok": True,
                "status": resp.status,
                "final_url": resp.geturl(),
                "content_type": resp.headers.get("Content-Type", ""),
                "body": body,
                "ms": int((time.time() - t0) * 1000),
            }
    except urllib.error.HTTPError as e:
        return {"ok": False, "status": e.code, "final_url": url, "content_type": "", "body": "", "ms": int((time.time() - t0) * 1000)}
    except Exception as e:
        return {"ok": False, "status": 0, "final_url": url, "content_type": "", "body": "", "ms": int((time.time() - t0) * 1000), "error": str(e)}


def parse_robots(robots_text: str) -> dict:
    groups = {}
    current = []
    for raw in robots_text.splitlines():
        line = re.sub(r"#.*$", "", raw).strip()
        if not line or ":" not in line:
            continue
        k, v = [x.strip() for x in line.split(":", 1)]
        kl = k.lower()
        if kl == "user-agent":
            ag = v.lower()
            if current and groups.get(current[0], {}).get("has_rules"):
                current = []
            current.append(ag)
            groups.setdefault(ag, {"allow": [], "disallow": [], "has_rules": False})
        elif kl in ("allow", "disallow") and current:
            for ag in current:
                groups[ag][kl].append(v)
                groups[ag]["has_rules"] = True

    def eval_rules(rules):
        best, dec = -1, "default_allow"
        for p in rules.get("disallow", []):
            if p in ("/", "/*") and len(p) > best:
                best, dec = len(p), "blocked"
        for p in rules.get("allow", []):
            if p in ("/", "/*") and len(p) >= best:
                best, dec = len(p), "explicit_allow"
        return dec

    wild = groups.get("*", {"allow": [], "disallow": []})
    out = {}
    for bot in TARGET_BOTS:
        bl = bot.lower()
        if bl in groups:
            st = eval_rules(groups[bl])
            if st == "default_allow" and not groups[bl]["disallow"]:
                st = "explicit_allow"
        else:
            st = "blocked" if eval_rules(wild) == "blocked" else "default_allow"
        out[bot] = st
    return out


def extract_schemas(html: str):
    types, same_as = set(), set()
    for raw in re.findall(r'<script[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S | re.I):
        try:
            data = json.loads(raw.strip())
        except Exception:
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                t = node.get("@type")
                for item in (t if isinstance(t, list) else [t]):
                    if isinstance(item, str) and item:
                        types.add(item)
                s = node.get("sameAs")
                for item in (s if isinstance(s, list) else [s]):
                    if isinstance(item, str) and item.startswith("http"):
                        same_as.add(item)
                for v in node.values():
                    if isinstance(v, (dict, list)):
                        stack.append(v)
            elif isinstance(node, list):
                stack.extend(node)
    return sorted(types), sorted(same_as)


def audit(url: str):
    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url
    res = fetch(url)
    if not res["ok"] or res["status"] >= 400:
        print(f"ERROR: Could not fetch {url} (HTTP {res['status']})")
        sys.exit(1)

    parsed = urllib.parse.urlparse(res["final_url"])
    origin = f"{parsed.scheme}://{parsed.netloc}"
    robots = fetch(origin + "/robots.txt", timeout=5)
    robots_body = robots["body"] if (robots["ok"] and robots["status"] == 200 and "html" not in robots["content_type"].lower()) else ""
    llms = fetch(origin + "/llms.txt", timeout=5)
    has_llms = llms["ok"] and llms["status"] == 200 and "html" not in llms["content_type"].lower() and "<html" not in llms["body"].lower() and len(llms["body"].strip()) >= 40

    bots = parse_robots(robots_body)
    schemas, same_as = extract_schemas(res["body"])
    text = re.sub(r"<(script|style|noscript|svg|head)[^>]*>.*?</\1>", " ", res["body"], flags=re.S | re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    words = len(re.findall(r"\w+", text))
    has_faq = any(s.lower() in ("faqpage", "howto", "qapage") for s in schemas)
    has_hreflang = bool(re.search(r'<link[^>]+hreflang=', res["body"], re.I))

    print(f"\n=== GEO Readiness Audit: {parsed.netloc} ===")
    print(f"Final URL:      {res['final_url']} ({res['ms']} ms)")
    print(f"HTTPS:          {'YES' if parsed.scheme == 'https' else 'NO'}")
    print(f"/llms.txt:      {'FOUND' if has_llms else 'MISSING'}")
    print(f"HTML Words:     ~{words} (SSR check)")
    print(f"Hreflang:       {'YES' if has_hreflang else 'NO'}")
    print(f"JSON-LD Types:  {', '.join(schemas) if schemas else 'NONE'}")
    print(f"sameAs Links:   {len(same_as)}")
    print(f"FAQPage Schema: {'YES' if has_faq else 'NO'}")
    print("\nAI Crawler Access (robots.txt):")
    for b, st in bots.items():
        print(f"  - {b:16s} {st}")
    print("\nRun full 100-point web audit + ChatGPT/Perplexity prompt tester:")
    print("https://sawwikly.com/en/ai-visibility-checker\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python geo-audit-cli.py <website-url>")
        sys.exit(1)
    audit(sys.argv[1])
