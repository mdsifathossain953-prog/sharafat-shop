import os, json

with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_dolphin = '''{"id": "dolphin", "title": "DOLPHIN PANEL", "cat": "ROOT", "price": 500, "disc": "", "status": "MAINT", "img": "https://placehold.co", "setup": "Root পারমিশন আবশ্যক।", "apk": True, "pkgs": [{"n": "30 Days", "p": 500}]}'''

new_dolphin = '''{"id": "dolphin", "title": "DOLPHIN PANEL", "cat": "ROOT", "price": 500, "disc": "", "status": "BUY", "img": "https://placehold.co", "setup": "Root পারমিশন আবশ্যক।", "apk": True, "pkgs": [{"n": "7 Days", "p": 500}, {"n": "15 Days", "p": 900}, {"n": "30 Days", "p": 1400}]}'''

code = code.replace(old_dolphin, new_dolphin)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

if os.path.exists("panels.json"):
    os.remove("panels.json")

print("✅ Dolphin Panel updated!")
