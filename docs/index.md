# ShopBrasil

Bem-vindo à documentação técnica do ShopBrasil.

A aplicação realiza a coleta, o armazenamento e a
visualização de preços de produtos.

Para iniciar a aplicação, configurar notificações, testar falhas da API e
acompanhar a execução do pipeline, consulte o [Guia do usuário](guia_do_usuario.md).

## Autor

- **Disciplina:** Orquestração de Workflows 

- **Aluno:** Igor Augusto Campos Barreto

- **Professor:** Reinaldo Carlos Mendes


## Arquitetura

- **Apache Airflow:** orquestração das tarefas.
- **PostgreSQL:** armazenamento dos dados.
- **Dash:** interface de visualização.
- **Fake API:** integra a fonte FakeStore e simula falhas para testar retries.
- **Docker Compose:** gerenciamento dos containers.
- **MkDocs:** documentação técnica com referência de API automática.

## Navegação

- [O problema](inicio/inicio.md)
- [Guia do usuário](guia_do_usuario.md)
- [Arquitetura](arquitetura/arquitetura.md)
- [Docker](docker/docker.md)
- [Airflow](airflow/airflow.md)
- [Dash](dash/dash.md)
- [Fake API](fake_shop_api/fake_shop_api.md)
- [SQL](sql/sql.md)
- [Documentação](documentacao/documentacao.md)

## Executar a documentação

Na raiz do projeto:

```bash
uv sync
uv run playwright install chromium
uv run python docs/serve_docs.py
```

O servidor utiliza MkDocs em `http://127.0.0.1:8000` e abre a página
com Playwright. Para encerrar, use `Ctrl+C`.