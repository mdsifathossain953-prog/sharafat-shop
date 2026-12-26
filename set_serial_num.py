with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

s_mv = code.find('@app.route("/admin/move_panel"')
e_mv = code.find('@app.route("/admin/edit_panel"')

new_move = """@app.route("/admin/move_panel", methods=["POST"])
def move_panel():
    if request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    idx = next((i for i, p in enumerate(panels) if p["id"] == pid), -1)
    if idx != -1:
        try:
            pos = int(request.form.get("pos", idx + 1)) - 1
            pos = max(0, min(pos, len(panels) - 1))
            item = panels.pop(idx)
            panels.insert(pos, item)
            write_json("panels.json", panels)
        except Exception:
            pass
    return redirect(url_for("admin"))

"""

assert s_mv != -1 and e_mv != -1, "move_panel route not found"
code = code[:s_mv] + new_move + code[e_mv:]

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

s_box = adm.find('<div style="display:flex; justify-content:space-between; align-items:center; background:#0f172a;')
e_box = adm.find('<form action="/admin/edit_panel"', s_box)

new_serial_ui = """<div style="display:flex; justify-content:space-between; align-items:center; background:#0f172a; padding:6px 10px; border-radius:8px; margin-bottom:8px; border:1px solid #334155;">
                <span style="font-size:12px; font-weight:bold; color:#38bdf8;">Current Serial: #{{ loop.index }}</span>
                <form action="/admin/move_panel" method="POST" style="display:flex; align-items:center; gap:6px; margin:0;">
                    <input type="hidden" name="pw" value="{{ pw }}">
                    <input type="hidden" name="pid" value="{{ p.id }}">
                    <input type="number" name="pos" value="{{ loop.index }}" min="1" max="{{ panels|length }}" style="width:58px; padding:5px; margin:0; text-align:center; font-weight:bold; border-color:#38bdf8;">
                    <button type="submit" style="background:#16a34a; color:white; border:none; padding:6px 12px; border-radius:6px; font-size:11px; font-weight:bold; cursor:pointer;">✔ Set</button>
                </form>
            </div>
            """

assert s_box != -1 and e_box != -1, "serial UI block not found"
adm = adm[:s_box] + new_serial_ui + adm[e_box:]

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ Direct Serial Number input added!")
