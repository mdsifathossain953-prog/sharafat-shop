import os, json, random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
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

def load_panels():
    if os.path.exists("panels.json"):
        with open("panels.json", "r", encoding="utf-8") as f:
            return json.load(f)
    save_panels(DEFAULT_PANELS)
    return DEFAULT_PANELS

def save_panels(panels):
    with open("panels.json", "w", encoding="utf-8") as f:
        json.dump(panels, f, ensure_ascii=False, indent=2)

def load_orders():
    if os.path.exists("orders.json"):
        with open("orders.json", "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_orders(orders):
    with open("orders.json", "w", encoding="utf-8") as f:
        json.dump(orders, f, ensure_ascii=False, indent=2)

@app.route("/")
def home():
    panels = load_panels()
    succ = request.args.get("ordered") == "1"
    return render_template("index.html", success=succ, orders=load_orders()[::-1], panels=panels, panels_json=json.dumps(panels))

@app.route("/order", methods=["POST"])
def order():
    orders = load_orders()
    orders.append({
        "serial": str(random.randint(10000, 99999)),
        "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
        "product": request.form.get("product"),
        "price": request.form.get("price"),
        "user": request.form.get("phone"),
        "trxid": request.form.get("trxid"),
        "status": "PENDING"
    })
    save_orders(orders)
    return redirect(url_for("home", ordered="1"))

@app.route("/admin", methods=["GET", "POST"])
def admin():
    err = None
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASS:
            return render_template("admin.html", logged_in=True, orders=load_orders()[::-1], panels=load_panels(), pw=ADMIN_PASS)
        err = "Wrong Password!"
    return render_template("admin.html", logged_in=False, error=err)

@app.route("/admin/order_status", methods=["POST"])
def order_status():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    orders = load_orders()
    if request.form.get("status") == "DELETE":
        orders = [o for o in orders if o["serial"] != request.form.get("serial")]
    else:
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")
    save_orders(orders)
    return render_template("admin.html", logged_in=True, orders=orders[::-1], panels=load_panels(), pw=ADMIN_PASS)

@app.route("/admin/add_panel", methods=["POST"])
def add_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = load_panels()
    title = request.form.get("title")
    cat = request.form.get("cat")
    p1 = int(request.form.get("p1", 50))
    p7 = int(request.form.get("p7", 200))
    p30 = int(request.form.get("p30", 500))
    img = request.form.get("img").strip() or f"https://placehold.co{title.replace(" ", "+")}"
    panels.append({
        "id": "p" + str(random.randint(100, 999)),
        "title": title, "cat": cat, "price": p1, "disc": "", "status": "BUY",
        "img": img, "setup": "অ্যাপ ইনস্টল করে আপনার Key বসান।", "apk": True,
        "pkgs": [{"n": "1 Day", "p": p1}, {"n": "7 Days", "p": p7}, {"n": "30 Days", "p": p30}]
    })
    save_panels(panels)
    return render_template("admin.html", logged_in=True, orders=load_orders()[::-1], panels=panels, pw=ADMIN_PASS)

@app.route("/admin/edit_panel", methods=["POST"])
def edit_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = load_panels()
    pid = request.form.get("pid")
    action = request.form.get("action")
    if action == "delete":
        panels = [p for p in panels if p["id"] != pid]
    else:
        new_price = int(request.form.get("price", 50))
        new_status = request.form.get("status")
        for p in panels:
            if p["id"] == pid:
                diff = new_price - p["price"]
                p["price"] = new_price
                p["status"] = new_status
                if p["pkgs"]:
                    p["pkgs"][0]["p"] = new_price
    save_panels(panels)
    return render_template("admin.html", logged_in=True, orders=load_orders()[::-1], panels=panels, pw=ADMIN_PASS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
