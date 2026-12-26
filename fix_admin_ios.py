with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

target_render = 'return render_template("admin.html", logged_in=True, orders=read_json("orders.json", [])[::-1], deposits=read_json("deposits.json", [])[::-1], panels=panels, users=read_json("users.json", {}), pw=ADMIN_PASS)'
code = code.replace(target_render, 'return redirect(url_for("admin"))')

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

if '<option value="IOS">' not in adm:
    adm = adm.replace(
        '<option value="NON ROOT">NON ROOT</option>',
        '<option value="NON ROOT">NON ROOT</option>\n                    <option value="IOS">IOS / IPHONE</option>'
    )

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

with open("templates/index.html", "r", encoding="utf-8") as f:
    idx = f.read()

if "filterCards('IOS'" not in idx:
    idx = idx.replace(
        '<button class="filter-btn" onclick="filterCards(\'ROOT\', this)">ROOT</button>',
        '<button class="filter-btn" onclick="filterCards(\'ROOT\', this)">ROOT</button>\n            <button class="filter-btn" onclick="filterCards(\'IOS\', this)">IOS / IPHONE</button>'
    )

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(idx)

print("✅ Admin PRG redirect & IOS category updated!")
