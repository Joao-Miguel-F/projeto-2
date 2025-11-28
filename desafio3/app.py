import time
import os
import redis
import psycopg2
from flask import Flask

app = Flask(__name__)

# Configurações de conexão (usando variáveis de ambiente)
POSTGRES_HOST = os.environ.get('POSTGRES_HOST', 'db')
POSTGRES_DB = os.environ.get('POSTGRES_DB', 'mydatabase')
POSTGRES_USER = os.environ.get('POSTGRES_USER', 'myuser')
POSTGRES_PASSWORD = os.environ.get('POSTGRES_PASSWORD', 'mypassword')
REDIS_HOST = os.environ.get('REDIS_HOST', 'cache')

# Conexão com Redis
cache = redis.Redis(host=REDIS_HOST, port=6379)

def get_db_connection():
    conn = psycopg2.connect(
        host=POSTGRES_HOST,
        database=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    )
    return conn

def initialize_db():
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        # Cria a tabela de contagem se não existir
        cur.execute("CREATE TABLE IF NOT EXISTS hits (count integer);")
        # Inicializa o contador se a tabela estiver vazia
        cur.execute("SELECT count FROM hits;")
        if cur.fetchone() is None:
            cur.execute("INSERT INTO hits (count) VALUES (0);")
        conn.commit()
        cur.close()
    except Exception as e:
        print(f"Erro ao inicializar o banco de dados: {e}")
    finally:
        if conn:
            conn.close()

def get_hit_count():
    retries = 5
    while True:
        try:
            conn = get_db_connection()
            cur = conn.cursor()
            cur.execute("UPDATE hits SET count = count + 1 RETURNING count;")
            count = cur.fetchone()[0]
            conn.commit()
            cur.close()
            conn.close()
            return count
        except psycopg2.OperationalError as err:
            retries -= 1
            if retries == 0:
                raise err
            print(f"Erro de conexão com o DB. Tentando novamente em 1 segundo... ({retries} tentativas restantes)")
            time.sleep(1)

def get_cache_message():
    retries = 5
    while True:
        try:
            # Tenta ler a mensagem do cache
            message = cache.get('message')
            if message is None:
                # Se não existir, define uma
                message = "Mensagem do Cache: Olá do Redis!"
                cache.set('message', message, ex=60) # Expira em 60 segundos
            return message.decode('utf-8')
        except redis.exceptions.ConnectionError as err:
            retries -= 1
            if retries == 0:
                raise err
            print(f"Erro de conexão com o Cache. Tentando novamente em 1 segundo... ({retries} tentativas restantes)")
            time.sleep(1)

@app.route('/')
def index():
    try:
        # 1. Comunicação com o DB (PostgreSQL)
        count = get_hit_count()
        
        # 2. Comunicação com o Cache (Redis)
        cache_message = get_cache_message()

        return f"""
        <h1>Desafio 3: Docker Compose Orquestrando Serviços</h1>
        <p>Esta página foi visitada **{count}** vezes (dado persistido no PostgreSQL).</p>
        <p>Mensagem do Cache: **{cache_message}** (dado armazenado no Redis).</p>
        <p>A comunicação entre os serviços **web**, **db** e **cache** está funcionando corretamente.</p>
        """
    except Exception as e:
        return f"<h1>Erro na Aplicação</h1><p>Não foi possível conectar a um ou mais serviços. Verifique o `docker-compose.yml` e os logs dos containers.</p><p>Detalhes do Erro: {e}</p>", 500

if __name__ == '__main__':
    # Inicializa o DB antes de iniciar o servidor web
    initialize_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
