from flask import Flask
import datetime

app = Flask(__name__)

@app.route('/')
def hello_world():
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Requisição recebida em: {now}")
    return f"Hello from Service A! Current time: {now}\n"

if __name__ == '__main__':
    # O host '0.0.0.0' é necessário para que o container exponha a porta corretamente
    app.run(debug=True, host='0.0.0.0', port=8080)
