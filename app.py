import os
import random
from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)

def get_orders():
    orders = []
    if os.path.exists("orders.txt"):
        with open("orders.txt", "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(" | ")
                if len(parts) >= 5:
                    orders.append({
                        "serial": parts[0],
                        "time": parts[1],
                        "product": parts[2],
                        "price": parts[3],
                        "user": parts[4],
                        "trxid": parts[5] if len(parts) > 5 else "N/A",
                        "status": "PENDING"
                    })
    return orders[::-1]

@app.route('/')
def home():
    return render_template('index.html', success=False, orders=get_orders())

@app.route('/order', methods=['POST'])
def order():
    product = request.form.get('product')
    price = request.form.get('price')
    name = request.form.get('name')
    phone = request.form.get('phone')
    trxid = request.form.get('trxid')
    serial = random.randint(10000, 99999)
    time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"{serial} | {time} | {product} | {price} | {name} ({phone}) | {trxid}\n")

    return render_template('index.html', success=True, orders=get_orders())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
