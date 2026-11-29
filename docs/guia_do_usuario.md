# ShopBrasil — Guia do usuário

Aplicação de demonstração que coleta produtos da FakeStore API, calcula
métricas por categoria com Apache Airflow, armazena os resultados em
PostgreSQL e os apresenta em um dashboard Plotly Dash.

## 1. Configure o e-mail (opcional)

As notificações são opcionais; a aplicação também funciona sem SMTP. Se quiser
receber alertas de sucesso ou falha das tasks, configure o `.env` antes de
iniciar os containers. Os comandos abaixo são executados no terminal PowerShell
integrado do VS Code, não dentro do `docker-compose.yml`.

**Informar apenas o seu endereço de e-mail não é suficiente para enviar.**
O endereço em `SHOPBRASIL_ALERT_EMAILS` é o destinatário. O Airflow também
precisa de um servidor de saída SMTP, porta, modo de conexão e, normalmente,
usuário e senha autorizados pelo provedor. Nesta aplicação, esses parâmetros
são carregados do `.env` pelo Docker Compose e passados ao Airflow; não são
configurados na tela web do Airflow.

Abra o terminal integrado (menu **Terminal > Novo Terminal**) e navegue até a
pasta do projeto — a mesma pasta que contém `docker-compose.yml` e
`.env.example`. Se o terminal já abriu nessa pasta, pule o primeiro comando:

