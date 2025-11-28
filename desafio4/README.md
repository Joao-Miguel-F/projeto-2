# Desafio 4: Microsserviços Independentes

## Objetivo
Criar dois microsserviços independentes que se comunicam via HTTP.

## Solução, Arquitetura e Decisões Técnicas

A solução consiste em dois microsserviços distintos, cada um com seu próprio código, `Dockerfile` e rodando em containers separados, orquestrados por um `docker-compose.yml`.

**Arquitetura:**
1.  **Microsserviço A (User Service):** Uma aplicação Flask que expõe o endpoint `/users`, retornando uma lista estática de usuários em formato JSON. Roda na porta `5001`.
2.  **Microsserviço B (Consumer Service):** Uma aplicação Flask que atua como cliente. Ao ser acessada, ela faz uma requisição HTTP (`requests.get`) para o endpoint `/users` do Microsserviço A. Em seguida, processa os dados recebidos e exibe uma lista formatada no navegador. Roda na porta `5002`.
3.  **Comunicação:** A comunicação é feita via HTTP, utilizando o DNS interno do Docker. O Microsserviço B usa o nome do container do Microsserviço A (`service_a`) como hostname para a requisição.
4.  **Isolamento:** Cada serviço tem sua própria pasta (`service_a`, `service_b`), `Dockerfile` e dependências, garantindo o isolamento de microsserviços.

**Decisões Técnicas:**
*   **Comunicação Direta:** A comunicação é direta (Service B -> Service A) via HTTP, conforme o requisito de "sem gateway ainda".
*   **Variáveis de Ambiente:** O Microsserviço B usa variáveis de ambiente (`SERVICE_A_HOST`) para configurar o endereço do Microsserviço A, facilitando a configuração no `docker-compose.yml`.

## Funcionamento Detalhado

1.  O `docker-compose up` constrói e inicia os containers `service_a` e `service_b` na rede `desafio4_network`.
2.  O `service_a` fica escutando na porta `5001`.
3.  O `service_b` fica escutando na porta `5002`.
4.  Quando o usuário acessa `http://localhost:5002`, o `service_b` executa o seguinte fluxo:
    *   Faz uma requisição `GET` para `http://service_a:5001/users`.
    *   Recebe o JSON com a lista de usuários.
    *   Processa o JSON e renderiza o HTML final, exibindo as informações combinadas.

## Instruções de Execução Passo a Passo

1.  **Navegue** até o diretório do desafio:
    ```bash
    cd desafio4
    ```
2.  **Suba** os serviços usando o Docker Compose:
    ```bash
    docker-compose up -d --build
    ```
3.  **Teste a comunicação** acessando o Microsserviço B, que consumirá o Microsserviço A:
    ```bash
    curl http://localhost:5002
    # Ou acesse http://localhost:5002 no seu navegador
    ```
4.  **Verifique os logs** para observar a comunicação:
    ```bash
    docker-compose logs -f
    ```
5.  **Para parar** e remover os containers e a rede:
    ```bash
    docker-compose down
    ```

### Teste de Comunicação

Ao acessar `http://localhost:5002`, a saída deve ser o HTML renderizado com a lista de usuários, comprovando que o Microsserviço B consumiu com sucesso os dados do Microsserviço A.
