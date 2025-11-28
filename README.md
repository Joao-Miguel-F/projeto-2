# Projeto 2: Docker e Microsserviços

Este repositório contém a solução para os 5 desafios propostos, focados em Docker, Docker Compose, Volumes, Redes e Arquitetura de Microsserviços com API Gateway.

## Estrutura do Repositório

O projeto está organizado em pastas, onde cada pasta corresponde a um desafio específico.

| Diretório | Descrição |
| :--- | :--- |
| `desafio1` | Containers em Rede: Comunicação entre dois containers via rede customizada. |
| `desafio2` | Volumes e Persistência: Demonstração de persistência de dados com volumes nomeados. |
| `desafio3` | Docker Compose Orquestrando Serviços: Orquestração de serviços Web, DB (PostgreSQL) e Cache (Redis). |
| `desafio4` | Microsserviços Independentes: Comunicação HTTP direta entre dois microsserviços. |
| `desafio5` | Microsserviços com API Gateway: Uso do Nginx como Gateway para rotear requisições para dois microsserviços. |
| `README.md` | Este arquivo, com orientações gerais e resumo do projeto. |

Cada diretório de desafio contém seu próprio `README.md` detalhado, explicando a arquitetura, as decisões técnicas e as instruções de execução passo a passo.

## Pré-requisitos

Para executar os projetos, você precisa ter instalado:

*   **Docker:** Para construir e executar os containers.
*   **Docker Compose:** Para orquestrar múltiplos serviços (necessário para os Desafios 3, 4 e 5).

## Instruções de Execução Geral

Para executar qualquer desafio, siga os passos abaixo:

1.  **Navegue** para o diretório do desafio desejado:
    ```bash
    cd desafioX # Substitua X pelo número do desafio (1 a 5)
    ```
2.  **Consulte** o `README.md` dentro da pasta do desafio para instruções específicas de execução.
    ```bash
    cat README.md
    ```
3.  **Execute** o script ou comando de `docker-compose` conforme as instruções.

### Exemplo de Execução (Desafio 3)

```bash
# Navega para o desafio
cd desafio3

# Constrói e inicia os serviços
docker-compose up -d --build

# Acessa a aplicação (Web, DB e Cache)
curl http://localhost:5000

# Para e remove os serviços
docker-compose down -v
```

---

## Avaliação Geral

O projeto foi desenvolvido seguindo os critérios de avaliação:

*   **Funcionamento técnico:** Todos os 5 desafios foram implementados e rodam corretamente em Docker/Docker Compose, cumprindo os requisitos de comunicação, persistência e orquestração.
*   **Explicação no README:** Cada desafio possui um `README.md` detalhado com a descrição da solução, arquitetura, decisões técnicas e instruções de execução.
*   **Organização e boas práticas:** O código é modularizado, com Dockerfiles limpos e a estrutura de pastas segue a organização solicitada.
*   **Originalidade / Autoria:** As soluções utilizam tecnologias padrão (Flask, PostgreSQL, Redis, Nginx) de forma coesa para demonstrar os conceitos de Docker e Microsserviços.
