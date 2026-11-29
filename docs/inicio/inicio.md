# O problema — Atividade 01

## Contexto

A ShopBrasil é um marketplace cujo time de pricing consulta diariamente um
painel com quantidade de produtos e preços médios, mínimos e máximos por
categoria. Na situação inicial, um script Python agendado por `cron` coleta
os dados de uma API de catálogo e alimenta o painel.

Esse processo é frágil: uma instabilidade da API pode interromper a coleta
sem alertar a equipe; reexecutar o script pode duplicar registros; e cada
categoria nova exige mudanças manuais no código.

## Antes de executar: notificações por e-mail

O envio de alertas é opcional. Para receber e-mails de sucesso ou falha das
tasks, não basta informar seu endereço: o Airflow precisa também dos dados de
um servidor SMTP de saída e das credenciais aceitas pelo provedor. Nesta
aplicação, configure tudo no `.env`; o Docker Compose repassa as configurações
ao Airflow, sem precisar cadastrá-las na interface web. No PowerShell do VS
Code, com o terminal aberto na pasta que contém `docker-compose.yml`, execute:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

O comando cria `.env` apenas se ainda não existir, sem sobrescrever dados
existentes. No Bloco de Notas, preencha `AIRFLOW_SMTP_HOST`, `AIRFLOW_SMTP_PORT`,
`AIRFLOW_SMTP_STARTTLS`, `AIRFLOW_SMTP_SSL`, `AIRFLOW_SMTP_USER`,
`AIRFLOW_SMTP_PASSWORD` e `AIRFLOW_SMTP_MAIL_FROM` com os dados do provedor;
ative `SHOPBRASIL_ALERT_EMAILS` e informe o destinatário. Por exemplo, Gmail
usa `smtp.gmail.com`, porta `587`, STARTTLS ligado e SSL desligado, com senha
de app. O remetente é o endereço autorizado pelo provedor e pode ser a mesma
conta usada em `AIRFLOW_SMTP_USER`; o destinatário pode ser outro endereço.

`Copy-Item` é um comando de terminal, não deve ser colocado no
`docker-compose.yml`. O `.env.example` é só um modelo e o `.env` não deve ser
compartilhado nem enviado ao Git. Consulte o [Guia do usuário](../guia_do_usuario.md)
para exemplos detalhados de Gmail, Microsoft 365 e outros provedores. Se
configurar SMTP depois que os containers estiverem ativos, aplique as variáveis
recriando o scheduler:

```powershell
docker compose up -d --force-recreate airflow-scheduler
```

Consulte o [Guia do usuário](../guia_do_usuario.md) para obter os passos
completos de configuração, inicialização e teste do pipeline. Para provocar
retries e falha final sem editar a DAG, use o parâmetro `api_scenario` no
formulário **Trigger DAG**, conforme o guia.

## Objetivo

Substituir o script por um pipeline no Apache Airflow que consulte a
[FakeStore API](https://fakestoreapi.com/docs), calcule métricas por categoria
e grave os resultados no PostgreSQL analítico. A implementação também deve
ser modular, resiliente e simples de manter.

## Requisitos obrigatórios

### Fluxo e modelagem

- Usar a TaskFlow API (`@dag` e `@task`) e declarar dependências pela chamada
  das funções.
- Usar os retornos das tasks para XCom automático, transportando apenas os
  dados necessários.
- Deixar explícitas as topologias linear, fan-out por categoria e fan-in de
  consolidação.

### Agendamento e resiliência

- Agendar a execução diária às 06:00 no fuso `America/Sao_Paulo`, usando
  `pendulum`, `start_date` e `catchup=False`.
- Configurar retries e exponential backoff na task de ingestão.
- Tratar exceções com `try/except` e relançá-las com `raise` para que o Airflow
  aplique a política de retry.
- Configurar callbacks `on_failure_callback`, `on_retry_callback` e
  `on_success_callback` na task crítica.

### Processamento paralelo e organização

- Descobrir as categorias a partir dos dados coletados.
- Calcular métricas por categoria com Dynamic Task Mapping (`.expand(...)`).
- Usar o pool `ecommerce_pool` com dois slots para limitar a concorrência das
  tasks mapeadas.
- Organizar o pipeline em pelo menos dois `TaskGroups`, por exemplo, ingestão
  e análise.

### Persistência

- Gravar os resultados no PostgreSQL por meio de `PostgresHook` e de uma
  Connection configurada no Airflow.
- Tornar a escrita idempotente: reprocessar a mesma execução não deve duplicar
  linhas.

## Requisitos opcionais

- Implementar um operador customizado, como
  `ValidarProdutosOperator(BaseOperator)`, para validar o schema dos produtos.
- Manter, além do snapshot atual, tabelas append-only com histórico por
  execução para acompanhar a evolução dos preços.
- Configurar SLA ou um `on_failure_callback` que simule o envio de um alerta.

## Entrega

- Disponibilizar o projeto em um repositório Git e liberar acesso de
  visualização.
- Dockerizar os componentes necessários para executar o pipeline.

## Implementação neste projeto

A [documentação da DAG](../airflow/airflow.md) relaciona cada requisito ao
fluxo implementado. A [página de arquitetura](../arquitetura/arquitetura.md)
mostra como Airflow, APIs, PostgreSQL, Dash e Docker Compose se conectam.