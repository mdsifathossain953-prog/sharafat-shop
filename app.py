import os, json, random, base64, urllib.request, threading
from datetime import datetime, timedelta, timezone

def bd_now():
    return datetime.now(timezone(timedelta(hours=6)))
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "sharafat_secret_key"
app.permanent_session_lifetime = timedelta(days=365)
ADMIN_PASS = "sharafat123"

GH_TOKEN = os.environ.get("GH_TOKEN", "")
GH_REPO = "mdsifathossain953-prog/sharafat-shop"
_CACHE = {}
_GH_LOCK = threading.Lock()
GH_BRANCH = "main"
LAST_GH_STATUS = "Ready"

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
    dp = os.path.join("data", fn)
    if os.path.exists(dp) and not os.path.exists(fn):
        with open(dp, "r", encoding="utf-8") as f:
            _CACHE[fn] = json.load(f)
            return _CACHE[fn]
    if os.path.exists(fn):
        with open(fn, "r", encoding="utf-8") as f:
            _CACHE[fn] = json.load(f)
            return _CACHE[fn]
    if GH_TOKEN:
        req = urllib.request.Request(gh_url(fn), headers={"Authorization": "Bearer " + GH_TOKEN, "Accept": "application/vnd.github.v3+json"})
        try:
            with urllib.request.urlopen(req, timeout=6) as res:
                info = json.loads(res.read().decode("utf-8"))
                content = base64.b64decode(info["content"]).decode("utf-8")
                with open(fn, "w", encoding="utf-8") as f:
                    f.write(content)
                _CACHE[fn] = json.loads(content)
                return _CACHE[fn]
        except Exception:
            pass
    return default

def _do_push(fn, raw):
    global LAST_GH_STATUS
    if not GH_TOKEN:
        LAST_GH_STATUS = "❌ GH_TOKEN Missing on Render"
        return
    api = "https:" + chr(47)*2 + "api." + "github" + ".com/repos/" + GH_REPO + "/contents/data/" + fn
    hdrs = {"Authorization": "Bearer " + GH_TOKEN, "Accept": "application/vnd.github+json", "User-Agent": "sharafat-shop"}
    sha = None
    try:
        req = urllib.request.Request(api + "?ref=" + GH_BRANCH, headers=hdrs)
        with urllib.request.urlopen(req, timeout=8) as r:
            sha = json.loads(r.read().decode()).get("sha")
    except Exception:
        pass
    body = {"message": f"sync {fn}", "content": base64.b64encode(raw.encode("utf-8")).decode("ascii"), "branch": GH_BRANCH}
    if sha:
        body["sha"] = sha
    try:
        req2 = urllib.request.Request(api, data=json.dumps(body).encode("utf-8"), headers={**hdrs, "Content-Type": "application/json"}, method="PUT")
        with urllib.request.urlopen(req2, timeout=8) as r2:
            LAST_GH_STATUS = "✅ Cloud Saved"
    except urllib.error.HTTPError as e:
        err_b = e.read().decode("utf-8", errors="ignore")[:120]
        LAST_GH_STATUS = f"❌ HTTP {e.code}: {err_b}"
    except Exception as e:
        LAST_GH_STATUS = f"❌ Sync Error: {e}" 

def _bg_push(fn, raw):
    with _GH_LOCK:
        _do_push(fn, raw)

def write_json(fn, data):
    _CACHE[fn] = data
    raw = json.dumps(data, ensure_ascii=False, indent=2)
    os.makedirs("data", exist_ok=True)
    for p in [fn, os.path.join("data", fn)]:
        with open(p, "w", encoding="utf-8") as f:
            f.write(raw)
    with _GH_LOCK:
        _do_push(fn, raw)

def get_panels():
    p = read_json("panels.json", None)
    if p is None:
        write_json("panels.json", DEFAULT_PANELS)
        return DEFAULT_PANELS
    return p

def norm_phone(p):
    digits = "".join(c for c in str(p) if c.isdigit())
    return digits[-11:] if len(digits) >= 11 else digits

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

