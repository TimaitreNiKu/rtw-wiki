"""Télécharge dans assets/img/ toutes les images encore chargées depuis le wiki d'origine.
Usage : python3 tools/build.py && python3 tools/images.py && python3 tools/build.py"""
import os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from data import IMG_BASE
todo = set()
for lang in ("fr", "en"):
    for r, _, fs in os.walk(os.path.join(ROOT, lang)):
        for f in fs:
            todo |= set(re.findall(re.escape(IMG_BASE) + r"/([\w./-]+\.(?:webp|png))", open(os.path.join(r, f), encoding="utf-8").read()))
ok, bad = 0, []
for path in sorted(todo):
    try:
        req = urllib.request.Request(f"{IMG_BASE}/{path}", headers={"User-Agent": "rtw-wiki"})
        data = urllib.request.urlopen(req, timeout=30).read()
        if not (data[:4] == b"\x89PNG" or data[8:12] == b"WEBP"): raise ValueError("pas une image")
        out = os.path.join(ROOT, "assets", "img", path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "wb").write(data); ok += 1
    except Exception as e:
        bad.append(f"{path} : {e}")
print(ok, "images enregistrées,", len(bad), "en échec")
print("\n".join(bad))
