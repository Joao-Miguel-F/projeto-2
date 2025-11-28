#!/bin/bash
# Script para realizar requisições HTTP periódicas

# O nome do host é o nome do container do servidor na rede Docker
SERVER_HOST="service_a"
SERVER_PORT="8080"
URL="http://${SERVER_HOST}:${SERVER_PORT}"

echo "Iniciando requisições periódicas para ${URL}..."

while true; do
    echo "--- $(date) ---"
    # O curl usa o nome do host da rede Docker para se comunicar
    curl -s ${URL}
    echo ""
    sleep 5
done
