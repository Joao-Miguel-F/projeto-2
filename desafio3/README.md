# Desafio 3: Docker Compose Orquestrando Serviços

## Objetivo
Usar Docker Compose para orquestrar múltiplos serviços dependentes.

## Solução, Arquitetura e Decisões Técnicas

A solução implementa uma arquitetura de três camadas orquestrada pelo `docker-compose.yml`:

1.  **Web (Frontend/Backend):** Aplicação Flask (`app.py`) que serve como ponto de entrada.
2.  **DB (Banco de Dados):** Serviço PostgreSQL (`db`) para persistir dados (contador de acessos).
3.  **Cache (Armazenamento em Memória):** Serviço Redis (`cache`) para armazenar dados temporários (uma mensagem de cache).

**Arquitetura:**
*   **`docker-compose.yml`:** É o coração da orquestração, definindo os três serviços, suas imagens, variáveis de ambiente, volumes e dependências.
*   **Rede Interna:** Todos os serviços estão conectados à rede `desafio3_network`. Isso permite que o serviço `web` se comunique com `db` e `cache` usando seus nomes de serviço como *hostname* (ex: `POSTGRES_HOST=db`).
*   **`depends_on`:** Usado no serviço `web` para garantir que `db` e `cache` sejam iniciados antes da aplicação web, minimizando erros de conexão na inicialização.
*   **Variáveis de Ambiente:** Utilizadas para passar as credenciais e nomes de host para a aplicação `web`, mantendo a configuração desacoplada do código.

## Funcionamento Detalhado

O serviço `web` realiza duas operações principais ao ser acessado:

1.  **Comunicação com o DB (`db`):** Conecta-se ao PostgreSQL, incrementa um contador de acessos e retorna o novo valor. O contador é persistido através de um volume nomeado (`db_data`).
2.  **Comunicação com o Cache (`cache`):** Conecta-se ao Redis. Ele tenta ler uma chave `message`. Se a chave não existir, ele a define com um valor e um tempo de expiração (60s).

A página web exibe o contador de acessos (do DB) e a mensagem do cache (do Redis), comprovando que a comunicação entre os três serviços está funcionando corretamente.

## Instruções de Execução Passo a Passo

1.  **Navegue** até o diretório do desafio:
    ```bash
    cd desafio3
    ```
2.  **Suba** os serviços usando o Docker Compose. O `-d` executa em modo *detached* (segundo plano):
    ```bash
    docker-compose up -d --build
    ```
3.  **Acesse** a aplicação no seu navegador ou via `curl`:
    ```bash
    curl http://localhost:5000
    # Ou acesse http://localhost:5000 no seu navegador
    ```
    Cada acesso incrementará o contador do PostgreSQL.
4.  **Verifique os logs** para observar a inicialização e a comunicação:
    ```bash
    docker-compose logs -f
    ```
5.  **Para parar** e remover os containers, volumes e a rede:
    ```bash
    docker-compose down -v
    ```

### Teste de Comunicação

Ao acessar `http://localhost:5000`, você verá uma página que confirma o número de acessos (vindo do PostgreSQL) e a mensagem do cache (vindo do Redis), validando a orquestração e a comunicação entre os três serviços.
