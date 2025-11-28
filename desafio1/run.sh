#!/bin/bash

# 1. Define o nome da rede
NETWORK_NAME="desafio1_network"

# 2. Remove containers e rede anteriores (limpeza)
echo "Limpando containers e rede anteriores..."
docker rm -f service_a service_b > /dev/null 2>&1
docker network rm ${NETWORK_NAME} > /dev/null 2>&1

# 3. Cria a rede Docker customizada
echo "Criando a rede Docker customizada: ${NETWORK_NAME}"
docker network create ${NETWORK_NAME}

# 4. Constrói as imagens
echo "Construindo a imagem do servidor (service_a)..."
docker build -t service_a_image -f Dockerfile_server .

echo "Construindo a imagem do cliente (service_b)..."
docker build -t service_b_image -f Dockerfile_client .

# 5. Roda o container do servidor (Service A)
echo "Rodando o container do servidor (service_a) na rede ${NETWORK_NAME}..."
docker run -d --name service_a --network ${NETWORK_NAME} service_a_image

# 6. Roda o container do cliente (Service B) e exibe os logs
echo "Rodando o container do cliente (service_b) e exibindo os logs..."
echo "Pressione Ctrl+C para parar."
docker run --rm --name service_b --network ${NETWORK_NAME} service_b_image

# 7. Limpeza final (executada após Ctrl+C)
echo "Parando e removendo containers..."
docker rm -f service_a > /dev/null 2>&1
docker network rm ${NETWORK_NAME} > /dev/null 2>&1
echo "Desafio 1 concluído."
