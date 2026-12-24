#!/usr/bin/env python3
"""Check that internal links and #anchors resolve in a built site.

Usage: hugo && python3 scripts/check_links.py public
"""

import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = set(), []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        for name in ("href", "src"):
            if a.get(name):
                self.links.append(a[name])


def main(root):
    pages = {}
    for f in root.rglob("*.html"):
        page = Page()
        page.feed(f.read_text(errors="replace"))
        pages[f.relative_to(root).as_posix()] = page
    files = {f.relative_to(root).as_posix() for f in root.rglob("*") if f.is_file()}

    missing, anchors = Counter(), []
    for name, page in pages.items():
        if not (name.endswith("index.html") or name == "404.html"):
            continue
        base = "/" + name.removesuffix("index.html")
        for link in page.links:
            url = urlsplit(urljoin("https://gmod.org" + base, link))
            if url.scheme not in ("http", "https") or url.netloc != "gmod.org" or link.startswith("http"):
                continue
            path = unquote(url.path).lstrip("/")
            found = next((c for c in (path, path + "index.html", path + "/index.html", path + ".html") if c in files), None)
            if not found:
                missing[(name, link)] += 1
            elif url.fragment and found in pages and unquote(url.fragment) not in pages[found].ids:
                anchors.append((name, link))
    for name, link in missing:
        print(f"missing page: {name} -> {link}")
    for name, link in anchors:
        print(f"missing anchor: {name} -> {link}")
    print(f"{len(pages)} pages, {len(missing)} broken links, {len(anchors)} broken anchors")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "public")))
