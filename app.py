import os, json, random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "sharafat_super_secret_key"
ADMIN_PASS = "sharafat123"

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

def read_json(fn, default):
    if os.path.exists(fn):
        with open(fn, "r", encoding="utf-8") as f:
            return json.load(f)
    return default

def write_json(fn, data):
    with open(fn, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def get_panels():
    p = read_json("panels.json", None)
    if p is None:
        write_json("panels.json", DEFAULT_PANELS)
        return DEFAULT_PANELS
    return p

@app.route("/")
def home():
    panels = get_panels()
    users = read_json("users.json", {})
    phone = session.get("user_phone")
    user = users.get(phone) if phone else None
    all_orders = read_json("orders.json", [])
    my_orders = [o for o in all_orders if o.get("phone") == phone][::-1] if phone else []
    msg = request.args.get("msg", "")
    err = request.args.get("err", "")
    return render_template("index.html", user=user, orders=my_orders, panels=panels, panels_json=json.dumps(panels), msg=msg, err=err)

@app.route("/auth", methods=["POST"])
def auth():
    action = request.form.get("action")
    phone = request.form.get("phone", "").strip()
    password = request.form.get("password", "").strip()
    name = request.form.get("name", "User").strip()
    users = read_json("users.json", {})

    if action == "register":
        if phone in users:
            return redirect(url_for("home", err="এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে! লগইন করুন।"))
        users[phone] = {"name": name, "phone": phone, "password": password, "balance": 0, "spent": 0}
        write_json("users.json", users)
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ অ্যাকাউন্ট তৈরি সফল হয়েছে! এখন Add Fund করুন।"))
    else:
        u = users.get(phone)
        if u and u["password"] == password:
            session["user_phone"] = phone
            return redirect(url_for("home", msg="✅ লগইন সফল হয়েছে!"))
        return redirect(url_for("home", err="❌ ভুল মোবাইল নম্বর বা পাসওয়ার্ড!"))

@app.route("/logout")
def logout():
    session.pop("user_phone", None)
    return redirect(url_for("home", msg="লগআউট সম্পন্ন হয়েছে।"))

@app.route("/deposit", methods=["POST"])
def deposit():
    phone = session.get("user_phone")
    if not phone:
        return redirect(url_for("home", err="❌ টাকা যোগ করতে আগে Account ট্যাব থেকে লগইন করুন!"))
    amt = int(request.form.get("amount", 0))
    trxid = request.form.get("trxid", "").strip()
    deps = read_json("deposits.json", [])
    deps.append({
        "id": str(random.randint(10000, 99999)),
        "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "phone": phone,
        "amount": amt,
        "trxid": trxid,
        "status": "PENDING"
    })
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
    product = request.form.get("product")

    if user["balance"] < price:
        return redirect(url_for("home", err=f"❌ পর্যাপ্ত ব্যালেন্স নেই! প্রয়োজন {price}৳, আপনার আছে {user['balance']}৳। আগে Add Fund করুন।"))

    user["balance"] -= price
    user["spent"] = user.get("spent", 0) + price
    write_json("users.json", users)

    orders = read_json("orders.json", [])
    orders.append({
        "serial": str(random.randint(10000, 99999)),
        "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "product": product,
        "price": price,
        "phone": phone,
        "user": f"{user['name']} ({phone})",
        "trxid": "WALLET_PAID",
        "status": "PENDING"
    })
    write_json("orders.json", orders)
    return redirect(url_for("home", msg="✅ ওয়ালেট থেকে পেমেন্ট সফল! My Key ট্যাবে স্ট্যাটাস দেখুন।"))

@app.route("/admin", methods=["GET", "POST"])
def admin():
    err = None
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASS:
            return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=get_panels(), users=read_json("users.json", {}), pw=ADMIN_PASS)
        err = "Wrong Password!"
    return render_template("admin.html", logged_in=False, error=err)

@app.route("/admin/deposit_action", methods=["POST"])
def deposit_action():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    did = request.form.get("did")
    act = request.form.get("act")
    deps = read_json("deposits.json", [])
    users = read_json("users.json", {})
    for d in deps:
        if d["id"] == did and d["status"] == "PENDING":
            if act == "APPROVE":
                d["status"] = "APPROVED"
                if d["phone"] in users:
                    users[d["phone"]]["balance"] += int(d["amount"])
            else:
                d["status"] = "REJECTED"
    write_json("deposits.json", deps)
    write_json("users.json", users)
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=deps[::-1], panels=get_panels(), users=users, pw=ADMIN_PASS)

@app.route("/admin/order_status", methods=["POST"])
def order_status():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    orders = read_json("orders.json", [])
    if request.form.get("status") == "DELETE":
        orders = [o for o in orders if o["serial"] != request.form.get("serial")]
    else:
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")
    write_json("orders.json", orders)
    return render_template("admin.html", logged_in=True, orders=orders[::-1], deposits=read_json("deposits.json", [])[::-1], panels=get_panels(), users=read_json("users.json", {}), pw=ADMIN_PASS)

@app.route("/admin/add_panel", methods=["POST"])
def add_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = get_panels()
    title = request.form.get("title")
    p1 = int(request.form.get("p1", 50))
    img = request.form.get("img").strip() or f"https://placehold.co{title.replace(' ', '+')}"
    panels.append({
        "id": "p" + str(random.randint(100, 999)),
        "title": title, "cat": request.form.get("cat"), "price": p1, "disc": "", "status": "BUY",
        "img": img, "setup": "অ্যাপ ইনস্টল করে আপনার Key বসান।", "apk": True,
        "pkgs": [{"n": "1 Day", "p": p1}, {"n": "7 Days", "p": int(request.form.get("p7", 200))}, {"n": "30 Days", "p": int(request.form.get("p30", 500))}]
    })
    write_json("panels.json", panels)
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)
@app.route("/admin/edit_panel", methods=["POST"])
def edit_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    if request.form.get("action") == "delete":
        panels = [p for p in panels if p["id"] != pid]
    else:
        new_p = int(request.form.get("price", 50))
        for p in panels:
            if p["id"] == pid:
                p["price"] = new_p
                p["status"] = request.form.get("status")
                if p["pkgs"]: p["pkgs"][0]["p"] = new_p
    write_json("panels.json", panels)
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
