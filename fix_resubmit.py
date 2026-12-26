with open("app.py", "r", encoding="utf-8") as f:
    code = f.read()

old_home = '''@app.route("/")
def home():
    panels = load_panels()
    return render_template("index.html", success=False, orders=load_orders()[::-1], panels=panels, panels_json=json.dumps(panels))'''

new_home = '''@app.route("/")
def home():
    panels = load_panels()
    succ = request.args.get("ordered") == "1"
    return render_template("index.html", success=succ, orders=load_orders()[::-1], panels=panels, panels_json=json.dumps(panels))'''

old_order = '''    save_orders(orders)
    panels = load_panels()
    return render_template("index.html", success=True, orders=orders[::-1], panels=panels, panels_json=json.dumps(panels))'''

new_order = '''    save_orders(orders)
    return redirect(url_for("home", ordered="1"))'''

code = code.replace(old_home, new_home).replace(old_order, new_order)

old_status_fn = '''    for o in orders:
        if o["serial"] == request.form.get("serial"):
            o["status"] = request.form.get("status")'''

new_status_fn = '''    if request.form.get("status") == "DELETE":
        orders = [o for o in orders if o["serial"] != request.form.get("serial")]
    else:
        for o in orders:
            if o["serial"] == request.form.get("serial"):
                o["status"] = request.form.get("status")'''

code = code.replace(old_status_fn, new_status_fn)

with open("app.py", "w", encoding="utf-8") as f:
    f.write(code)

with open("templates/admin.html", "r", encoding="utf-8") as f:
    admin_code = f.read()

admin_code = admin_code.replace('grid-template-columns: repeat(3, 1fr);', 'grid-template-columns: repeat(4, 1fr);')
del_btn = '''<form action="/admin/order_status" method="POST"><input type="hidden" name="pw" value="{{ pw }}"><input type="hidden" name="serial" value="{{ o.serial }}"><input type="hidden" name="status" value="DELETE"><button class="sm-btn" style="background:#475569;">🗑️ DEL</button></form>\n            </div>'''
admin_code = admin_code.replace('            </div>\n        </div>\n        {% else %}', del_btn + '\n        </div>\n        {% else %}')

with open("templates/admin.html", "w", encoding="utf-8") as f:
    f.write(admin_code)

print("✅ Fixed duplicate order on refresh & added Delete button!")
