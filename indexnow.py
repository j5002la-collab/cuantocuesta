#!/usr/bin/env python3
"""Avisa a IndexNow (Bing, Yandex, Seznam) que las URLs del sitemap cambiaron.

Uso: python indexnow.py [--sitemap URL]
"""
import json
import re
import sys
import urllib.request

HOST = "cuantocuesta.xyz"
KEY_FILE = "assets/static/indexnow.txt"
SITEMAP = "https://cuantocuesta.xyz/sitemap.xml"


def urls_del_sitemap(url=SITEMAP):
    with urllib.request.urlopen(url, timeout=60) as r:
        xml = r.read().decode("utf-8", "ignore")
    return re.findall(r"<loc>(.*?)</loc>", xml)


def main():
    key = open(KEY_FILE, encoding="utf-8").read().strip()
    urls = urls_del_sitemap()
    cuerpo = {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": urls,
    }
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=json.dumps(cuerpo).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        print("IndexNow:", r.status, len(urls), "URLs enviadas")


if __name__ == "__main__":
    sys.exit(main() or 0)
