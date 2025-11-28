#!/bin/bash

DB_CONTAINER_NAME="postgres_db_d2"
DB_VOLUME_NAME="postgres_data_d2"
DB_PASSWORD="mysecretpassword"

# 1. Limpeza inicial
echo "1. Limpando containers e volumes anteriores..."
docker rm -f ${DB_CONTAINER_NAME} > /dev/null 2>&1
docker volume rm ${DB_VOLUME_NAME} > /dev/null 2>&1

# 2. Criação do volume
echo "2. Criando o volume nomeado: ${DB_VOLUME_NAME}"
docker volume create ${DB_VOLUME_NAME}

# 3. Primeira execução do container (Criação dos dados)
echo "3. Primeira execução do container (Criação e inicialização dos dados)..."
echo "O volume ${DB_VOLUME_NAME} será montado em /var/lib/postgresql/data"
docker run --name ${DB_CONTAINER_NAME} \
    -e POSTGRES_PASSWORD=${DB_PASSWORD} \
    -v ${DB_VOLUME_NAME}:/var/lib/postgresql/data \
    -v $(pwd)/init.sql:/docker-entrypoint-initdb.d/init.sql \
    -d postgres:14-alpine

echo "Aguardando o banco de dados iniciar (5 segundos)..."
sleep 5

# 4. Verificação dos dados
echo "4. Verificando os dados criados na primeira execução:"
docker exec ${DB_CONTAINER_NAME} psql -U postgres -c "SELECT * FROM messages;"

# 5. Remoção do container
echo "5. Removendo o container, mas mantendo o volume..."
docker stop ${DB_CONTAINER_NAME} > /dev/null
docker rm ${DB_CONTAINER_NAME} > /dev/null

# 6. Segunda execução do container (Comprovação da persistência)
echo "6. Segunda execução do container (Comprovação da persistência)..."
echo "O mesmo volume ${DB_VOLUME_NAME} será reutilizado."
docker run --name ${DB_CONTAINER_NAME} \
    -e POSTGRES_PASSWORD=${DB_PASSWORD} \
    -v ${DB_VOLUME_NAME}:/var/lib/postgresql/data \
    -d postgres:14-alpine

echo "Aguardando o banco de dados iniciar novamente (5 segundos)..."
sleep 5

# 7. Verificação dos dados persistidos
echo "7. Verificando se os dados persistem na segunda execução:"
docker exec ${DB_CONTAINER_NAME} psql -U postgres -c "SELECT * FROM messages;"

# 8. Limpeza final
echo "8. Limpeza final: Parando o container e removendo o volume."
docker stop ${DB_CONTAINER_NAME} > /dev/null
docker rm ${DB_CONTAINER_NAME} > /dev/null
docker volume rm ${DB_VOLUME_NAME} > /dev/null

echo "Desafio 2 concluído."
