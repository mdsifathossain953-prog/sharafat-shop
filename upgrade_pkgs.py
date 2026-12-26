with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_add = '''@app.route("/admin/add_panel", methods=["POST"])
def add_panel():
    if request.form.get("pw") != ADMIN_PASS: return redirect(url_for("admin"))
    panels = get_panels()
    title = request.form.get("title")
    p1 = int(request.form.get("p1", 50))
    img = request.form.get("img").strip() or f"https://placehold.co{title.replace(' ', '+')}"
    panels.append({"id": "p" + str(random.randint(100, 999)), "title": title, "cat": request.form.get("cat"), "price": p1, "disc": "", "status": "BUY", "img": img, "setup": "অ্যাপ ইনস্টল করে আপনার Key বসান।", "apk": True, "pkgs": [{"n": "1 Day", "p": p1}, {"n": "7 Days", "p": int(request.form.get("p7", 200))}, {"n": "30 Days", "p": int(request.form.get("p30", 500))}]})
    write_json("panels.json", panels)
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)'''

new_add = '''def parse_pkgs(raw_text, fallback_price):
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
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)'''

old_edit = '''@app.route("/admin/edit_panel", methods=["POST"])
def edit_panel():
    if request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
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
                if p["pkgs"]:
                    p["pkgs"][0]["p"] = new_p
    write_json("panels.json", panels)
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)'''

new_edit = '''@app.route("/admin/edit_panel", methods=["POST"])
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
    return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)'''

assert old_add in code and old_edit in code, "Could not match routes"
code = code.replace(old_add, new_add).replace(old_edit, new_edit)
with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    admin_html = f.read()

start_p = admin_html.find('<div id="sec-panels"')
end_p = admin_html.find('<script>')

new_tabs_html = """<div id="sec-panels" class="sec">
        {% for p in panels %}
        <div class="box">
            <form action="/admin/edit_panel" method="POST">
                <input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="pid" value="{{ p.id }}">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                    <strong style="color:#facc15;">{{ p.title }} ({{ p.cat }})</strong>
                    <select name="status" style="width:auto; padding:5px 8px; margin:0;"><option value="BUY" {% if p.status == 'BUY' %}selected{% endif %}>BUY NOW</option><option value="MAINT" {% if p.status == 'MAINT' %}selected{% endif %}>MAINTENANCE</option></select>
                </div>
                <small style="color:#94a3b8; display:block; margin-top:4px;">প্যাকেজ ও দাম (প্রতি লাইনে লিখুন — যেমন: 10 Hours: 50)</small>
                <textarea name="pkgs_text" rows="4" style="width:100%; padding:8px; margin:6px 0; border-radius:8px; border:1px solid #475569; background:#0f172a; color:#4ade80; font-size:12px; font-family:monospace;" required>{% for pk in p.pkgs %}{{ pk.n }}: {{ pk.p }}
{% endfor %}</textarea>
                <small style="color:#94a3b8;">ছবির লিংক (পরিবর্তন করতে চাইলে দিন):</small>
                <input type="text" name="img" value="{{ p.img }}" placeholder="ছবির লিংক">
                <div style="display:grid; grid-template-columns: 2fr 1fr; gap:8px; margin-top:6px;">
                    <button type="submit" name="action" value="save" class="sm-btn" style="background:#2563eb; padding:10px;">💾 Save Changes</button>
                    <button type="submit" name="action" value="delete" class="sm-btn" style="background:#dc2626; padding:10px;">🗑️ Delete</button>
                </div>
            </form>
        </div>
        {% endfor %}
    </div>

    <div id="sec-add" class="sec">
        <div class="box">
            <h3 style="margin-bottom:8px;">➕ নতুন প্যানেল যোগ করুন</h3>
            <form action="/admin/add_panel" method="POST">
                <input type="hidden" name="pw" value="{{ pw }}">
                <input type="text" name="title" placeholder="প্যানেলের নাম (যেমন: VIP PANEL)" required>
                <select name="cat"><option value="ROOT">ROOT</option><option value="NON ROOT">NON ROOT</option><option value="COUPON">COUPON</option></select>
                <small style="color:#94a3b8; display:block; margin-top:6px;">সময়সীমা ও দাম লিখুন (প্রতি লাইনে একটি করে):</small>
                <textarea name="pkgs_text" rows="4" style="width:100%; padding:8px; margin:6px 0; border-radius:8px; border:1px solid #475569; background:#0f172a; color:#4ade80; font-size:12px; font-family:monospace;" required>1 Hour: 20
3 Hours: 40
10 Hours: 80
10 Days: 300</textarea>
                <input type="text" name="img" placeholder="ছবির লিংক (ঐচ্ছিক)">
                <button type="submit" class="btn">পাবলিশ করুন</button>
            </form>
        </div>
    </div>

    """

admin_html = admin_html[:start_p] + new_tabs_html + admin_html[end_p:]
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(admin_html)
print("✅ Custom validity & package editor ready!")