```powershell
Set-Location "C:\caminho\para\shopbrasil-airflow"
Get-ChildItem docker-compose.yml, .env.example
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

No `Set-Location`, substitua o caminho de exemplo pelo local onde clonou o
repositório. `Get-ChildItem` deve encontrar os dois arquivos; se não encontrar,
o terminal está na pasta errada. O comando condicional copia o modelo somente
se `.env` ainda não existir, preservando uma configuração existente.
`notepad .env` abre o arquivo para edição. No Linux ou macOS, use
`cp .env.example .env` apenas na primeira configuração e seu editor de texto
habitual.

No `.env`, configure **tanto o servidor SMTP quanto o destinatário**. Exemplo
para Gmail (use uma senha de app; não a senha normal da conta):

```env
AIRFLOW_SMTP_HOST=smtp.gmail.com
AIRFLOW_SMTP_PORT=587
AIRFLOW_SMTP_STARTTLS=true
AIRFLOW_SMTP_SSL=false
AIRFLOW_SMTP_USER=sua-conta@gmail.com
AIRFLOW_SMTP_PASSWORD=sua-senha-de-app
AIRFLOW_SMTP_MAIL_FROM=sua-conta@gmail.com
SHOPBRASIL_ALERT_EMAILS=seu-email@exemplo.com
```

Esse é apenas um exemplo: substitua os valores pelos dados da sua conta e
provedor. `AIRFLOW_SMTP_USER` e `AIRFLOW_SMTP_PASSWORD` autenticam no servidor;
`AIRFLOW_SMTP_MAIL_FROM` é o remetente aceito pelo provedor e, no exemplo
Gmail, é a mesma conta autenticada. `SHOPBRASIL_ALERT_EMAILS` é quem recebe
os alertas e pode ser diferente do remetente. Para vários destinatários,
separe os endereços por vírgula.

### Gmail: criar uma senha de app

O Gmail exige uma senha de app para o SMTP deste projeto; a senha normal da
conta não deve ser usada. Acesse a [Segurança da Conta Google](https://myaccount.google.com/security)
e:

1. Ative a **Verificação em duas etapas** na conta Gmail que será o remetente.
2. Depois de ativá-la, abra [Senhas de app](https://myaccount.google.com/apppasswords)
   e entre novamente, se solicitado.
3. Crie uma senha de app com um nome identificável, por exemplo
   `ShopBrasil Airflow`, e gere a senha.
4. Copie a senha de 16 caracteres e guarde-a em local seguro. No `.env`, informe
   sem os espaços de formatação que podem aparecer na tela.

Preencha no `.env` com seus endereços reais:

```env
AIRFLOW_SMTP_HOST=smtp.gmail.com
AIRFLOW_SMTP_PORT=587
AIRFLOW_SMTP_STARTTLS=true
AIRFLOW_SMTP_SSL=false
AIRFLOW_SMTP_USER=sua-conta@gmail.com
AIRFLOW_SMTP_PASSWORD=senha-de-app-gerada-pelo-google
AIRFLOW_SMTP_MAIL_FROM=sua-conta@gmail.com
SHOPBRASIL_ALERT_EMAILS=destinatario@exemplo.com
```

`AIRFLOW_SMTP_USER` e `AIRFLOW_SMTP_MAIL_FROM` devem normalmente ser a conta
Gmail que gerou a senha de app. O destinatário pode ser outro endereço. Se a
opção **Senhas de app** não aparecer, a conta pode ser corporativa/escolar,
estar sob Proteção Avançada ou ter uma política que não permite esse método;
consulte o administrador ou use um relay SMTP aprovado. Se mudar a senha
principal da Conta Google, as senhas de app podem ser revogadas e será
necessário gerar outra.

### Microsoft 365: habilitar SMTP AUTH na caixa

O SMTP AUTH precisa ser permitido para a caixa que autenticará no envio. Em
geral, essa alteração exige um administrador do Microsoft 365:

1. Entre no [Centro de administração do Microsoft 365](https://admin.microsoft.com).
2. Acesse **Usuários > Usuários ativos** e selecione a caixa de e-mail que a
   aplicação usará como remetente.
3. Abra **Email > Gerenciar aplicativos de email**.
4. Marque **SMTP autenticado (Authenticated SMTP)** e salve.
5. Se a opção não estiver disponível ou o envio continuar bloqueado, peça ao
   administrador do Exchange para verificar a política SMTP AUTH da organização,
   da caixa e as políticas de segurança. Não desative MFA nem os padrões de
   segurança da organização apenas para fazer o teste.

Consulte também o procedimento oficial de
[habilitação de SMTP AUTH no Exchange Online](https://learn.microsoft.com/exchange/clients-and-mobile-in-exchange-online/authenticated-client-smtp-submission#enable-smtp-auth-for-specific-mailboxes).

**Limite importante deste projeto:** o backend de e-mail atualmente usado pelo
Airflow autentica com usuário e senha SMTP; ele não obtém tokens OAuth. O
Microsoft 365 oferece SMTP AUTH com OAuth, mas configurar `AIRFLOW_SMTP_USER` e
`AIRFLOW_SMTP_PASSWORD` não implementa OAuth. Segundo a [linha do tempo atual
da Microsoft](https://techcommunity.microsoft.com/blog/exchange/updated-exchange-online-smtp-auth-basic-authentication-deprecation-timeline/4489835),
o comportamento da autenticação básica SMTP AUTH permanece inalterado até
dezembro de 2026; no final desse mês ela ficará desativada por padrão nos
tenants existentes. Portanto, o exemplo abaixo só funciona se o tenant e a
caixa ainda permitirem explicitamente autenticação básica SMTP. Para tenants
com OAuth obrigatório, a aplicação precisa de uma alteração de código para
OAuth ou de um relay SMTP compatível; editar somente o `.env` não basta.

Se o administrador confirmar que a autenticação básica SMTP é permitida para
essa caixa, os valores são:

```env
AIRFLOW_SMTP_HOST=smtp.office365.com
AIRFLOW_SMTP_PORT=587
AIRFLOW_SMTP_STARTTLS=true
AIRFLOW_SMTP_SSL=false
AIRFLOW_SMTP_USER=sua-caixa@seudominio.com
AIRFLOW_SMTP_PASSWORD=senha-permitida-pela-politica-da-organizacao
AIRFLOW_SMTP_MAIL_FROM=sua-caixa@seudominio.com
SHOPBRASIL_ALERT_EMAILS=destinatario@exemplo.com
```

Use como remetente a própria caixa autenticada; se usar outra, ela precisa ter
permissão **Enviar como (Send As)**. Não desative MFA ou políticas
organizacionais para contornar uma recusa de autenticação: solicite ao
administrador um método aprovado. Para outros provedores, use os parâmetros
SMTP oficiais deles. Não misture STARTTLS e SSL: para a porta 587, normalmente
STARTTLS fica ligado e SSL desligado.

Não cole comandos nem credenciais no `docker-compose.yml`. O Compose lê
automaticamente as variáveis do `.env` ao executar comandos na pasta do
projeto; o `docker-compose.yml` encaminha as variáveis SMTP para os serviços
do Airflow. O `.env` é local e não deve ser compartilhado nem enviado ao Git;
o `.env.example` é apenas um modelo, não é carregado automaticamente pelo
Compose.

Os e-mails são enviados por task concluída com sucesso ou falha, inclusive
tasks mapeadas por categoria. Retries são registrados nos logs, sem e-mail.
Depois de salvar o `.env`, inicie a aplicação conforme a próxima seção. Se
alterar as configurações com os containers já iniciados, recrie o scheduler:

```powershell
docker compose up -d --force-recreate airflow-scheduler
```

Para verificar erros recentes de conexão/autenticação depois de disparar uma
DAG, consulte `docker compose logs --since 10m airflow-scheduler`. Confirme
também a entrega na caixa de entrada e na pasta de spam. Não coloque senhas ou
tokens nos logs, no Git ou no chat.

## 2. Inicie a aplicação

Pré-requisitos: Docker Desktop ou Docker Engine com Docker Compose. No
terminal, a partir da pasta que contém `docker-compose.yml`, execute:

```bash
docker compose up -d --build
docker compose ps
```

Confirme que os serviços estão ativos. A inicialização do Airflow cria a
Connection `postgres_lab` e o pool `ecommerce_pool`. Para consultar os logs:

```bash
docker compose logs airflow-init
```

`airflow-init` é um serviço de execução única e deve terminar com código 0;
os demais serviços permanecem ativos.

## 3. Acesse os componentes

| Componente | Endereço | Como usar |
|---|---|---|
| Airflow | [http://localhost:8080](http://localhost:8080) | Entre com `admin` / `admin` e consulte ou dispare a DAG. |
| Dashboard | [http://localhost:8050](http://localhost:8050) | Consulte preços por categoria, histórico de produtos e execuções. |
| Documentação | [http://localhost:8000](http://localhost:8000) | Leia os guias de arquitetura, Airflow, Docker, SQL e API. |
| Fake API | [http://localhost:5001/docs](http://localhost:5001/docs) | Explore e teste os endpoints da API local. |
| PostgreSQL analítico | `localhost:5433` | Banco `labdb`, usuário `lab`, senha `lab123`. |

O banco de metadados do Airflow não publica uma porta no host; os containers
se comunicam com ele pela rede interna do Compose.

Se você já tinha um volume PostgreSQL analítico de uma versão anterior,
aplique o schema atualizado para criar a tabela de registro dos testes:

```powershell
Get-Content -Raw .\sql\init.sql | docker compose exec -T postgres-lab psql -U lab -d labdb
```

## 4. Teste a Fake API e observe as falhas

A Fake API local simula duas respostas HTTP 500 em `GET /data`. A terceira
chamada consulta a FakeStore API pública e retorna os produtos (HTTP 200 se a
fonte externa estiver disponível). `/status` mostra separadamente as chamadas
a `/data` (`call_count`) e a `/data/always-fail` (`always_fail_call_count`).
Consultar `/status` não incrementa nenhum contador.

1. Abra [http://localhost:5001/reset](http://localhost:5001/reset) para zerar
   o contador.
2. Consulte [http://localhost:5001/status](http://localhost:5001/status).
   O estado inicial esperado é `call_count: 0` e `remaining_failures: 2`.
3. Abra [http://localhost:5001/data](http://localhost:5001/data) três vezes.
   As duas primeiras respostas devem ser HTTP 500; a terceira será HTTP 200
   se a FakeStore API estiver acessível.
4. Consulte `/status` novamente. Após três chamadas, o esperado é
   `call_count: 3` e `remaining_failures: 0`.

`GET /data/always-fail` responde HTTP 500 em todas as chamadas. Além de testá-la
diretamente, você pode selecioná-la no Airflow para forçar a task a esgotar os
retries e falhar.

## 5. Execute o pipeline e contabilize os retries

Na execução manual da DAG, o parâmetro `api_scenario` seleciona um endpoint
local conhecido; não é necessário editar o código nem informar uma URL
arbitrária. Os cenários `test_*` são registrados com `test=True` nos logs do
Airflow e na tabela de execuções do Dash. Antes de cada teste, abra
[http://localhost:5001/reset](http://localhost:5001/reset) para zerar os
contadores e evite chamadas manuais à API durante a execução.

1. Confirme que os containers estão ativos com `docker compose ps`.
2. Acesse [http://localhost:8080](http://localhost:8080) e entre com
   `admin` / `admin`.
3. Na lista **DAGs**, localize `shopbrasil_precificacao_diaria`. Se a DAG
   estiver pausada, use o controle da coluna **Paused** para ativá-la.
4. Clique no identificador da DAG para abrir seus detalhes e, no canto
   superior direito, clique em **Trigger DAG** (ícone de reprodução). Também
   é possível usar o botão de disparo na própria linha da DAG.
5. No formulário de disparo, localize `api_scenario` e escolha:

   - **`normal`**: chama `/data` sem marcar a execução como teste.
   - **`test_transient`**: chama `/data` e marca `test=True`. Antes de
     disparar, confirme que chamou `/reset`; as duas primeiras tentativas
     recebem HTTP 500 e a terceira consulta a FakeStore. O esperado é dois
     retries, sucesso na terceira tentativa e `call_count: 3` em `/status`.
   - **`test_permanent_failure`**: chama `/data/always-fail` e marca
     `test=True`. Todas as tentativas recebem HTTP 500; após quatro retries,
     a task termina como **failed** na quinta tentativa. O esperado é
     `always_fail_call_count: 5` em `/status`.

6. Clique em **Trigger** para iniciar a execução. Não é necessário editar a
   DAG, informar uma URL ou definir `test=True` separadamente: os cenários
   `test_*` ativam essa marca automaticamente.
7. Abra a execução recém-criada em **Grid** ou **Graph**. Selecione
   `ingestao.buscar_produtos` para abrir os logs. Cada nova tentativa aparece
   como retry; os logs identificam `test=True` e `api_scenario`. O intervalo
   começa em dois minutos, aumenta com backoff exponencial e é limitado a
   quinze minutos.
8. No cenário de falha permanente, aguarde todos os retries antes de esperar
   o estado final **failed** e o registro de teste no Dash. Com SMTP
   configurado, o alerta final inclui `[TESTE]` no assunto.
9. Acesse [http://localhost:8050/execucoes](http://localhost:8050/execucoes).
   Clique em **Atualizar execuções** ou aguarde a atualização automática.
   Confira as colunas `test` e `api_scenario` nas tabelas de DAGs e tasks.
10. A execução `test_permanent_failure` não chega à persistência; ela aparece
    no monitoramento com `test=True`, mas não grava novas métricas de preço.

O cenário `normal` é o padrão para execuções agendadas. Como os contadores da
Fake API ficam em memória, use `/reset` para repetir o cenário `test_transient`.
No Dash, a página **Monitoramento de execuções** apresenta as colunas
`api_scenario` e `test` nas tabelas de DAGs e tasks. Uma execução
`test_permanent_failure` falha antes de persistir métricas e não atualiza os
gráficos de preços.

## 6. Consulte o Dashboard e a documentação

Após uma execução bem-sucedida, abra o Dashboard. O botão **Atualizar dados**
recarrega as métricas; use a seleção de produto para consultar a evolução
histórica de preços.

A documentação técnica está disponível em
[http://localhost:8000](http://localhost:8000). Para iniciar o servidor local
com Playwright em vez do container, na raiz do projeto execute:

```bash
uv sync
uv run playwright install chromium
uv run python docs/serve_docs.py
```

O modelo, as tabelas e exemplos de consulta estão em `sql/sql.md`. O script
`sql/init.sql` é executado automaticamente somente quando o PostgreSQL
inicializa um volume vazio; instruções para volumes existentes estão em
`docker/docker.md`.

## 7. Pare a aplicação

```bash
docker compose down
```

Esse comando remove os containers, mas preserva os volumes e os dados.
**`docker compose down -v` também apaga os volumes persistidos.**

> **Credenciais de laboratório:** `admin/admin` e `lab/lab123` são valores
> didáticos. Não os utilize em produção.
