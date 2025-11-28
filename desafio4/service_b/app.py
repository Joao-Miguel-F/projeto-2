from flask import Flask, render_template_string
import requests
import os

app = Flask(__name__)

# O nome do host do Service A na rede Docker
SERVICE_A_HOST = os.environ.get('SERVICE_A_HOST', 'service_a')
SERVICE_A_PORT = os.environ.get('SERVICE_A_PORT', '5001')
SERVICE_A_URL = f"http://{SERVICE_A_HOST}:{SERVICE_A_PORT}/users"

@app.route('/')
def index():
    try:
        # Consome o Microsserviço A
        response = requests.get(SERVICE_A_URL)
        response.raise_for_status() # Levanta exceção para códigos de erro HTTP
        users = response.json()
        
        output = "<h1>Microsserviço B: Consumidor de Usuários</h1>"
        output += "<p>Dados consumidos do Microsserviço A (User Service):</p>"
        output += "<ul>"
        
        for user in users:
            status_text = "ativo" if user.get("status") == "ativo" else "inativo"
            output += f"<li>Usuário **{user.get('name')}** ({user.get('id')}) está **{status_text}** desde {user.get('joined_date')}.</li>"
            
        output += "</ul>"
        return render_template_string(output)
        
    except requests.exceptions.RequestException as e:
        return f"<h1>Erro de Comunicação</h1><p>Não foi possível conectar ao Microsserviço A em {SERVICE_A_URL}.</p><p>Detalhes do Erro: {e}</p>", 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5002)
