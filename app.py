import random
import os, json, base64, urllib.request, threading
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
    {"id": "glory", "title": "FF GLORY PRO", "cat": "GLORY", "price": 140, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "কেনার পর কুপন কোড রিডিম করুন।", "apk": False, "pkgs": [{"n": "1 REDEEM CODE", "p": 140}, {"n": "2 REDEEM CODE", "p": 280}, {"n": "3 REDEEM CODE", "p": 420}]}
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

_GH_LOCK = threading.Lock()

def _bg_push(fn, raw):
    with _GH_LOCK:
        _do_push(fn, raw)

def _do_push(fn, raw):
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

def get_panels():
    p = read_json("panels.json", None)
    if p is None:
        write_json("panels.json", DEFAULT_PANELS)
        return DEFAULT_PANELS
    changed = False
    for item in p:
        if "GLORY" in item.get("title", "").upper() or item.get("cat") == "COUPON":
            if item.get("cat") != "GLORY":
                item["cat"] = "GLORY"
                changed = True
    if changed:
        write_json("panels.json", p)
    return p

@app.route("/")
def home():
    panels = get_panels()
    users = read_json("users.json", {})
    phone = session.get("user_phone")
    user = users.get(phone) if phone else None
    if user and user.get("banned"):
        session.pop("user_phone", None)
        return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))
    all_orders = read_json("orders.json", [])
    my_orders = [o for o in all_orders if o.get("phone") == phone][::-1] if phone else []
    return render_template("index.html", user=user, orders=my_orders, panels=panels, panels_json=json.dumps(panels), msg=request.args.get("msg", ""), err=request.args.get("err", ""))

@app.route("/auth", methods=["GET", "POST"])
def auth():
    if request.method == "GET":
        return redirect(url_for("home"))
    action = request.form.get("action")
    phone = request.form.get("phone", "").strip()
    password = request.form.get("password", "").strip()
    name = request.form.get("name", "User").strip()
    gmail = request.form.get("gmail", "").strip().lower()
    users = read_json("users.json", {})
    if action == "register":
        if phone in users:
            return redirect(url_for("home", err="এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে! লগইন করুন।"))
        users[phone] = {"name": name, "phone": phone, "gmail": gmail, "password": password, "balance": 0, "spent": 0}
        write_json("users.json", users)
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ অ্যাকাউন্ট তৈরি সফল হয়েছে! এখন Add Fund করুন।"))
    u = users.get(phone)
    if u and u["password"] == password:
        if u.get("banned"):
            return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি অ্যাডমিন কর্তৃক ব্যান (Ban) করা হয়েছে!"))
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ লগইন সফল হয়েছে!"))
    return redirect(url_for("home", err="❌ ভুল মোবাইল নম্বর বা পাসওয়ার্ড!"))

@app.route("/forgot", methods=["POST"])
def forgot():
    phone = request.form.get("phone", "").strip()
    gmail = request.form.get("gmail", "").strip().lower()
    new_pass = request.form.get("new_password", "").strip()
    users = read_json("users.json", {})
    u = users.get(phone)
    if u and u.get("gmail", "").strip().lower() == gmail:
        u["password"] = new_pass
        write_json("users.json", users)
        return redirect(url_for("home", msg="✅ পাসওয়ার্ড পরিবর্তন সফল হয়েছে! এখন নতুন পাসওয়ার্ড দিয়ে Login করুন।"))
    return redirect(url_for("home", err="❌ মোবাইল নম্বর অথবা রেজিস্টার করা Gmail মেলেনি!"))

@app.route("/logout")
def logout():
    session.pop("user_phone", None)
    return redirect(url_for("home", msg="লগআউট সম্পন্ন হয়েছে।"))

@app.route("/deposit", methods=["POST"])
def deposit():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ টাকা যোগ করতে আগে Account ট্যাব থেকে লগইন করুন!"))
    deps = read_json("deposits.json", [])
    deps.append({"id": str(random.randint(10000, 99999)), "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"), "phone": phone, "amount": int(request.form.get("amount", 0)), "trxid": request.form.get("trxid", "").strip(), "status": "PENDING"})
    write_json("deposits.json", deps)
    return redirect(url_for("home", msg="✅ Add Fund রিকোয়েস্ট জমা হয়েছে! অ্যাডমিন অ্যাপ্রুভ করলেই ব্যালেন্স যোগ হবে।"))

@app.route("/order", methods=["POST"])
def order():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ অর্ডার করতে আগে Account ট্যাব থেকে লগইন বা সাইন আপ করুন!"))
    users = read_json("users.json", {})
    user = users.get(phone)
    price = int(request.form.get("price", 0))
    if user["balance"] < price:
        return redirect(url_for("home", err=f"❌ পর্যাপ্ত ব্যালেন্স নেই! প্রয়োজন {price}৳, আপনার আছে {user['balance']}৳। আগে Add Fund করুন।"))
    user["balance"] -= price
    user["spent"] = user.get("spent", 0) + price
    write_json("users.json", users)
    orders = read_json("orders.json", [])
    orders.append({"serial": str(random.randint(10000, 99999)), "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"), "product": request.form.get("product"), "price": price, "phone": phone, "user": f"{user['name']} ({phone})", "trxid": "WALLET_PAID", "status": "PENDING"})
    write_json("orders.json", orders)
    return redirect(url_for("home", msg="✅ ওয়ালেট থেকে পেমেন্ট সফল! My Key ট্যাবে স্ট্যাটাস দেখুন।"))

@app.route("/admin", methods=["GET", "POST"])
def admin():
    err = None
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASS:
            session["is_admin"] = True
        else:
            err = "Wrong Password!"
    if session.get("is_admin"):
        deps = read_json("deposits.json", [])
        pending_deps = sum(1 for d in deps if d.get("status") == "PENDING")
        return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=deps[::-1], pending_deps=pending_deps, panels=get_panels(), users=read_json("users.json", {}), pw=ADMIN_PASS)
    return render_template("admin.html", logged_in=False, error=err)

