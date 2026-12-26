with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_status = '''    else:
        for o in orders:
            if o["serial"] == request.form.get("serial"): o["status"] = request.form.get("status")'''

new_status = '''    else:
        key_val = request.form.get("delivery_key", "").strip()
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")
                if key_val:
                    o["key"] = key_val'''

assert old_status in code, "order_status not found in app.py"
code = code.replace(old_status, new_status)
with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    admin_html = f.read()

old_admin_ord = '''        {% for o in orders %}
        <div class="box">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><strong style="color:#38bdf8;">{{ o.product }}</strong><span class="badge {{ o.status }}">{{ o.status }}</span></div>
            <div style="font-size:12px; color:#cbd5e1;">Serial: <b>#{{ o.serial }}</b> | {{ o.user }} | <b>{{ o.price }}৳</b></div>
            <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:5px; margin-top:8px;">
                <form action="/admin/order_status" method="POST"><input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="serial" value="{{ o.serial }}"><input type="hidden" name="status" value="SUCCESS"><button class="sm-btn" style="background:#16a34a;">✔</button></form>
                <form action="/admin/order_status" method="POST"><input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="serial" value="{{ o.serial }}"><input type="hidden" name="status" value="PENDING"><button class="sm-btn" style="background:#d97706;">⏳</button></form>
                <form action="/admin/order_status" method="POST"><input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="serial" value="{{ o.serial }}"><input type="hidden" name="status" value="CLOSED"><button class="sm-btn" style="background:#dc2626;">✖</button></form>
                <form action="/admin/order_status" method="POST"><input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="serial" value="{{ o.serial }}"><input type="hidden" name="status" value="DELETE"><button class="sm-btn" style="background:#475569;">🗑️</button></form>
            </div>
        </div>'''

new_admin_ord = '''        {% for o in orders %}
        <div class="box">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><strong style="color:#38bdf8;">{{ o.product }}</strong><span class="badge {{ o.status }}">{{ o.status }}</span></div>
            <div style="font-size:12px; color:#cbd5e1; margin-bottom:6px;">Serial: <b>#{{ o.serial }}</b> | {{ o.user }} | <b>{{ o.price }}৳</b></div>
            <form action="/admin/order_status" method="POST">
                <input type="hidden" name="pw" value="{{ pw }}">
                <input type="hidden" name="serial" value="{{ o.serial }}">
                <input type="text" name="delivery_key" value="{{ o.key | default('') }}" placeholder="🔑 এখানে প্যানেলের Key / Code বসান..." style="background:#0f172a; border:1px solid #38bdf8; color:#4ade80; font-family:monospace;">
                <div style="display:grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap:5px; margin-top:4px;">
                    <button type="submit" name="status" value="SUCCESS" class="sm-btn" style="background:#16a34a;">✔ Send Key</button>
                    <button type="submit" name="status" value="PENDING" class="sm-btn" style="background:#d97706;">⏳</button>
                    <button type="submit" name="status" value="CLOSED" class="sm-btn" style="background:#dc2626;">✖</button>
                    <button type="submit" name="status" value="DELETE" class="sm-btn" style="background:#475569;">🗑️</button>
                </div>
            </form>
        </div>'''

assert old_admin_ord in admin_html, "admin order block not found"
admin_html = admin_html.replace(old_admin_ord, new_admin_ord)
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(admin_html)

with open("templates/index.html", "r", encoding="utf-8") as f:
    idx_html = f.read()

old_mykey = '''        {% for o in orders %}
        <div class="card-box">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><strong>{{ o.product }}</strong><span style="background:#fef3c7; color:#b45309; padding:2px 8px; border-radius:8px; font-size:11px; font-weight:bold;">{{ o.status }}</span></div>
            <div style="font-size:12px; color:#475569;">Serial: <b>#{{ o.serial }}</b> | {{ o.time }} | Paid: <b>{{ o.price }}৳</b></div>
        </div>'''

new_mykey = '''        {% for o in orders %}
        <div class="card-box">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><strong>{{ o.product }}</strong><span style="background:{% if o.status == 'SUCCESS' %}#dcfce7; color:#166534{% elif o.status == 'CLOSED' %}#fee2e2; color:#991b1b{% else %}#fef3c7; color:#b45309{% endif %}; padding:2px 8px; border-radius:8px; font-size:11px; font-weight:bold;">{{ o.status }}</span></div>
            <div style="font-size:12px; color:#475569;">Serial: <b>#{{ o.serial }}</b> | {{ o.time }} | Paid: <b>{{ o.price }}৳</b></div>
            {% if o.key %}
            <div style="margin-top:8px; background:#f0fdf4; border:1.5px dashed #16a34a; padding:8px 10px; border-radius:8px; display:flex; justify-content:space-between; align-items:center;">
                <code style="font-size:13px; font-weight:bold; color:#15803d; word-break:break-all;">{{ o.key }}</code>
                <button type="button" onclick="navigator.clipboard.writeText('{{ o.key }}'); alert('Key কপি হয়েছে!')" style="background:#16a34a; color:white; border:none; padding:5px 10px; border-radius:6px; font-size:11px; font-weight:bold; cursor:pointer; margin-left:8px;">📋 Copy</button>
            </div>
            {% endif %}
        </div>'''

assert old_mykey in idx_html, "index mykey block not found"
idx_html = idx_html.replace(old_mykey, new_mykey)
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(idx_html)

print("✅ Key delivery box added to Admin & My Key!")
