# Desafio 2: Volumes e Persistência

## Objetivo
Demonstrar persistência de dados usando volumes Docker.

## Solução, Arquitetura e Decisões Técnicas

A solução utiliza um container **PostgreSQL** para simular uma aplicação com banco de dados e um **Volume Nomeado** do Docker para garantir a persistência dos dados.

**Arquitetura:**
*   **Container:** Imagem oficial `postgres:14-alpine`.
*   **Volume:** Um volume nomeado (`postgres_data_d2`) é criado e montado no diretório padrão de dados do PostgreSQL (`/var/lib/postgresql/data`).
*   **Inicialização:** Um arquivo `init.sql` é montado no diretório `/docker-entrypoint-initdb.d/` do container. O *entrypoint* do PostgreSQL executa este script na primeira vez que o volume é montado, criando uma tabela e inserindo dados iniciais.

**Decisões Técnicas:**
*   **Volume Nomeado:** Foi escolhido um volume nomeado em vez de um *bind mount* para demonstrar a forma mais recomendada pelo Docker para persistir dados de banco de dados, garantindo que os dados sejam gerenciados pelo Docker e fiquem em uma parte do sistema de arquivos otimizada para isso.
*   **PostgreSQL:** Escolhido como um exemplo robusto de banco de dados que armazena seus dados em um diretório específico.

## Funcionamento Detalhado (Passos do `run.sh`)

O script `run.sh` demonstra a persistência em 7 passos:

1.  **Limpeza:** Remove containers e volumes anteriores.
2.  **Criação do Volume:** Cria o volume nomeado `postgres_data_d2`.
3.  **Primeira Execução:** Inicia o container `postgres_db_d2`. O volume é montado e o `init.sql` é executado, criando os dados iniciais.
4.  **Verificação 1:** Executa um comando `psql` dentro do container para mostrar que os dados foram criados com sucesso.
5.  **Remoção do Container:** O container é parado e removido (`docker rm -f`), mas o **volume nomeado é mantido**.
6.  **Segunda Execução:** Um **novo** container com o **mesmo nome** é iniciado, mas ele **reutiliza** o volume nomeado existente.
7.  **Verificação 2:** Executa novamente o comando `psql` no novo container. A presença dos dados originais comprova que eles persistiram, mesmo após a destruição e recriação do container.

## Instruções de Execução Passo a Passo

1.  **Navegue** até o diretório do desafio:
    ```bash
    cd desafio2
    ```
2.  **Execute** o script `run.sh`. Ele fará todo o ciclo de vida (criação, verificação, remoção, recriação e nova verificação):
    ```bash
    ./run.sh
    ```

### Demonstração da Persistência (Logs)

A saída do script `run.sh` mostrará a mesma tabela de dados nas duas verificações, comprovando a persistência:

**Verificação 1 (Após a primeira criação):**
```
...
4. Verificando os dados criados na primeira execução:
 id |               content                |          created_at          
----+--------------------------------------+------------------------------
  1 | Primeira mensagem persistida.        | 2025-11-24 10:00:00.123456+00
  2 | Dados criados na primeira execução...| 2025-11-24 10:00:00.123456+00
(2 rows)
...
```

**Verificação 2 (Após a recriação do container):**
```
...
7. Verificando se os dados persistem na segunda execução:
 id |               content                |          created_at          
----+--------------------------------------+------------------------------
  1 | Primeira mensagem persistida.        | 2025-11-24 10:00:00.123456+00
  2 | Dados criados na primeira execução...| 2025-11-24 10:00:00.123456+00
(2 rows)
...
```
A presença dos mesmos dados na segunda verificação comprova o uso correto e a eficácia do volume nomeado.
