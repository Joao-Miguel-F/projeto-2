from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "name": "Alice", "status": "ativo", "joined_date": "2023-01-15"},
    {"id": 2, "name": "Bob", "status": "inativo", "joined_date": "2023-03-20"},
    {"id": 3, "name": "Charlie", "status": "ativo", "joined_date": "2024-05-01"},
]

@app.route('/users', methods=['GET'])
def get_users():
    print("Requisição recebida para /users")
    return jsonify(USERS)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