def gen_ref_code(users):
    used = {u.get("ref_code") for u in users.values() if u.get("ref_code")}
    while True:
        c = str(random.randint(100000000, 999999999))
        if c not in used:
            return c

def get_spin_prizes():
    cfg = read_json("spin_cfg.json", {"prizes": [10, 20, 40, 80, 160, 320]})
    p = cfg.get("prizes", [10, 20, 40, 80, 160, 320])
    return p if len(p) == 6 else [10, 20, 40, 80, 160, 320]

@app.route("/admin/spin_prizes", methods=["POST"])
def update_spin_prizes():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    raw = request.form.get("prizes_csv", "")
    nums = [int(x.strip()) for x in raw.split(",") if x.strip().isdigit()]
    if len(nums) == 6:
        write_json("spin_cfg.json", {"prizes": nums})
    return redirect(url_for("admin"))

def get_site_logo():
    cfg = read_json("site_cfg.json", {"logo": "https://placehold.co"})
    return cfg.get("logo", "https://placehold.co")

@app.route("/admin/site_logo", methods=["POST"])
def site_logo():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    url = request.form.get("logo_url", "").strip()
    if url:
        _CACHE["site_cfg.json"] = {"logo": url}
        raw = json.dumps({"logo": url}, ensure_ascii=False, indent=2)
        os.makedirs("data", exist_ok=True)
        for p in ["site_cfg.json", os.path.join("data", "site_cfg.json")]:
            with open(p, "w", encoding="utf-8") as f:
                f.write(raw)
        _do_push("site_cfg.json", raw)
    return redirect(url_for("admin"))

import traceback

@app.errorhandler(Exception)
def handle_any_error(e):
    return traceback.format_exc(), 500, {"Content-Type": "text/plain; charset=utf-8"}

@app.route("/ping")
def ping():
    return "OK", 200

@app.route("/")
def home():
    ref = request.args.get("ref", "").strip()
    if ref:
        session["ref_by"] = ref
    panels = get_panels()
    users = read_json("users.json", {})
    phone = session.get("user_phone")
    user = users.get(phone) if phone else None
    if user and not user.get("ref_code"):
        user["ref_code"] = gen_ref_code(users)
        write_json("users.json", users)
    if user and user.get("banned"):
        session.pop("user_phone", None)
        return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))
    all_orders = read_json("orders.json", [])
    my_orders = [o for o in all_orders if o.get("phone") == phone][::-1] if phone else []
    all_deps = read_json("deposits.json", [])
    my_deps = [d for d in all_deps if norm_phone(d.get("phone", "")) == norm_phone(phone)][::-1] if phone else []
    all_resets = read_json("resets.json", [])
    my_resets = [r for r in all_resets if r.get("phone") == phone][::-1] if phone else []
    return render_template("index.html", user=user, orders=my_orders, deposits=my_deps, resets=my_resets, panels=panels, site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], panels_json=json.dumps(panels), msg=request.args.get("msg", ""), err=request.args.get("err", ""))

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
            return redirect(url_for("home", err="এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে!"))
        ref_by = session.get("ref_by", "")
        my_code = gen_ref_code(users)
        if ref_by == phone or ref_by == my_code:
            ref_by = ""
        users[phone] = {"name": name, "phone": phone, "gmail": gmail, "password": password, "balance": 0, "spent": 0, "deposited": 0, "ref_code": my_code, "ref_by": ref_by, "ref_history": []}
        write_json("users.json", users)
        session.permanent = True
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ অ্যাকাউন্ট তৈরি সফল হয়েছে!"))
    u = users.get(phone)
    if u and u["password"] == password:
        if u.get("banned"):
            return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))
        session.permanent = True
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
        return redirect(url_for("home", msg="✅ পাসওয়ার্ড পরিবর্তন সফল হয়েছে!"))
    return redirect(url_for("home", err="❌ মোবাইল নম্বর অথবা Gmail মেলেনি!"))

@app.route("/logout")
def logout():
    session.pop("user_phone", None)
    return redirect(url_for("home", msg="লগআউট সম্পন্ন হয়েছে।"))

