with open("templates/admin.html", "r", encoding="utf-8") as f:
    admin_html = f.read()

start_o = admin_html.find('<div id="sec-orders"')
end_o = admin_html.find('<div id="sec-panels"')

new_orders_sec = """<div id="sec-orders" class="sec">
        {% for o in orders %}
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
        </div>
        {% else %}<p style="text-align:center; color:#94a3b8;">কোনো অর্ডার নেই।</p>{% endfor %}
    </div>

    """

assert start_o != -1 and end_o != -1, "sec-orders not found"
admin_html = admin_html[:start_o] + new_orders_sec + admin_html[end_o:]
with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(admin_html)

with open("templates/index.html", "r", encoding="utf-8") as f:
    idx_html = f.read()

start_k = idx_html.find('<div id="tab-mykey"')
end_k = idx_html.find('<div id="tab-account"')

new_mykey_sec = """<div id="tab-mykey" class="page-section">
        <h3 style="margin-bottom:10px;">🎛️ My Orders & Keys</h3>
        {% for o in orders %}
        <div class="card-box">
            <div style="display:flex; justify-content:space-between; margin-bottom:6px;"><strong>{{ o.product }}</strong><span style="background:{% if o.status == 'SUCCESS' %}#dcfce7; color:#166534{% elif o.status == 'CLOSED' %}#fee2e2; color:#991b1b{% else %}#fef3c7; color:#b45309{% endif %}; padding:2px 8px; border-radius:8px; font-size:11px; font-weight:bold;">{{ o.status }}</span></div>
            <div style="font-size:12px; color:#475569;">Serial: <b>#{{ o.serial }}</b> | {{ o.time }} | Paid: <b>{{ o.price }}৳</b></div>
            {% if o.key %}
            <div style="margin-top:8px; background:#f0fdf4; border:1.5px dashed #16a34a; padding:8px 10px; border-radius:8px; display:flex; justify-content:space-between; align-items:center;">
                <code style="font-size:13px; font-weight:bold; color:#15803d; word-break:break-all;">{{ o.key }}</code>
                <button type="button" onclick="navigator.clipboard.writeText('{{ o.key }}'); alert('Key কপি হয়েছে!')" style="background:#16a34a; color:white; border:none; padding:5px 10px; border-radius:6px; font-size:11px; font-weight:bold; cursor:pointer; margin-left:8px;">📋 Copy</button>
            </div>
            {% endif %}
        </div>
        {% else %}<div class="card-box" style="text-align:center; color:#64748b;">কোনো অর্ডার নেই।</div>{% endfor %}
    </div>

    """

assert start_k != -1 and end_k != -1, "tab-mykey not found"
idx_html = idx_html[:start_k] + new_mykey_sec + idx_html[end_k:]
with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(idx_html)

print("✅ Key delivery UI updated cleanly!")
