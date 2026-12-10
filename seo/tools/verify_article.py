#!/usr/bin/env python3
"""Mechanical check of an article against the live shop.

Usage: python3 seo/tools/verify_article.py <article.html> [--out report.json]

For every link in the article it records whether the page opens. For every link
to a product it reads the live price, compare-at price and availability from the
public storefront, and compares the price with the prices written in the same
block of the article (the nearest heading above the link, down to the next heading).

It decides nothing. It prints a JSON report for seo-verifier to read.
"""
import html, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

SITE = "https://evolutiongolf.co.uk"
UA = "Mozilla/5.0 (compatible; article-check)"


def fetch(url, body=True):
    args = ["curl", "-sL", "--max-time", "25", "-A", UA, "-w", "\n%{http_code}", url]
    if not body:
        args[1:1] = ["-o", "/dev/null"]
    try:
        out = subprocess.run(args, capture_output=True, text=True, timeout=40).stdout
    except Exception as e:  # network trouble is reported, never guessed around
        return 0, str(e)
    text, _, code = out.rpartition("\n")
    return int(code or 0), text


def text_of(fragment):
    return html.unescape(re.sub(r"<[^>]+>", " ", fragment)).replace("\xa0", " ")


def blocks(doc):
    """Split the article at headings; each block is (heading text, html)."""
    parts = re.split(r"(?i)(<h[1-4][^>]*>.*?</h[1-4]>)", doc, flags=re.S)
    out, head = [], "(opening)"
    for p in parts:
        if re.match(r"(?i)<h[1-4]", p):
            head = " ".join(text_of(p).split())
            out.append((head, p))
        elif p.strip():
            out.append((head, p))
    return out


def money(s):
    return [float(m.replace(",", "")) for m in re.findall(r"£\s?(\d[\d,]*(?:\.\d{1,2})?)", s)]


def main():
    path = sys.argv[1]
    doc = open(path, encoding="utf-8").read()
    report = {"file": path, "links": [], "products": [], "problems": []}

    links = {}
    for head, frag in blocks(doc):
        for href in re.findall(r'href="([^"]+)"', frag):
            url = SITE + href if href.startswith("/") else href
            if url.startswith("http"):
                links.setdefault(url.split("#")[0], []).append(head)

    def check(url):
        if url.startswith(SITE):
            m = re.match(re.escape(SITE) + r"/products/([a-z0-9-]+)", url)
            if m:
                code, body = fetch(f"{SITE}/products/{m.group(1)}.js")
                try:
                    return url, code, json.loads(body) if code == 200 else None
                except ValueError:
                    return url, code, None
        code, _ = fetch(url, body=False)
        return url, code, None

    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(check, links))

    by_head = {}
    for head, frag in blocks(doc):
        by_head.setdefault(head, []).extend(money(text_of(frag)))

    for url, code, prod in results:
        heads = sorted(set(links[url]))
        report["links"].append({"url": url, "status": code, "sections": heads})
        if code != 200:
            report["problems"].append({"kind": "link", "url": url, "status": code, "sections": heads})
        if prod:
            prices = sorted({v["price"] / 100 for v in prod["variants"]})
            was = sorted({v["compare_at_price"] / 100 for v in prod["variants"] if v.get("compare_at_price")})
            written = sorted({p for h in heads for p in by_head.get(h, [])})
            row = {
                "handle": prod["handle"], "title": prod["title"], "url": url, "sections": heads,
                "live_prices": prices, "live_compare_at": was, "available": bool(prod.get("available")),
                "prices_written_in_those_sections": written,
                "live_price_is_written": any(p in written for p in prices),
            }
            report["products"].append(row)
            if not row["available"]:
                report["problems"].append({"kind": "sold out", "title": prod["title"], "sections": heads})
            if written and not row["live_price_is_written"]:
                report["problems"].append({"kind": "price", "title": prod["title"], "live": prices, "written": written, "sections": heads})

    report["summary"] = {
        "links": len(report["links"]), "links_not_opening": sum(1 for l in report["links"] if l["status"] != 200),
        "products": len(report["products"]),
        "price_differences": sum(1 for p in report["problems"] if p["kind"] == "price"),
        "sold_out": sum(1 for p in report["problems"] if p["kind"] == "sold out"),
    }
    out = json.dumps(report, indent=1, ensure_ascii=False)
    if "--out" in sys.argv:
        open(sys.argv[sys.argv.index("--out") + 1], "w", encoding="utf-8").write(out)
        print(json.dumps({"summary": report["summary"], "problems": report["problems"]}, indent=1, ensure_ascii=False))
    else:
        print(out)


if __name__ == "__main__":
    main()
