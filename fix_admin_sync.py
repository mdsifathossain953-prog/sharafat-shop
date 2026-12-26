with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_bg = """def _bg_push(fn, raw):"""
new_bg = """_GH_LOCK = threading.Lock()

def _bg_push(fn, raw):
    with _GH_LOCK:
        _do_push(fn, raw)

def _do_push(fn, raw):"""

assert old_bg in code, "_bg_push not found"
code = code.replace(old_bg, new_bg)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    adm = f.read()

adm = adm.replace('<div id="sec-orders" class="sec">', '<div id="sec-orders" class="sec active">')
adm = adm.replace('<button class="tab-btn" onclick="showTab(\'orders\', this)">📦 Orders', '<button class="tab-btn active" onclick="showTab(\'orders\', this)">📦 Orders')

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(adm)

print("✅ Thread-safe sync & Orders active view fixed!")
