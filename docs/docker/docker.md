# Infraestrutura Docker

O Docker Compose cria os serviços, a rede e os volumes da aplicação. Os
serviços são configurados em `docker-compose.yml`;
o objetivo é permitir que o Airflow, as APIs, o banco e os painéis iniciem de
forma coordenada.

## Inicialização

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f airflow-init
```

`--build` reconstrói as imagens locais, `-d` mantém os containers em segundo
plano e `ps` mostra o estado dos serviços. `airflow-init` deve terminar com
sucesso antes do scheduler e do webserver iniciarem.

## Configuração compartilhada do Airflow

O bloco YAML `x-airflow-common` é uma âncora reutilizada por
`airflow-init`, `airflow-scheduler` e `airflow-webserver`. Ele centraliza:

- A imagem `apache/airflow:2.9.3-python3.11` e o `LocalExecutor`.
- A URL do banco de metadados `postgres-meta`.
- O fuso horário padrão e a configuração do scheduler.
- As configurações SMTP usadas pelos callbacks de e-mail.
- As dependências adicionais do provider Postgres, `requests` e `pandas`.
- Os volumes compartilhados para DAGs, logs e plugins.
- A rede privada `shopbrasil-net`.

O `LocalExecutor` executa tasks como processos no ambiente Airflow. Para um
ambiente multi-host, seria necessário avaliar outro executor e armazenamento
compartilhado adequado.

## Bancos PostgreSQL separados

O Compose mantém dois serviços PostgreSQL com responsabilidades distintas:

- **`postgres-meta`** guarda o estado interno do Airflow, como DAG runs,
  task instances, conexões e pools. Ele não publica uma porta no host; os
  containers se conectam pelo nome `postgres-meta`.
- **`postgres-lab`** guarda os dados analíticos do ShopBrasil e publica
  `localhost:5433` para acesso externo. Internamente, Airflow e Dash usam
  `postgres-lab:5432`.

O `healthcheck` usa `pg_isready` para que os serviços dependentes aguardem o
banco estar pronto. O volume nomeado preserva os dados entre reinicializações.
O arquivo `sql/init.sql` é montado como somente leitura em
`/docker-entrypoint-initdb.d`; o PostgreSQL só o executa na primeira criação
do volume de dados.

Recriar ou atualizar o container não reaplica esse script a um volume já
existente. Para aplicar os comandos idempotentes `CREATE TABLE/INDEX IF NOT
EXISTS` deste projeto a um banco existente, no PowerShell execute:

```powershell
Get-Content -Raw .\sql\init.sql | docker compose exec -T postgres-lab psql -U lab -d labdb
```

Esse procedimento cria objetos ausentes, mas não altera a estrutura de tabelas
que já existem. Alterações em tabelas existentes exigem uma migração SQL
explícita, revisada antes da execução.

## Inicialização do Airflow

O serviço `airflow-init` executa em sequência:

1. `airflow db migrate` cria ou atualiza o schema de metadados.
2. `airflow users create` provisiona o usuário administrador de laboratório.
3. `airflow connections add postgres_lab` registra o destino analítico para o
   `PostgresHook`.
4. `airflow pools set ecommerce_pool 2` cria o pool de duas vagas utilizado
   pelo Dynamic Task Mapping.

As dependências usam condições de saúde dos dois bancos. Scheduler e webserver
aguardam a conclusão bem-sucedida da inicialização.

## Scheduler, webserver e serviços da aplicação

| Serviço | Função | Porta no host |
|---|---|---|
| `airflow-scheduler` | Agenda DAGs e coordena as tasks | — |
| `airflow-webserver` | Interface web e healthcheck em `/health` | `8080` |
| `fake-api` | API local de teste, incluindo falhas simuladas | `5001` |
| `dash-app` | Dashboard de preços e monitoramento | `8050` |
| `docs` | Servidor de documentação MkDocs | `8000` |

Dentro da rede Compose, os serviços devem usar nomes DNS internos, não
`localhost`. Por isso, a DAG consulta `fake-api:5000`, enquanto o usuário acessa
a API de testes em `localhost:5001`.

`fake-api` e `dash-app` usam contextos de build próprios e seus Dockerfiles.
O Dash recebe host, porta, banco e credenciais por variáveis de ambiente. O
serviço `docs` constrói a imagem com MkDocs, Material, mkdocstrings e plugins;
os arquivos da DAG, do Dash, da API e dos plugins são copiados para que as
referências de código possam ser geradas.

### O que cada Dockerfile constrói

Os Dockerfiles definem como produzir as imagens locais. A ordem das instruções
também afeta o cache: dependências são copiadas e instaladas antes do código
para que uma alteração apenas no código não force reinstalar os pacotes.

| Dockerfile | Base e conteúdo | Inicialização |
|---|---|---|
| `fake_store-api/Dockerfile` | Python 3.11 slim; instala FastAPI, Uvicorn e Requests; copia `app.py`. | Uvicorn inicia a aplicação ASGI em `0.0.0.0:5000`. |
| `dash-app/Dockerfile` | Python 3.11 slim; instala `requirements.txt`; copia `app.py` e `assets/`. | `python app.py` inicia o Dash em `0.0.0.0:8050`. |
| `docs/Dockerfile` | Python 3.12 slim; instala `uv`, sincroniza dependências pelo `uv.lock` e copia documentação, módulos de referência, SQL e Compose. | `uv run mkdocs serve` publica MkDocs em `0.0.0.0:8000`. |

`WORKDIR` define o diretório-base dos comandos e cópias relativas. `COPY`
inclui arquivos que precisam estar na imagem; o contexto de build determina
quais caminhos podem ser copiados. `RUN` executa ações durante a construção,
como instalar dependências. `CMD` define o processo padrão do container.
`EXPOSE` documenta a porta interna, mas não a publica no computador: o
mapeamento externo é feito em `docker-compose.yml`.

No Dash, os arquivos estáticos são carregados automaticamente de `assets/`;
por isso, `puc-minas.css` deve estar nessa pasta e ela é copiada pelo
Dockerfile. No serviço Docs, os módulos Python e `sql/init.sql` também são
copiados porque MkDocs usa esses arquivos para gerar referências e incluir
trechos de código. Alterar esses arquivos pede a reconstrução da imagem Docs.

## Rede, portas e armazenamento

`shopbrasil-net` é a rede bridge usada para comunicação entre containers.
Portas publicadas seguem a forma `PORTA_HOST:PORTA_CONTAINER`; uma porta não
publicada continua acessível aos demais serviços na rede privada.

Os volumes `postgres-meta-data` e `postgres-lab-data` preservam os bancos.
`docker compose down` remove os containers, mas mantém os volumes.
**`docker compose down -v` também apaga os volumes e os dados persistidos.**

## Configurações de laboratório

As senhas, a chave Fernet e as credenciais do administrador no arquivo Compose
são valores didáticos. Não use esses valores em produção. Em um ambiente real,
injete segredos por um gerenciador apropriado, restrinja as portas publicadas e
revise a configuração de autenticação e criptografia.

## Docker Compose

O arquivo abaixo representa a configuração real
da infraestrutura da aplicação.

??? example "Arquivo docker-compose.yml completo"

    ```yaml
    --8<-- "docker-compose.yml"
    ```

## Serviços

- [DAG e fluxo de execução](../airflow/airflow.md)
- [Configuração e uso da documentação](../documentacao/documentacao.md)