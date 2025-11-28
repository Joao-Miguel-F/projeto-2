# Desafio 1: Containers em Rede

## Objetivo
Criar dois containers que se comunicam por uma rede Docker customizada.

## Solução, Arquitetura e Decisões Técnicas

A solução consiste em dois serviços:
1.  **Service A (Servidor Web):** Uma aplicação simples em **Python/Flask** que expõe um endpoint HTTP na porta `8080`. Ele registra no console toda vez que recebe uma requisição.
2.  **Service B (Cliente/Requester):** Um container baseado em `alpine/curl` que executa um *script* em *loop* (`requester.sh`) para realizar requisições HTTP a cada 5 segundos para o **Service A**.

A comunicação entre os dois serviços é feita através de uma **rede Docker customizada** chamada `desafio1_network`. Esta é a decisão técnica central para garantir o isolamento e a comunicação baseada em nomes de serviço (DNS interno do Docker).

**Decisões Técnicas:**
*   **Servidor Web:** Flask foi escolhido pela sua simplicidade e leveza, ideal para um exemplo de microsserviço.
*   **Cliente:** O container `alpine/curl` é extremamente leve e contém a ferramenta `curl`, perfeita para o requisito de realizar requisições HTTP.
*   **Rede Customizada:** A rede customizada é essencial para que o Service B possa resolver o nome do host do Service A (`service_a`) em vez de um endereço IP volátil.

## Funcionamento Detalhado

1.  **Criação da Rede:** O script `run.sh` primeiro cria a rede customizada `desafio1_network`.
2.  **Construção das Imagens:**
    *   `Dockerfile_server`: Constrói a imagem do Service A, instalando as dependências do Flask e copiando o `app.py`.
    *   `Dockerfile_client`: Constrói a imagem do Service B, copiando o `requester.sh` e tornando-o executável.
3.  **Execução do Service A:** O container `service_a` é iniciado e anexado à `desafio1_network`. O Flask começa a escutar na porta `8080`.
4.  **Execução do Service B:** O container `service_b` é iniciado e anexado à mesma rede. O script `requester.sh` inicia um loop infinito que usa `curl` para acessar `http://service_a:8080`.
5.  **Comunicação:** O DNS interno do Docker resolve o nome `service_a` para o IP interno do container do Service A. A requisição é enviada, o Service A a processa (imprimindo um log) e retorna a resposta, que é exibida no log do Service B.

## Instruções de Execução Passo a Passo

1.  **Navegue** até o diretório do desafio:
    ```bash
    cd desafio1
    ```
2.  **Execute** o script `run.sh`. Ele fará a limpeza, criará a rede, construirá as imagens, iniciará o servidor e, por fim, iniciará o cliente, exibindo os logs de comunicação:
    ```bash
    ./run.sh
    ```
3.  **Para parar** a execução, pressione `Ctrl+C`. O script fará a limpeza dos containers e da rede.

### Demonstração da Comunicação (Logs)

Ao executar o `run.sh`, você verá a saída do `service_b` (o cliente) mostrando as requisições e as respostas do `service_a` (o servidor), comprovando a comunicação:

```
Rodando o container do cliente (service_b) e exibindo os logs...
Pressione Ctrl+C para parar.
Iniciando requisições periódicas para http://service_a:8080...
--- 2025-11-24 10:00:00 ---
Hello from Service A! Current time: 2025-11-24 10:00:00
--- 2025-11-24 10:00:05 ---
Hello from Service A! Current time: 2025-11-24 10:00:05
...
```

Simultaneamente, se você inspecionasse os logs do `service_a` (o servidor), veria as mensagens de "Requisição recebida em:..." confirmando o recebimento.
