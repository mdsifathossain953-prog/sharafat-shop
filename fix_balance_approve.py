with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

s_da = code.find('@app.route("/admin/deposit_action"')
e_da = code.find('@app.route("/admin/order_status"')

new_da = """def norm_phone(p):
    digits = "".join(c for c in str(p) if c.isdigit())
    return digits[-11:] if len(digits) >= 11 else digits

@app.route("/admin/deposit_action", methods=["POST"])
def deposit_action():
    if request.form.get("pw") != ADMIN_PASS and not session.get("is_admin"):
        return redirect(url_for("admin"))
    did, act = request.form.get("did"), request.form.get("act")
    deps, users = read_json("deposits.json", []), read_json("users.json", {})
    for d in deps:
        if str(d.get("id")) == str(did) and d.get("status") == "PENDING":
            if act == "APPROVE":
                d["status"] = "APPROVED"
                target_p = norm_phone(d.get("phone", ""))
                matched_key = None
                if d.get("phone") in users:
                    matched_key = d.get("phone")
                else:
                    for k in users:
                        if norm_phone(k) == target_p:
                            matched_key = k
                            break
                if matched_key:
                    users[matched_key]["balance"] = int(users[matched_key].get("balance", 0)) + int(d.get("amount", 0))
            else:
                d["status"] = "REJECTED"
    write_json("deposits.json", deps)
    write_json("users.json", users)
    return redirect(url_for("admin_funds"))

"""

assert s_da != -1 and e_da != -1, "deposit_action not found"
code = code[:s_da] + new_da + code[e_da:]

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

print("✅ Balance approval logic fixed!")