@app.route("/admin/funds", methods=["GET", "POST"])
def admin_funds():
    err = None
    if request.method == "POST" and "password" in request.form:
        if request.form.get("password") == ADMIN_PASS:
            session["is_admin"] = True
        else:
            err = "Wrong Password!"
    if not session.get("is_admin"):
        return render_template("admin_funds.html", logged_in=False, error=err)
    return render_template("admin_funds.html", logged_in=True, deposits=read_json("deposits.json", [])[::-1], users=read_json("users.json", {}), pw=ADMIN_PASS)

def norm_phone(p):
    digits = "".join(c for c in str(p) if c.isdigit())
    return digits[-11:] if len(digits) >= 11 else digits

@app.route("/admin/deposit_action", methods=["POST"])
def deposit_action():
    if request.form.get("pw") != ADMIN_PASS and not session.get("is_admin"):
        return redirect(url_for("admin"))
    did, act = request.form.get("did"), request.form.get("act")
    deps, users = read_json("deposits.json", []), read_json("users.json", {})
    for d in deps:
        if str(d.get("id")) == str(did) and d.get("status") == "PENDING":
            if act == "APPROVE":
                d["status"] = "APPROVED"
                target_p = norm_phone(d.get("phone", ""))
                matched_key = None
                if d.get("phone") in users:
                    matched_key = d.get("phone")
                else:
                    for k in users:
                        if norm_phone(k) == target_p:
                            matched_key = k
                            break
                if matched_key:
                    amt_val = int(d.get("amount", 0))
                    users[matched_key]["balance"] = int(users[matched_key].get("balance", 0)) + amt_val
                    users[matched_key]["deposited"] = int(users[matched_key].get("deposited", 0)) + amt_val
            else:
                d["status"] = "REJECTED"
    write_json("deposits.json", deps)
    write_json("users.json", users)
    return redirect(url_for("admin_funds"))

@app.route("/admin/user_action", methods=["POST"])
def user_action():
    if request.form.get("pw") != ADMIN_PASS and not session.get("is_admin"):
        return redirect(url_for("admin"))
    phone = request.form.get("phone")
    act = request.form.get("act")
    users = read_json("users.json", {})
    if phone in users:
        if act == "ban":
            users[phone]["banned"] = True
        elif act == "unban":
            users[phone]["banned"] = False
        elif act == "save_bal":
            users[phone]["balance"] = int(request.form.get("balance", 0))
        write_json("users.json", users)
    return redirect(url_for("admin"))

@app.route("/admin/order_status", methods=["POST"])
def order_status():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    orders = read_json("orders.json", [])
    if request.form.get("status") == "DELETE":
        orders = [o for o in orders if o["serial"] != request.form.get("serial")]
    else:
        key_val = request.form.get("delivery_key", "").strip()
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")
                if key_val:
                    o["key"] = key_val
    write_json("orders.json", orders)
    return render_template("admin.html", logged_in=True, orders=orders[::-1], deposits=read_json("deposits.json", [])[::-1], panels=get_panels(), users=read_json("users.json", {}), pw=ADMIN_PASS)

def parse_pkgs(raw_text, fallback_price):
    pkgs = []
    for line in raw_text.strip().splitlines():
        if ":" in line:
            parts = line.split(":", 1)
            name = parts[0].strip()
            try:
                val = int("".join(c for c in parts[1] if c.isdigit()))
                if name and val > 0:
                    pkgs.append({"n": name, "p": val})
            except Exception:
                pass
    return pkgs if pkgs else [{"n": "1 Day", "p": fallback_price}]

@app.route("/admin/add_panel", methods=["POST"])
def add_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = get_panels()
    title = request.form.get("title").strip()
    raw_pkgs = request.form.get("pkgs_text", "")
    pkgs = parse_pkgs(raw_pkgs, 50)
    first_p = pkgs[0]["p"]
    img = request.form.get("img", "").strip() or f"https://placehold.co{title.replace(' ', '+')}"
    panels.append({"id": "p" + str(random.randint(100, 999)), "title": title, "cat": request.form.get("cat"), "price": first_p, "disc": "", "status": "BUY", "img": img, "setup": "অ্যাপ ইনস্টল করে আপনার Key বসান।", "apk": True, "pkgs": pkgs})
    write_json("panels.json", panels)
    return redirect(url_for("admin"))

@app.route("/admin/move_panel", methods=["POST"])
def move_panel():
    if request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    idx = next((i for i, p in enumerate(panels) if p["id"] == pid), -1)
    if idx != -1:
        try:
            pos = int(request.form.get("pos", idx + 1)) - 1
            pos = max(0, min(pos, len(panels) - 1))
            item = panels.pop(idx)
            panels.insert(pos, item)
            write_json("panels.json", panels)
        except Exception:
            pass
    return redirect(url_for("admin"))

@app.route("/admin/edit_panel", methods=["POST"])
def edit_panel():
    if request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    if request.form.get("action") == "delete":
        panels = [p for p in panels if p["id"] != pid]
    else:
        raw_pkgs = request.form.get("pkgs_text", "")
        for p in panels:
            if p["id"] == pid:
                updated_pkgs = parse_pkgs(raw_pkgs, p["price"])
                p["pkgs"] = updated_pkgs
                p["price"] = updated_pkgs[0]["p"]
                p["status"] = request.form.get("status")
                new_img = request.form.get("img", "").strip()
                if new_img:
                    p["img"] = new_img
    write_json("panels.json", panels)
    return redirect(url_for("admin"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
