with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

if 'u.get("banned")' not in code:
    code = code.replace(
        'if u and u["password"] == password:',
        'if u and u["password"] == password:\n        if u.get("banned"):\n            return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))'
    )
    code = code.replace(
        'user = users.get(phone) if phone else None',
        'user = users.get(phone) if phone else None\n    if user and user.get("banned"):\n        session.pop("user_phone", None)\n        return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))'
    )

if '@app.route("/admin/user_action"' not in code:
    user_route = '''@app.route("/admin/user_action", methods=["POST"])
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

@app.route("/admin/order_status"'''
    code = code.replace('@app.route("/admin/order_status"', user_route, 1)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

if 'id="sec-users"' not in adm:
    adm = adm.replace('grid-template-columns: repeat(3, 1fr);', 'grid-template-columns: repeat(4, 1fr);')
    adm = adm.replace(
        '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add</button>',
        '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add</button>\n        <button class="tab-btn" onclick="showTab(\'users\', this)">👥 Users ({{ users|length }})</button>'
    )
    adm = adm.replace(
        '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add Panel</button>',
        '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add Panel</button>\n        <button class="tab-btn" onclick="showTab(\'users\', this)">👥 Users ({{ users|length }})</button>'
    )

    users_block = """<div id="sec-users" class="sec">
        <div class="box">
            <input type="text" id="userSearch" onkeyup="filterUsers()" placeholder="🔍 নাম বা মোবাইল নম্বর লিখে সার্চ করুন..." style="border-color:#38bdf8; margin:0;">
        </div>
        {% for ph, u in users.items() %}
        <div class="box user-card" data-search="{{ u.name | lower }} {{ ph }}">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                <strong style="color:#38bdf8; font-size:15px;">👤 {{ u.name }}</strong>
                {% if u.banned %}
                <span class="badge CLOSED">🚫 BANNED</span>
                {% else %}
                <span class="badge SUCCESS">✔ ACTIVE</span>
                {% endif %}
            </div>
            <div style="font-size:12px; color:#cbd5e1; line-height:1.6; margin-bottom:8px;">
                Phone: <b>{{ ph }}</b> | Gmail: <b>{{ u.gmail | default('N/A') }}</b><br>
                Balance: <b style="color:#4ade80; font-size:14px;">{{ u.balance }}৳</b> | Spent: <b>{{ u.spent | default(0) }}৳</b>
            </div>
            <form action="/admin/user_action" method="POST" style="display:flex; gap:6px; align-items:center;">
                <input type="hidden" name="pw" value="{{ pw }}">
                <input type="hidden" name="phone" value="{{ ph }}">
                <input type="number" name="balance" value="{{ u.balance }}" style="margin:0; padding:8px; width:95px;" required>
                <button type="submit" name="act" value="save_bal" class="sm-btn" style="background:#2563eb; padding:9px;">💾 Set Tk</button>
                {% if u.banned %}
                <button type="submit" name="act" value="unban" class="sm-btn" style="background:#16a34a; padding:9px;">🔓 Unban</button>
                {% else %}
                <button type="submit" name="act" value="ban" class="sm-btn" style="background:#dc2626; padding:9px;">🚫 Ban</button>
                {% endif %}
            </form>
        </div>
        {% else %}
        <p style="text-align:center; color:#94a3b8;">এখনো কোনো রেজিস্টার্ড ইউজার নেই।</p>
        {% endfor %}
    </div>

    <script>
        function filterUsers() {
            let q = document.getElementById('userSearch').value.toLowerCase();
            document.querySelectorAll('.user-card').forEach(c => {
                c.style.display = c.getAttribute('data-search').includes(q) ? 'block' : 'none';
            });
        }
"""
    adm = adm.replace('<script>', users_block, 1)

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ User Search, Balance & Ban/Unban added!")
