# Desafio 5: Microsserviços com API Gateway

## Objetivo
Criar uma arquitetura com API Gateway centralizando o acesso a dois microsserviços.

## Solução, Arquitetura e Decisões Técnicas

A solução utiliza o **Nginx** como um **API Gateway** para centralizar o acesso e rotear as requisições para dois microsserviços de backend. A orquestração é feita via `docker-compose.yml`.

**Arquitetura:**
1.  **Microsserviço 1 (User Service):** Aplicação Flask (`service_user`) que fornece dados de usuários no endpoint `/users`. Roda na porta `5001`.
2.  **Microsserviço 2 (Order Service):** Aplicação Flask (`service_order`) que fornece dados de pedidos no endpoint `/orders`. Roda na porta `5002`.
3.  **API Gateway (Nginx):** Um container Nginx (`gateway`) que expõe a porta `8080` do host. Ele usa o arquivo de configuração `nginx.conf` para rotear as requisições:
    *   Requisições para `/users` são roteadas para `http://service_user:5001/users`.
    *   Requisições para `/orders` são roteadas para `http://service_order:5002/orders`.

**Decisões Técnicas:**
*   **Nginx como Gateway:** Nginx é uma escolha robusta e performática para atuar como um proxy reverso e gateway, sendo capaz de lidar com roteamento, balanceamento de carga e segurança (embora esta última não seja implementada neste desafio).
*   **Upstreams:** O `nginx.conf` utiliza `upstream` para definir os endereços internos dos microsserviços, usando seus nomes de serviço definidos no `docker-compose.yml` (`service_user` e `service_order`).
*   **Ponto Único de Entrada:** O `gateway` é o único serviço exposto externamente (porta `8080`), cumprindo o requisito de centralização.

## Funcionamento Detalhado

1.  O `docker-compose up` inicia os três containers (`service_user`, `service_order`, `gateway`) na rede `desafio5_network`.
2.  Os microsserviços de backend rodam internamente e não são acessíveis diretamente de fora do Docker.
3.  O usuário acessa o Gateway na porta `8080`.
4.  O Gateway (Nginx) intercepta a requisição e, com base no caminho (`/users` ou `/orders`), usa a diretiva `proxy_pass` para encaminhar a requisição para o microsserviço de backend apropriado.
5.  O microsserviço de backend processa a requisição e retorna a resposta ao Gateway.
6.  O Gateway repassa a resposta ao cliente.

## Instruções de Execução Passo a Passo

1.  **Navegue** até o diretório do desafio:
    ```bash
    cd desafio5
    ```
2.  **Suba** os serviços usando o Docker Compose:
    ```bash
    docker-compose up -d --build
    ```
3.  **Teste o endpoint de Usuários** através do Gateway:
    ```bash
    curl http://localhost:8080/users
    ```
4.  **Teste o endpoint de Pedidos** através do Gateway:
    ```bash
    curl http://localhost:8080/orders
    ```
5.  **Verifique os logs** para observar o roteamento:
    ```bash
    docker-compose logs -f
    ```
6.  **Para parar** e remover os containers e a rede:
    ```bash
    docker-compose down
    ```

### Teste de Comunicação

Ao executar os comandos `curl`, você receberá o JSON de cada microsserviço, comprovando que o API Gateway está funcionando como ponto único de entrada e roteando corretamente as chamadas para os serviços de backend.