@app.route("/deposit", methods=["POST"])
def deposit():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ আগে লগইন করুন!"))
    if int(request.form.get("amount", 0)) < 10:
        return redirect(url_for("home", err="❌ সর্বনিম্ন Add Fund ১০ টাকা (10৳)!"))
    deps = read_json("deposits.json", [])
    deps.append({"id": str(random.randint(10000, 99999)), "time": bd_now().strftime("%d-%m-%Y %I:%M %p"), "phone": phone, "method": request.form.get("method", "bKash").strip(), "amount": int(request.form.get("amount", 0)), "trxid": request.form.get("trxid", "").strip(), "status": "PENDING"})
    write_json("deposits.json", deps)
    return redirect(url_for("home", msg="✅ Add Fund রিকোয়েস্ট জমা হয়েছে!"))

@app.route("/order", methods=["POST"])
def order():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ আগে লগইন করুন!"))
    users = read_json("users.json", {})
    user = users.get(phone)
    price = int(request.form.get("price", 0))
    pay_mode = request.form.get("pay_mode", "wallet")
    orders = read_json("orders.json", [])
    if pay_mode == "direct":
        method = request.form.get("method", "bKash").strip()
        trxid = request.form.get("trxid", "").strip()
        if not trxid:
            return redirect(url_for("home", err="❌ Transaction ID (TrxID) লিখুন!"))
        orders.append({"serial": str(random.randint(10000, 99999)), "time": bd_now().strftime("%d-%m-%Y %I:%M %p"), "product": request.form.get("product"), "price": price, "phone": phone, "user": f"{user['name']} ({phone})", "trxid": f"{method}: {trxid}", "status": "PENDING"})
        write_json("orders.json", orders)
        return redirect(url_for("home", msg="✅ সরাসরি পেমেন্ট অর্ডার জমা হয়েছে! অ্যাডমিন চেক করে Key পাঠিয়ে দেবেন।"))
    if user["balance"] < price:
        return redirect(url_for("home", err=f"❌ পর্যাপ্ত ব্যালেন্স নেই! প্রয়োজন {price}৳, আছে {user['balance']}৳।"))
    user["balance"] -= price
    user["spent"] = user.get("spent", 0) + price
    write_json("users.json", users)
    orders.append({"serial": str(random.randint(10000, 99999)), "time": bd_now().strftime("%d-%m-%Y %I:%M %p"), "product": request.form.get("product"), "price": price, "phone": phone, "user": f"{user['name']} ({phone})", "trxid": "WALLET_PAID", "status": "PENDING"})
    write_json("orders.json", orders)
    return redirect(url_for("home", msg="✅ ওয়ালেট থেকে পেমেন্ট সফল! My Key দেখুন।"))

@app.route("/request_reset", methods=["POST"])
def request_reset():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ আগে লগইন করুন!"))
    users = read_json("users.json", {})
    user = users.get(phone, {})
    panel = request.form.get("panel", "").strip()
    key_val = request.form.get("key_val", "").strip()
    if not key_val:
        return redirect(url_for("home", err="❌ আপনার Key-টি লিখুন!"))
    resets = read_json("resets.json", [])
    resets.append({"id": str(random.randint(10000, 99999)), "time": bd_now().strftime("%d-%m-%Y %I:%M %p"), "phone": phone, "user": f"{user.get('name', 'User')} ({phone})", "panel": panel, "key": key_val, "status": "PENDING"})
    write_json("resets.json", resets)
    return redirect(url_for("home", msg="✅ Key Reset রিকোয়েস্ট পাঠানো হয়েছে! অ্যাডমিন রিসেট করে অ্যাপ্রুভ করবেন।"))

