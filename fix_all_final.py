with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

start = code.find("def read_json(fn, default):")
end = code.find("def get_panels():")

perfect_db = """def gh_url(fn):
    s = chr(47)
    return "https:" + s + s + "https://github.com" + s + "repos" + s + GH_REPO + s + "contents" + s + "data" + s + fn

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
code = code[:start] + perfect_db + code[end:]

forgot_route = """@app.route("/forgot", methods=["POST"])
def forgot():
    phone = request.form.get("phone", "").strip()
    name = request.form.get("name", "").strip().lower()
    new_pass = request.form.get("new_password", "").strip()
    users = read_json("users.json", {})
    u = users.get(phone)
    if u and u.get("name", "").strip().lower() == name:
        u["password"] = new_pass
        write_json("users.json", users)
        return redirect(url_for("home", msg="✅ পাসওয়ার্ড পরিবর্তন সফল হয়েছে! এখন নতুন পাসওয়ার্ড দিয়ে Login করুন।"))
    return redirect(url_for("home", err="❌ মোবাইল নম্বর অথবা অ্যাকাউন্টের নাম মেলেনি!"))

@app.route("/logout")"""

if '@app.route("/forgot"' not in code:
    code = code.replace('@app.route("/logout")', forgot_route)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_login_end = """<button type="submit" class="big-btn">Login</button>
            </form>
        </div>"""

new_login_end = """<button type="submit" class="big-btn">Login</button>
            </form>
            <div style="text-align:right; margin-top:8px;">
                <a href="javascript:void(0)" onclick="var b=document.getElementById('forgotBox'); b.style.display=(b.style.display==='none'?'block':'none');" style="font-size:12px; color:#2563eb; font-weight:bold; text-decoration:none;">🔑 Forgot Password?</a>
            </div>
            <div id="forgotBox" style="display:none; margin-top:10px; padding-top:10px; border-top:1px dashed #cbd5e1;">
                <h4 style="font-size:13px; margin-bottom:6px; color:#dc2626;">পাসওয়ার্ড রিসেট করুন</h4>
                <form action="/forgot" method="POST">
                    <input type="tel" name="phone" placeholder="রেজিস্টার করা মোবাইল নম্বর" required>
                    <input type="text" name="name" placeholder="অ্যাকাউন্টের নাম (Sign Up এ যা দিয়েছিলেন)" required>
                    <input type="password" name="new_password" placeholder="নতুন পাসওয়ার্ড দিন" required>
                    <button type="submit" class="big-btn" style="background:#d97706;">Reset Password</button>
                </form>
            </div>
        </div>"""

if 'id="forgotBox"' not in html and old_login_end in html:
    html = html.replace(old_login_end, new_login_end)
    with open("templates/index.html", "w", encoding="utf-8") as f:
        f.write(html)

print("✅ Cloud DB URL & Forgot Password updated!")
