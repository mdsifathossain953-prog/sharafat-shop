with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_login_chk = '''    u = users.get(phone)
    if u and u["password"] == password:
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ লগইন সফল হয়েছে!"))'''

new_login_chk = '''    u = users.get(phone)
    if u and u["password"] == password:
        if u.get("banned"):
            return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি অ্যাডমিন কর্তৃক ব্যান (Ban) করা হয়েছে!"))
        session["user_phone"] = phone
        return redirect(url_for("home", msg="✅ লগইন সফল হয়েছে!"))'''

assert old_login_chk in code, "Login block not found"
code = code.replace(old_login_chk, new_login_chk)

old_home_chk = '''    phone = session.get("user_phone")
    user = users.get(phone) if phone else None'''

new_home_chk = '''    phone = session.get("user_phone")
    user = users.get(phone) if phone else None
    if user and user.get("banned"):
        session.pop("user_phone", None)
        return redirect(url_for("home", err="🚫 আপনার অ্যাকাউন্টটি ব্যান (Ban) করা হয়েছে!"))'''

assert old_home_chk in code, "Home user block not found"
code = code.replace(old_home_chk, new_home_chk)

user_action_route = '''@app.route("/admin/user_action", methods=["POST"])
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

@app.route("/admin/order_status", methods=["POST"])'''

assert '@app.route("/admin/user_action"' not in code, "Already added"
code = code.replace('@app.route("/admin/order_status", methods=["POST"])', user_action_route)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

adm = adm.replace('grid-template-columns: repeat(4, 1fr);', 'grid-template-columns: repeat(5, 1fr);')
adm = adm.replace(
    '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add</button>',
    '<button class="tab-btn" onclick="showTab(\'add\', this)">➕ Add</button>\n        <button class="tab-btn" onclick="showTab(\'users\', this)">👥 Users ({{ users|length }})</button>'
)

users_sec_html = """<div id="sec-users" class="sec">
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
                <input type="number" name="balance" value="{{ u.balance }}" style="margin:0; padding:8px; width:100px;" required>
                <button type="submit" name="act" value="save_bal" class="sm-btn" style="background:#2563eb; padding:9px;">💾 Set Tk</button>
                {% if u.banned %}
                <button type="submit" name="act" value="unban" class="sm-btn" style="background:#16a34a; padding:9px;">🔓 Unban</button>
                {% else %}
                <button type="submit" name="act" value="ban" class="sm-btn" style="background:#dc2626; padding:9px;" onclick="return confirm('এই ইউজারকে ব্যান করবেন?')">🚫 Ban</button>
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

adm = adm.replace('<script>', users_sec_html)
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ Admin Users search, balance control & Ban system added!")
