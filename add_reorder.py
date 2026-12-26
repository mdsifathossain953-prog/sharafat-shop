with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

move_route = """@app.route("/admin/move_panel", methods=["POST"])
def move_panel():
    if request.form.get("pw") != ADMIN_PASS:
        return redirect(url_for("admin"))
    panels = get_panels()
    pid = request.form.get("pid")
    direction = request.form.get("dir")
    idx = next((i for i, p in enumerate(panels) if p["id"] == pid), -1)
    if idx != -1:
        if direction == "up" and idx > 0:
            panels[idx], panels[idx - 1] = panels[idx - 1], panels[idx]
            write_json("panels.json", panels)
        elif direction == "down" and idx < len(panels) - 1:
            panels[idx], panels[idx + 1] = panels[idx + 1], panels[idx]
            write_json("panels.json", panels)
    return redirect(url_for("admin"))

@app.route("/admin/edit_panel", methods=["POST"])"""

assert '@app.route("/admin/move_panel"' not in code, "Already added"
code = code.replace('@app.route("/admin/edit_panel", methods=["POST"])', move_route)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

target_box = """        {% for p in panels %}
        <div class="box">"""

new_box = """        {% for p in panels %}
        <div class="box">
            <div style="display:flex; justify-content:space-between; align-items:center; background:#0f172a; padding:6px 10px; border-radius:8px; margin-bottom:8px; border:1px solid #334155;">
                <span style="font-size:12px; font-weight:bold; color:#38bdf8;">Serial #{{ loop.index }}</span>
                <div style="display:flex; gap:6px;">
                    <form action="/admin/move_panel" method="POST" style="margin:0;">
                        <input type="hidden" name="pw" value="{{ pw }}">
                        <input type="hidden" name="pid" value="{{ p.id }}">
                        <input type="hidden" name="dir" value="up">
                        <button type="submit" style="background:#334155; color:white; border:none; padding:5px 10px; border-radius:6px; font-size:11px; font-weight:bold; cursor:pointer;">⬆️ Up</button>
                    </form>
                    <form action="/admin/move_panel" method="POST" style="margin:0;">
                        <input type="hidden" name="pw" value="{{ pw }}">
                        <input type="hidden" name="pid" value="{{ p.id }}">
                        <input type="hidden" name="dir" value="down">
                        <button type="submit" style="background:#334155; color:white; border:none; padding:5px 10px; border-radius:6px; font-size:11px; font-weight:bold; cursor:pointer;">⬇️ Down</button>
                    </form>
                </div>
            </div>"""

assert target_box in adm, "panels loop not found"
adm = adm.replace(target_box, new_box, 1)

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ Panel serial ordering (Up/Down) added!")
