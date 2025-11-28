from flask import Flask, jsonify

app = Flask(__name__)

ORDERS = [
    {"id": 101, "user_id": 1, "product": "Laptop", "status": "Shipped"},
    {"id": 102, "user_id": 3, "product": "Mouse", "status": "Processing"},
    {"id": 103, "user_id": 1, "product": "Monitor", "status": "Delivered"},
]

@app.route('/orders', methods=['GET'])
def get_orders():
    print("Order Service: Requisição recebida para /orders")
    return jsonify(ORDERS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
