# Dockerfile para o Serviço Web
FROM python:3.9-slim

WORKDIR /usr/src/app

# Instala dependências do sistema necessárias para o psycopg2
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copia e instala as dependências Python
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da aplicação
COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]
