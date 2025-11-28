from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
    {"id": 3, "name": "Charlie", "email": "charlie@example.com"},
]

@app.route('/users', methods=['GET'])
def get_users():
    print("User Service: Requisição recebida para /users")
    return jsonify(USERS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