@app.route("/admin/resets", methods=["GET", "POST"])
def admin_resets():
    err = None
    if request.method == "POST" and "password" in request.form:
        if request.form.get("password") == ADMIN_PASS:
            session.permanent = True
            session["is_admin"] = True
            return redirect(url_for("admin_resets"))
        err = "Wrong Password!"
    if not session.get("is_admin"):
        return render_template("admin_resets.html", logged_in=False, site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], error=err)
    return render_template("admin_resets.html", logged_in=True, resets=read_json("resets.json", [])[::-1], site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], pw=ADMIN_PASS)

@app.route("/admin/reset_action", methods=["POST"])
def reset_action():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin_resets"))
    rid, act = request.form.get("rid"), request.form.get("act")
    resets = read_json("resets.json", [])
    if act == "DELETE":
        resets = [r for r in resets if str(r.get("id")) != str(rid)]
    else:
        for r in resets:
            if str(r.get("id")) == str(rid):
                r["status"] = act
    write_json("resets.json", resets)
    return redirect(url_for("admin"))

@app.route("/spin", methods=["POST"])
def spin_wheel():
    phone = session.get("user_phone")
    if not phone:
        return {"ok": False, "err": "আগে লগইন করুন!"}
    users = read_json("users.json", {})
    user = users.get(phone)
    spins = int(user.get("spins", 0))
    if spins <= 0:
        return {"ok": False, "err": "কোনো Free Spin নেই! প্রতি ২০০৳ Add Fund করলে ১টি স্পিন পাবেন।"}
    prizes = get_spin_prizes()
    weights = [45, 25, 15, 8, 5, 2]
    won = random.choices(prizes, weights=weights, k=1)[0]
    idx = prizes.index(won)
    user["spins"] = spins - 1
    user["balance"] = int(user.get("balance", 0)) + won
    write_json("users.json", users)
    winners = read_json("spin_winners.json", [])
    winners.append({"name": user.get("name", "Player"), "won": won, "time": bd_now().strftime("%I:%M %p")})
    winners = winners[-15:]
    write_json("spin_winners.json", winners)
    return {"ok": True, "won": won, "idx": idx, "spins": user["spins"], "balance": user["balance"], "winners": winners[::-1]}

@app.route("/api/spin_winners")
def api_spin_winners():
    return {"winners": read_json("spin_winners.json", [])[::-1]}

@app.route("/admin", methods=["GET", "POST"])
def admin():
    err = None
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASS:
            session.permanent = True
            session["is_admin"] = True
            return redirect(url_for("admin"))
        err = "Wrong Password!"
    if session.get("is_admin"):
        deps = read_json("deposits.json", [])
        pending_deps = sum(1 for d in deps if d.get("status") == "PENDING")
        all_resets = read_json("resets.json", [])
        pending_resets = sum(1 for r in all_resets if r.get("status") == "PENDING")
        return render_template("admin.html", logged_in=True, orders=[o for o in read_json("orders.json", []) if not o.get("admin_hidden")][::-1], pending_deps=pending_deps, pending_resets=pending_resets, resets=read_json("resets.json", [])[::-1], panels=get_panels(), site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], users=read_json("users.json", {}), pw=ADMIN_PASS)
    return render_template("admin.html", logged_in=False, site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], error=err)

@app.route("/admin/funds", methods=["GET", "POST"])
def admin_funds():
    err = None
    if request.method == "POST" and "password" in request.form:
        if request.form.get("password") == ADMIN_PASS:
            session.permanent = True
            session["is_admin"] = True
            return redirect(url_for("admin_funds"))
        err = "Wrong Password!"
    if not session.get("is_admin"):
        return render_template("admin_funds.html", logged_in=False, site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], error=err)
    return render_template("admin_funds.html", logged_in=True, deposits=read_json("deposits.json", [])[::-1], site_logo=get_site_logo(), spin_prizes=get_spin_prizes(), gh_status=LAST_GH_STATUS, spin_winners=read_json("spin_winners.json", [])[::-1], pw=ADMIN_PASS)

