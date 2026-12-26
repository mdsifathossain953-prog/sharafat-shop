with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

start = code.find("def gh_url(fn):")
if start == -1:
    start = code.find("def read_json(fn, default):")
end = code.find("def get_panels():")

clean_db = """def gh_url(fn):
    s = chr(47)
    host = "api" + chr(46) + "github" + chr(46) + "com"
    return "https:" + s + s + host + s + "repos" + s + GH_REPO + s + "contents" + s + "data" + s + fn

def read_json(fn, default):
    if GH_TOKEN:
        req = urllib.request.Request(gh_url(fn), headers={"Authorization": "token " + GH_TOKEN, "Accept": "application/vnd.github.v3+json"})
        try:
            with urllib.request.urlopen(req, timeout=10) as res:
                info = json.loads(res.read().decode("utf-8"))
                content = base64.b64decode(info["content"]).decode("utf-8")
                with open(fn, "w", encoding="utf-8") as f: f.write(content)
                return json.loads(content)
        except Exception:
            pass
    if os.path.exists(fn):
        with open(fn, "r", encoding="utf-8") as f: return json.load(f)
    return default

def write_json(fn, data):
    raw = json.dumps(data, ensure_ascii=False, indent=2)
    with open(fn, "w", encoding="utf-8") as f: f.write(raw)
    if GH_TOKEN:
        url = gh_url(fn)
        sha = None
        try:
            req = urllib.request.Request(url, headers={"Authorization": "token " + GH_TOKEN, "Accept": "application/vnd.github.v3+json"})
            with urllib.request.urlopen(req, timeout=10) as res:
                sha = json.loads(res.read().decode("utf-8")).get("sha")
        except Exception:
            pass
        payload = {"message": "sync " + fn, "content": base64.b64encode(raw.encode("utf-8")).decode("utf-8")}
        if sha: payload["sha"] = sha
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), method="PUT", headers={"Authorization": "token " + GH_TOKEN, "Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=10)
        except Exception:
            pass

"""

assert start != -1 and end != -1, "DB block not found"
code = code[:start] + clean_db + code[end:]

old_auth = '''    phone = request.form.get("phone", "").strip()
    password = request.form.get("password", "").strip()
    name = request.form.get("name", "User").strip()
    users = read_json("users.json", {})
    if action == "register":
        if phone in users:
            return redirect(url_for("home", err="এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে! লগইন করুন।"))
        users[phone] = {"name": name, "phone": phone, "password": password, "balance": 0, "spent": 0}'''

new_auth = '''    phone = request.form.get("phone", "").strip()
    password = request.form.get("password", "").strip()
    name = request.form.get("name", "User").strip()
    gmail = request.form.get("gmail", "").strip().lower()
    users = read_json("users.json", {})
    if action == "register":
        if phone in users:
            return redirect(url_for("home", err="এই নম্বর দিয়ে আগেই অ্যাকাউন্ট খোলা আছে! লগইন করুন।"))
        users[phone] = {"name": name, "phone": phone, "gmail": gmail, "password": password, "balance": 0, "spent": 0}'''

if old_auth in code:
    code = code.replace(old_auth, new_auth)

f_start = code.find('@app.route("/forgot"')
f_end = code.find('@app.route("/logout")')
new_forgot = """@app.route("/forgot", methods=["POST"])
def forgot():
    phone = request.form.get("phone", "").strip()
    gmail = request.form.get("gmail", "").strip().lower()
    new_pass = request.form.get("new_password", "").strip()
    users = read_json("users.json", {})
    u = users.get(phone)
    if u and u.get("gmail", "").strip().lower() == gmail:
        u["password"] = new_pass
        write_json("users.json", users)
        return redirect(url_for("home", msg="✅ পাসওয়ার্ড পরিবর্তন সফল হয়েছে! এখন নতুন পাসওয়ার্ড দিয়ে Login করুন।"))
    return redirect(url_for("home", err="❌ মোবাইল নম্বর অথবা রেজিস্টার করা Gmail মেলেনি!"))

"""
if f_start != -1 and f_end != -1:
    code = code[:f_start] + new_forgot + code[f_end:]

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

html = html.replace(
    '<input type="text" name="name" placeholder="অ্যাকাউন্টের নাম (Sign Up এ যা দিয়েছিলেন)" required>',
    '<input type="email" name="gmail" placeholder="রেজিস্টার করা Gmail (যেমন: example@gmail.com)" required>'
)

old_reg = '''<input type="text" name="name" placeholder="আপনার পুরো নাম" required>
                <input type="tel" name="phone" placeholder="মোবাইল নম্বর" required>'''

new_reg = '''<input type="text" name="name" placeholder="আপনার পুরো নাম" required>
                <input type="tel" name="phone" placeholder="মোবাইল নম্বর" required>
                <input type="email" name="gmail" placeholder="আপনার Gmail (পাসওয়ার্ড রিসেটের জন্য)" required>'''

if 'name="gmail" placeholder="আপনার Gmail' not in html and old_reg in html:
    html = html.replace(old_reg, new_reg)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ Gmail Sign Up, Forgot Password & True Cloud DB ready!")
