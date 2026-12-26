with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

start = code.find("import os, json")
end = code.find("def get_panels():")

fast_db = """import os, json, base64, urllib.request, threading
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "sharafat_secret_key"
ADMIN_PASS = "sharafat123"

GH_TOKEN = os.environ.get("GH_TOKEN", "")
GH_REPO = "mdsifathossain953-prog/sharafat-shop"
_CACHE = {}

DEFAULT_PANELS = [
    {"id": "hg", "title": "HG CHEATS", "cat": "NON ROOT", "price": 60, "disc": "-10%", "status": "BUY", "img": "https://placehold.co", "setup": "Root এবং Non-Root উভয় ফোনে চলবে।", "apk": True, "pkgs": [{"n": "1 Day", "p": 60}, {"n": "7 Days", "p": 250}, {"n": "15 Days", "p": 420}, {"n": "30 Days", "p": 700}]},
    {"id": "br", "title": "BR MODS - ROOT", "cat": "ROOT", "price": 34, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Magisk Root দিয়ে ইনস্টল করুন।", "apk": True, "pkgs": [{"n": "1 Day", "p": 34}, {"n": "7 Days", "p": 119}, {"n": "15 Days", "p": 213}, {"n": "30 Days", "p": 350}]},
    {"id": "dolphin", "title": "DOLPHIN PANEL", "cat": "ROOT", "price": 500, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Root পারমিশন আবশ্যক।", "apk": True, "pkgs": [{"n": "7 Days", "p": 500}, {"n": "15 Days", "p": 900}, {"n": "30 Days", "p": 1400}]},
    {"id": "titan", "title": "TITAN MOD ROOT", "cat": "ROOT", "price": 43, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Titan APK ইনস্টল করে Key বসান।", "apk": True, "pkgs": [{"n": "1 Days", "p": 43}, {"n": "7 Days", "p": 170}, {"n": "15 Days", "p": 298}, {"n": "30 Days", "p": 425}]},
    {"id": "hex", "title": "HEX-BLADE", "cat": "ROOT", "price": 82, "disc": "-20%", "status": "BUY", "img": "https://placehold.co", "setup": "Hex Blade ফাইল ওপেন করুন।", "apk": True, "pkgs": [{"n": "1 Days", "p": 82}, {"n": "7 Days", "p": 310}, {"n": "15 Days", "p": 520}, {"n": "30 Days", "p": 850}]},
    {"id": "spider", "title": "SPIDER ROOT", "cat": "ROOT", "price": 51, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Spider APK ডাউনলোড করে লগইন করুন।", "apk": True, "pkgs": [{"n": "1 DAYS", "p": 51}, {"n": "7 DAYS", "p": 250, "out": True}, {"n": "15 DAYS", "p": 380, "out": True}, {"n": "30 DAYS", "p": 440}]},
    {"id": "hiji", "title": "HIJI DIDI ROOT", "cat": "ROOT", "price": 85, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Kernel Root পারমিশন দিন।", "apk": True, "pkgs": [{"n": "1 Day", "p": 85}, {"n": "7 Days", "p": 510}]},
    {"id": "glory", "title": "FF GLORY PRO", "cat": "COUPON", "price": 140, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "কেনার পর কুপন কোড রিডিম করুন।", "apk": False, "pkgs": [{"n": "1 REDEEM CODE", "p": 140}, {"n": "2 REDEEM CODE", "p": 280}, {"n": "3 REDEEM CODE", "p": 420}]}
]

def gh_url(fn):
    s = chr(47)
    host = "api" + chr(46) + "github" + chr(46) + "com"
    return "https:" + s + s + host + s + "repos" + s + GH_REPO + s + "contents" + s + "data" + s + fn

def read_json(fn, default):
    if fn in _CACHE:
        return _CACHE[fn]
    if os.path.exists(fn):
        with open(fn, "r", encoding="utf-8") as f:
            _CACHE[fn] = json.load(f)
            return _CACHE[fn]
    if GH_TOKEN:
        req = urllib.request.Request(gh_url(fn), headers={"Authorization": "token " + GH_TOKEN, "Accept": "application/vnd.github.v3+json"})
        try:
            with urllib.request.urlopen(req, timeout=5) as res:
                info = json.loads(res.read().decode("utf-8"))
                content = base64.b64decode(info["content"]).decode("utf-8")
                with open(fn, "w", encoding="utf-8") as f: f.write(content)
                _CACHE[fn] = json.loads(content)
                return _CACHE[fn]
        except Exception:
            pass
    return default

def _bg_push(fn, raw):
    if not GH_TOKEN: return
    url = gh_url(fn)
    sha = None
    try:
        req = urllib.request.Request(url, headers={"Authorization": "token " + GH_TOKEN, "Accept": "application/vnd.github.v3+json"})
        with urllib.request.urlopen(req, timeout=6) as res:
            sha = json.loads(res.read().decode("utf-8")).get("sha")
    except Exception:
        pass
    payload = {"message": "sync " + fn, "content": base64.b64encode(raw.encode("utf-8")).decode("utf-8")}
    if sha: payload["sha"] = sha
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), method="PUT", headers={"Authorization": "token " + GH_TOKEN, "Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=6)
    except Exception:
        pass

def write_json(fn, data):
    _CACHE[fn] = data
    raw = json.dumps(data, ensure_ascii=False, indent=2)
    with open(fn, "w", encoding="utf-8") as f: f.write(raw)
    threading.Thread(target=_bg_push, args=(fn, raw), daemon=True).start()

"""

assert start != -1 and end != -1, "Header block not found"
code = fast_db + code[end:]
with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)
print("✅ Super-fast background sync enabled!")
