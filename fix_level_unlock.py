with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_bal_add = 'users[matched_key]["balance"] = int(users[matched_key].get("balance", 0)) + int(d.get("amount", 0))'
new_bal_add = '''amt_val = int(d.get("amount", 0))
                    users[matched_key]["balance"] = int(users[matched_key].get("balance", 0)) + amt_val
                    users[matched_key]["deposited"] = int(users[matched_key].get("deposited", 0)) + amt_val'''

assert old_bal_add in code, "balance add line not found"
code = code.replace(old_bal_add, new_bal_add)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_sp = '{% set sp = user.spent | default(0) %}'
new_sp = '{% set sp = [user.spent | default(0), user.deposited | default(0), user.balance | default(0)] | max %}'

assert old_sp in html, "sp line not found"
html = html.replace(old_sp, new_sp)

with open("templates/index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ Reseller Level unlock updated for Deposit + Spent!")
