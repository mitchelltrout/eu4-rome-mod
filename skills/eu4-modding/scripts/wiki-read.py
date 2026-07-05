#!/usr/bin/env python3
"""wiki-read.py — read an EU4 modding wiki page as text, working around Cloudflare.

The pretty HTML pages at eu4.paradoxwikis.com are behind a Cloudflare "Client
Challenge" that blocks automated fetches. This tool gets the content anyway:

  1. Local cache (pages are frozen — EU4 is out of the update cycle).
  2. Direct MediaWiki `action=raw` (clean wikitext). Works from a fresh client
     but Cloudflare rate-flags the IP after a burst, so we retry a few times.
  3. Wayback Machine snapshot (archive.org is not Cloudflare-protected) with a
     simple HTML->text extraction. Reliable fallback.

Usage:  wiki-read.py "Estate modding"        # title, spaces or underscores
        wiki-read.py Government_reform
Env:    EU4_WIKI_CACHE   cache dir (default ~/.cache/eu4-wiki)
        EU4_WIKI_NOCACHE=1  bypass + refresh cache
Output: page text on stdout; the source used (cache/direct/wayback) on stderr.
Exit:   0 ok, 3 unreachable by every method, 2 usage.
"""
import os, re, sys, time, json, gzip, zlib, html, urllib.parse, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64; rv:128.0) Gecko/20100101 Firefox/128.0"
CACHE_DIR = os.environ.get("EU4_WIKI_CACHE", os.path.expanduser("~/.cache/eu4-wiki"))


def _get(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read()
        enc = (r.headers.get("Content-Encoding") or "").lower()
        # Wayback id_ snapshots replay original bytes (often gzip); decompress.
        if "gzip" in enc or raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        elif "deflate" in enc:
            try:
                raw = zlib.decompress(raw)
            except zlib.error:
                raw = zlib.decompress(raw, -zlib.MAX_WBITS)
        return r.status, raw.decode("utf-8", "replace")


def _is_challenge(text):
    t = text.lstrip()
    return (t.startswith("<!DOCTYPE html") or t.startswith("<html")) and \
        ("Client Challenge" in text or "challenge-platform" in text or "Just a moment" in text)


def _html_to_text(page_html):
    """Extract readable article text from a rendered MediaWiki page.

    Anchor on the article container (`id="mw-content-text"`) so the site nav
    sidebar (before it) is dropped, and cut at the page footer/category chrome.
    """
    start = page_html.find('id="mw-content-text"')
    if start != -1:
        start = page_html.find(">", start) + 1  # skip past the opening tag itself
        body = page_html[start:]
    else:
        body = page_html
    for end_anchor in ('class="printfooter"', 'id="catlinks"', '<div id="mw-navigation"', 'id="footer"'):
        i = body.find(end_anchor)
        if i != -1:
            body = body[:i]
            break
    body = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<h([1-6])[^>]*>(.*?)</h\1>",
                  lambda x: "\n\n## %s\n" % re.sub(r"<[^>]+>", "", x.group(2)), body, flags=re.S | re.I)
    body = re.sub(r"</p>|</li>|<br\s*/?>|</tr>", "\n", body, flags=re.I)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    body = re.sub(r"\s*\[edit(?:\s*\|\s*edit source)?\]", "", body, flags=re.I)
    body = re.sub(r"[ \t]+", " ", body)
    body = re.sub(r"\n[ \t]+", "\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip()


def fetch_direct(title, tries=4, delay=2.0):
    url = "https://eu4.paradoxwikis.com/index.php?title=%s&action=raw" % urllib.parse.quote(title)
    for i in range(tries):
        try:
            status, text = _get(url)
            if status == 200 and not _is_challenge(text) and text.strip():
                return text
        except Exception:
            pass
        time.sleep(delay)
    return None


def fetch_wayback(title, tries=4, delay=1.5):
    page = "https://eu4.paradoxwikis.com/%s" % urllib.parse.quote(title)
    avail = "https://archive.org/wayback/available?url=%s" % urllib.parse.quote(page)
    for _ in range(tries):
        try:
            status, body = _get(avail)
            snap = json.loads(body).get("archived_snapshots", {}).get("closest")
            if snap and snap.get("available"):
                id_url = re.sub(r"/web/(\d+)/", r"/web/\1id_/", snap["url"])
                status, page_html = _get(id_url, timeout=40)
                if status == 200 and not _is_challenge(page_html):
                    text = _html_to_text(page_html)
                    if len(text) > 200:
                        return text
        except Exception:
            pass
        time.sleep(delay)
    return None


def main(argv):
    if len(argv) < 2 or not argv[1].strip():
        sys.stderr.write("usage: wiki-read.py \"Page title\"\n")
        return 2
    title = argv[1].strip().replace(" ", "_")
    os.makedirs(CACHE_DIR, exist_ok=True)
    cache = os.path.join(CACHE_DIR, re.sub(r"[^A-Za-z0-9_.-]", "_", title) + ".txt")

    if not os.environ.get("EU4_WIKI_NOCACHE") and os.path.exists(cache):
        sys.stderr.write("source: cache (%s)\n" % cache)
        sys.stdout.write(open(cache, encoding="utf-8").read())
        return 0

    for name, fn in (("direct", fetch_direct), ("wayback", fetch_wayback)):
        text = fn(title)
        if text:
            with open(cache, "w", encoding="utf-8") as fh:
                fh.write(text)
            sys.stderr.write("source: %s (cached -> %s)\n" % (name, cache))
            sys.stdout.write(text)
            return 0

    sys.stderr.write("wiki-read: '%s' unreachable via direct or Wayback.\n" % title)
    return 3


if __name__ == "__main__":
    sys.exit(main(sys.argv))
