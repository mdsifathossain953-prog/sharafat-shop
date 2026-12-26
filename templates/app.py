import os
import random
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
ADMIN_PASS = "sharafat123"  # আপনার অ্যাডমিন পাসওয়ার্ড

def load_orders():
    orders = []
    if os.path.exists("orders.txt"):
        with open("orders.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(" | ")
                if len(parts) >= 6:
                    orders.append({
                        "serial": parts[0],
                        "time": parts[1],
                        "product": parts[2],
                        "price": parts[3],
                        "user": parts[4],
                        "trxid": parts[5],
                        "status": parts[6] if len(parts) > 6 else "PENDING"
                    })
    return orders

def save_orders(orders):
    with open("orders.txt", "w", encoding="utf-8") as f:
        for o in orders:
            f.write(f"{o['serial']} | {o['time']} | {o['product']} | {o['price']} | {o['user']} | {o['trxid']} | {o['status']}\n")

@app.route('/')
def home():
    return render_template('index.html', success=False, orders=load_orders()[::-1])

@app.route('/order', methods=['POST'])
def order():
    product = request.form.get('product')
    price = request.form.get('price')
    name = request.form.get('name', 'Customer')
    phone = request.form.get('phone')
    trxid = request.form.get('trxid')
    serial = str(random.randint(10000, 99999))
    time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    orders = load_orders()
    orders.append({
        "serial": serial, "time": time, "product": product,
        "price": price, "user": f"{name} ({phone})", "trxid": trxid, "status": "PENDING"
    })
    save_orders(orders)
    return render_template('index.html', success=True, orders=orders[::-1])

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    error = None
    if request.method == 'POST':
        if request.form.get('password') == ADMIN_PASS:
            return render_template('admin.html', logged_in=True, orders=load_orders()[::-1], pw=ADMIN_PASS)
        else:
            error = "❌ ভুল পাসওয়ার্ড দিয়েছেন!"
    return render_template('admin.html', logged_in=False, error=error)

@app.route('/admin/update', methods=['POST'])
def update_status():
    if request.form.get('pw') != ADMIN_PASS:
        return redirect(url_for('admin'))
    serial = request.form.get('serial')
    new_status = request.form.get('status')
    orders = load_orders()
    for o in orders:
        if o['serial'] == serial:
            o['status'] = new_status
    save_orders(orders)
    return render_template('admin.html', logged_in=True, orders=orders[::-1], pw=ADMIN_PASS)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
