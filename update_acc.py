with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

start = html.find('<div id="tab-account" class="page-section">')
end = html.find('<a href="https://wa.me')

new_acc = """<div id="tab-account" class="page-section">
        {% if user %}
        <div style="background:linear-gradient(135deg,#0f7a1c,#16a34a); color:white; padding:18px; border-radius:16px; display:flex; align-items:center; gap:14px; margin-bottom:12px;">
            <div style="width:54px; height:54px; border-radius:50%; background:white; color:#16a34a; display:flex; align-items:center; justify-content:center; font-size:28px; position:relative;">👤<span style="position:absolute; bottom:-2px; right:-2px; background:#16a34a; color:white; border:2px solid white; border-radius:50%; font-size:10px; padding:2px;">📷</span></div>
            <div>
                <h3 style="font-size:17px; line-height:1.3;">Hello,<br>{{ user.name | upper }}</h3>
                <small style="opacity:0.9;">Member since Dec 2026</small>
            </div>
        </div>

        <div class="card-box" style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <div style="font-size:11px; font-weight:bold; color:#64748b; letter-spacing:0.5px;">AVAILABLE BALANCE</div>
                <div style="font-size:24px; font-weight:900; color:#0f172a; margin-top:4px;">{{ user.balance }}৳ <span style="font-size:12px; font-weight:bold; color:#64748b;">BDT</span></div>
            </div>
            <button onclick="location.reload()" style="width:38px; height:38px; border-radius:50%; border:none; background:#dcfce7; color:#16a34a; font-size:18px; cursor:pointer;">🔄</button>
        </div>

        <div style="display:grid; grid-template-columns: 1fr 1fr; gap:10px; margin-bottom:12px;">
            <div class="card-box" style="text-align:center; margin:0; padding:16px 8px;">
                <div style="font-size:24px; font-weight:900; color:#16a34a;">{{ orders|length }}</div>
                <div style="font-size:10px; font-weight:bold; color:#64748b; margin-top:4px;">TOTAL ORDERS</div>
            </div>
            <div class="card-box" style="text-align:center; margin:0; padding:16px 8px;">
                <div style="font-size:24px; font-weight:900; color:#16a34a;">{{ user.spent | default(0) }}৳</div>
                <div style="font-size:10px; font-weight:bold; color:#64748b; margin-top:4px;">TOTAL SPENT</div>
            </div>
        </div>

        {% set sp = user.spent | default(0) %}
        {% set pct = (sp / 200 * 100) if sp < 200 else 100 %}
        <div style="background:linear-gradient(145deg,#334155,#1e293b); color:white; border-radius:16px; padding:16px; margin-bottom:12px;">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
                <div style="display:flex; align-items:center; gap:10px;">
                    <div style="width:38px; height:38px; border-radius:10px; background:rgba(255,255,255,0.1); display:flex; align-items:center; justify-content:center; font-size:18px;">🌱</div>
                    <div><div style="font-size:10px; color:#cbd5e1; font-weight:bold;">YOUR LEVEL</div><div style="font-size:16px; font-weight:bold;">{% if sp >= 10000 %}Reseller Level 5{% elif sp >= 5000 %}Reseller Level 4{% elif sp >= 2000 %}Reseller Level 3{% elif sp >= 500 %}Reseller Level 2{% elif sp >= 200 %}Reseller Level 1{% else %}Starter{% endif %}</div></div>
                </div>
                <span style="background:rgba(255,255,255,0.15); padding:4px 10px; border-radius:12px; font-size:10px; font-weight:bold;">UNLOCKED</span>
            </div>
            <div style="display:flex; justify-content:space-between; font-size:11px; color:#cbd5e1; margin-bottom:4px;">
                <span>Total Spent {{ sp }}৳</span><span>Target: 200৳</span>
            </div>
            <div style="width:100%; height:6px; background:rgba(255,255,255,0.15); border-radius:4px; overflow:hidden; margin-bottom:10px;">
                <div style="width:{{ pct }}%; height:100%; background:#22c55e;"></div>
            </div>
            <div style="background:rgba(0,0,0,0.25); padding:8px 10px; border-radius:8px; font-size:11px; color:#e2e8f0; margin-bottom:10px;">
                ⚡ Spend more to unlock Reseller Levels and get up to <b>30% off</b> on level products.
            </div>
            <div style="display:grid; grid-template-columns: 1fr 1fr; gap:8px;">
                <div style="background:rgba(255,255,255,0.08); padding:8px; border-radius:8px; font-size:11px;">{% if sp >= 200 %}🔓{% else %}🔒{% endif %} <b>Reseller Level 1</b><br><small style="color:#cbd5e1;">200৳+ spent</small></div>
                <div style="background:rgba(255,255,255,0.08); padding:8px; border-radius:8px; font-size:11px;">{% if sp >= 500 %}🔓{% else %}🔒{% endif %} <b>Reseller Level 2</b><br><small style="color:#cbd5e1;">500৳+ spent</small></div>
                <div style="background:rgba(255,255,255,0.08); padding:8px; border-radius:8px; font-size:11px;">{% if sp >= 2000 %}🔓{% else %}🔒{% endif %} <b>Reseller Level 3</b><br><small style="color:#cbd5e1;">2000৳+ spent</small></div>
                <div style="background:rgba(255,255,255,0.08); padding:8px; border-radius:8px; font-size:11px;">{% if sp >= 5000 %}🔓{% else %}🔒{% endif %} <b>Reseller Level 4</b><br><small style="color:#cbd5e1;">5000৳+ spent</small></div>
                <div style="background:rgba(255,255,255,0.08); padding:8px; border-radius:8px; font-size:11px;">{% if sp >= 10000 %}🔓{% else %}🔒{% endif %} <b>Reseller Level 5</b><br><small style="color:#cbd5e1;">10000৳+ spent</small></div>
            </div>
        </div>

        <div class="card-box">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                <div style="display:flex; align-items:center; gap:10px;">
                    <div style="width:36px; height:36px; border-radius:50%; background:#dcfce7; color:#16a34a; display:flex; align-items:center; justify-content:center; font-size:18px;">👤</div>
                    <strong style="font-size:15px;">Referral<br>Program</strong>
                </div>
                <span style="background:#0f7a1c; color:white; padding:5px 12px; border-radius:14px; font-size:11px; font-weight:bold;">5%<br>Bonus</span>
            </div>
            <div style="display:flex; gap:6px; margin-bottom:12px;">
                <input type="text" id="refLink" value="https://onrender.com{{ user.phone }}" readonly style="margin:0; font-size:11px; background:#f8fafc;">
                <button type="button" onclick="navigator.clipboard.writeText(document.getElementById('refLink').value); alert('Referral Link কপি হয়েছে!')" style="background:#0f7a1c; color:white; border:none; padding:0 14px; border-radius:8px; font-weight:bold; font-size:12px; cursor:pointer;">📋 Copy</button>
            </div>
            <strong style="font-size:13px;">Bonus History</strong>
            <p style="text-align:center; color:#94a3b8; font-size:12px; padding:14px 0;">No bonus earned yet</p>
        </div>

        <a href="/logout" style="display:block; text-align:center; background:#dc2626; color:white; padding:12px; border-radius:10px; text-decoration:none; font-weight:bold; margin-top:8px;">🚪 Logout</a>
        {% else %}
        <div class="card-box">
            <h3 style="margin-bottom:8px;">🔑 Login করুন</h3>
            <form action="/auth" method="POST">
                <input type="hidden" name="action" value="login">
                <input type="tel" name="phone" placeholder="মোবাইল নম্বর" required>
                <input type="password" name="password" placeholder="পাসওয়ার্ড" required>
                <button type="submit" class="big-btn">Login</button>
            </form>
        </div>
        <div class="card-box">
            <h3 style="margin-bottom:8px;">📝 নতুন অ্যাকাউন্ট খুলুন (Sign Up)</h3>
            <form action="/auth" method="POST">
                <input type="hidden" name="action" value="register">
                <input type="text" name="name" placeholder="আপনার পুরো নাম" required>
                <input type="tel" name="phone" placeholder="মোবাইল নম্বর" required>
                <input type="password" name="password" placeholder="নতুন পাসওয়ার্ড দিন" required>
                <button type="submit" class="big-btn" style="background:#2563eb;">Create Account</button>
            </form>
        </div>
        {% endif %}
    </div>

    """

if start != -1 and end != -1:
    html = html[:start] + new_acc + html[end:]
    with open("templates/index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ Premium Account UI updated!")
