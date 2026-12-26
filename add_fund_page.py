with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

if "import random" not in code:
    code = "import random\n" + code

old_admin_route = '''@app.route("/admin", methods=["GET", "POST"])
def admin():
    err = None
    if request.method == "POST":
        if request.form.get("password") == ADMIN_PASS:
            return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=get_panels(), users=read_json("users.json", {}), pw=ADMIN_PASS)
        err = "Wrong Password!"
    return render_template("admin.html", logged_in=False, error=err)'''

new_admin_route = '''@app.route("/admin", methods=["GET", "POST"])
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
    return render_template("admin_funds.html", logged_in=True, deposits=read_json("deposits.json", [])[::-1], users=read_json("users.json", {}), pw=ADMIN_PASS)'''

assert old_admin_route in code, "Admin route not found"
code = code.replace(old_admin_route, new_admin_route)

old_dep_act = '''    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=deps[::-1], panels=get_panels(), users=users, pw=ADMIN_PASS)'''
new_dep_act = '''    return redirect(url_for("admin_funds"))'''
code = code.replace(old_dep_act, new_dep_act)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    admin_html = f.read()

nav_banner = '''<div class="header">🛡️ SHARAFAT ADMIN PANEL</div>
    {% if logged_in %}
    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:8px; margin-bottom:12px;">
        <a href="/admin" style="background:#2563eb; color:white; text-align:center; padding:10px; border-radius:10px; text-decoration:none; font-weight:bold; font-size:12px;">📦 Panel Orders</a>
        <a href="/admin/funds" style="background:#d97706; color:white; text-align:center; padding:10px; border-radius:10px; text-decoration:none; font-weight:bold; font-size:12px;">💰 Add Fund Page ({{ pending_deps | default(0) }}) ➔</a>
    </div>
    {% endif %}'''

admin_html = admin_html.replace('<div class="header">🛡️ SHARAFAT ADMIN APP</div>', nav_banner)
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(admin_html)

funds_page_html = """<!DOCTYPE html>
<html lang="bn">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Add Fund Requests - Admin</title>
    <style>
        * { box-sizing: border-box; font-family: Arial, sans-serif; margin: 0; padding: 0; }
        body { background: #0f172a; color: #f8fafc; padding: 12px; padding-bottom: 40px; }
        .header { background: #d97706; padding: 14px; border-radius: 12px; text-align: center; font-weight: bold; font-size: 16px; margin-bottom: 12px; }
        .box { background: #1e293b; padding: 14px; border-radius: 12px; margin-bottom: 12px; border: 1px solid #334155; }
        input { width: 100%; padding: 10px; margin: 6px 0; border-radius: 8px; border: 1px solid #475569; background: #0f172a; color: white; font-size: 13px; }
        .btn { width: 100%; padding: 11px; border: none; border-radius: 8px; background: #16a34a; color: white; font-weight: bold; font-size: 14px; cursor: pointer; margin-top: 6px; }
        .badge { padding: 3px 8px; border-radius: 6px; font-size: 10px; font-weight: bold; }
        .PENDING { background: #fef08a; color: #854d0e; }
        .APPROVED { background: #bbf7d0; color: #166534; }
        .REJECTED { background: #fecaca; color: #991b1b; }
        .sm-btn { padding: 10px 4px; border: none; border-radius: 8px; font-weight: bold; font-size: 12px; color: white; cursor: pointer; width: 100%; }
    </style>
</head>
<body>
    <div class="header">💰 ADD FUND REQUESTS (DEPOSITS)</div>
    {% if not logged_in %}
    <div class="box" style="max-width:350px; margin:40px auto; text-align:center;">
        <h3>অ্যাডমিন লগইন</h3>
        {% if error %}<p style="color:#f87171; font-size:13px; margin-top:6px;">{{ error }}</p>{% endif %}
        <form method="POST">
            <input type="password" name="password" placeholder="অ্যাডমিন পাসওয়ার্ড দিন" required>
            <button type="submit" class="btn">লগইন করুন</button>
        </form>
    </div>
    {% else %}
    <div style="display:grid; grid-template-columns: 1fr 1fr; gap:8px; margin-bottom:14px;">
        <a href="/admin" style="background:#2563eb; color:white; text-align:center; padding:10px; border-radius:10px; text-decoration:none; font-weight:bold; font-size:12px;">⬅ Panel Orders পেজ</a>
        <a href="/admin/funds" style="background:#16a34a; color:white; text-align:center; padding:10px; border-radius:10px; text-decoration:none; font-weight:bold; font-size:12px;">🔄 Refresh List</a>
    </div>

    {% for d in deposits %}
    <div class="box">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
            <strong style="color:#4ade80; font-size:16px;">+{{ d.amount }}৳ (Add Fund)</strong>
            <span class="badge {{ d.status }}">{{ d.status }}</span>
        </div>
        <div style="font-size:12px; color:#cbd5e1; line-height:1.7;">
            Request ID: <b>#{{ d.id }}</b> | {{ d.time }}<br>
            User Phone: <b style="color:#38bdf8;">{{ d.phone }}</b><br>
            bKash TrxID: <b style="color:#facc15; font-size:14px;">{{ d.trxid }}</b>
        </div>
        {% if d.status == 'PENDING' %}
        <div style="display:grid; grid-template-columns: 1fr 1fr; gap:8px; margin-top:10px;">
            <form action="/admin/deposit_action" method="POST">
                <input type="hidden" name="pw" value="{{ pw }}">
                <input type="hidden" name="did" value="{{ d.id }}">
                <input type="hidden" name="act" value="APPROVE">
                <button class="sm-btn" style="background:#16a34a;">✔ APPROVE টাকা দিন</button>
            </form>
            <form action="/admin/deposit_action" method="POST">
                <input type="hidden" name="pw" value="{{ pw }}">
                <input type="hidden" name="did" value="{{ d.id }}">
                <input type="hidden" name="act" value="REJECT">
                <button class="sm-btn" style="background:#dc2626;">✖ REJECT</button>
            </form>
        </div>
        {% endif %}
    </div>
    {% else %}
    <div class="box" style="text-align:center; color:#94a3b8;">এখনো কোনো Add Fund রিকোয়েস্ট আসেনি।</div>
    {% endfor %}
    {% endif %}
</body>
</html>"""

with open("templates/admin_funds.html", "w", encoding="utf-8") as f:
    f.write(funds_page_html)

print("✅ Separate Add Fund Admin Page created!")