@app.route("/admin/deposit_action", methods=["POST"])
def deposit_action():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    did, act = request.form.get("did"), request.form.get("act")
    deps, users = read_json("deposits.json", []), read_json("users.json", {})
    for d in deps:
        if str(d.get("id")) == str(did) and d.get("status") == "PENDING":
            if act == "APPROVE":
                d["status"] = "APPROVED"
                tp = norm_phone(d.get("phone", ""))
                mk = d.get("phone") if d.get("phone") in users else next((k for k in users if norm_phone(k) == tp), None)
                if mk:
                    amt = int(d.get("amount", 0))
                    users[mk]["balance"] = int(users[mk].get("balance", 0)) + amt
                    users[mk]["deposited"] = int(users[mk].get("deposited", 0)) + amt
                    earned_spins = amt // 200
                    if earned_spins > 0:
                        users[mk]["spins"] = int(users[mk].get("spins", 0)) + earned_spins
                    ref_p = users[mk].get("ref_by", "")
                    if ref_p:
                        rk = next((k for k, v in users.items() if v.get("ref_code") == ref_p), None) or (ref_p if ref_p in users else next((k for k in users if norm_phone(k) == norm_phone(ref_p)), None))
                        if rk and rk != mk:
                            bonus = max(1, int(round(amt * 0.05)))
                            users[rk]["balance"] = int(users[rk].get("balance", 0)) + bonus
                            hist = users[rk].setdefault("ref_history", [])
                            hist.append({"time": bd_now().strftime("%d-%m-%Y %I:%M %p"), "from": users[mk].get("name", mk), "bonus": bonus})
            else:
                d["status"] = "REJECTED"
    write_json("deposits.json", deps)
    write_json("users.json", users)
    return redirect(url_for("admin_funds"))

@app.route("/admin/user_action", methods=["POST"])
def user_action():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    phone, act = request.form.get("phone"), request.form.get("act")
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
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    orders = read_json("orders.json", [])
    if request.form.get("status") == "DELETE":
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["admin_hidden"] = True
    else:
        kv = request.form.get("delivery_key", "").strip()
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")
                if kv:
                    o["key"] = kv
    write_json("orders.json", orders)
    return redirect(url_for("admin"))

@app.route("/admin/move_panel", methods=["POST"])
def move_panel():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    idx = next((i for i, p in enumerate(panels) if p["id"] == pid), -1)
    if idx != -1:
        pos = max(0, min(int(request.form.get("pos", idx + 1)) - 1, len(panels) - 1))
        panels.insert(pos, panels.pop(idx))
        write_json("panels.json", panels)
    return redirect(url_for("admin"))

@app.route("/admin/add_panel", methods=["POST"])
def add_panel():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    title = request.form.get("title", "").strip()
    pkgs = parse_pkgs(request.form.get("pkgs_text", ""), 50)
    img = request.form.get("img", "").strip() or "https://placehold.co" + title.replace(" ", "+")
    dl_link = request.form.get("dl_link", "").strip()
    panels.append({"id": "p" + str(random.randint(100, 999)), "title": title, "cat": request.form.get("cat"), "price": pkgs[0]["p"], "disc": "", "status": "BUY", "img": img, "setup": "অ্যাপ ইনস্টল করে Key বসান।", "dl_link": dl_link, "apk": True, "pkgs": pkgs})
    write_json("panels.json", panels)
    return redirect(url_for("admin"))

@app.route("/admin/edit_panel", methods=["POST"])
def edit_panel():
    if not session.get("is_admin") and request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    if request.form.get("action") == "delete":
        panels = [p for p in panels if p["id"] != pid]
    else:
        for p in panels:
            if p["id"] == pid:
                up_pkgs = parse_pkgs(request.form.get("pkgs_text", ""), p["price"])
                p["pkgs"] = up_pkgs
                p["price"] = up_pkgs[0]["p"]
                p["status"] = request.form.get("status")
                ni = request.form.get("img", "").strip()
                if ni:
                    p["img"] = ni
                p["dl_link"] = request.form.get("dl_link", "").strip()
                ns = request.form.get("setup", "").strip()
                if ns:
                    p["setup"] = ns
        p["can_reset"] = request.form.get("can_reset", "YES")
    write_json("panels.json", panels)
    return redirect(url_for("admin"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
