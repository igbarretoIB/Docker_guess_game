# GitHub Actions — Guia completo

## 1. O que é GitHub Actions?

O **GitHub Actions** é uma plataforma de automação integrada ao GitHub que permite executar tarefas automaticamente a partir de eventos que acontecem em um repositório.

Ele permite automatizar diferentes etapas do desenvolvimento de software, como:

- Executar testes automaticamente.
- Verificar a qualidade do código.
- Instalar dependências.
- Construir aplicações.
- Validar arquivos de configuração.
- Construir imagens Docker.
- Publicar pacotes e aplicações.
- Executar processos de deploy.
- Automatizar tarefas administrativas do repositório.
- Criar rotinas agendadas.

O GitHub Actions faz parte do ecossistema de CI/CD (*Continuous Integration / Continuous Delivery ou Deployment*).

Por meio dele, é possível configurar processos que são executados automaticamente quando alguém envia código para o repositório, abre um Pull Request, cria uma versão ou solicita uma execução manual.

Documentação oficial:

[https://docs.github.com/pt/actions](https://docs.github.com/pt/actions)

## 2. Estado do GitHub Actions neste projeto

Antes de apresentar os exemplos, é importante distinguir os recursos da plataforma das automações efetivamente implementadas no Guess Game.

<badge color="warning">Estado verificado no ZIP analisado</badge>

**O projeto não possui workflows do GitHub Actions configurados.**

Na versão do repositório analisada para esta documentação:

- Não existe o diretório `.github/workflows/`.
- Não existem arquivos de workflow `.yml` ou `.yaml` nessa localização.
- Não há configuração de CI do GitHub Actions para executar automaticamente os testes do backend ou frontend.
- Não há workflow configurado para construir as imagens Docker.
- Não há workflow configurado para compilar ou publicar a documentação.
- Não há workflow de deploy automático.

Isso significa que os exemplos apresentados neste documento são materiais didáticos e propostas de implementação. Eles não representam automações que já estejam sendo executadas pelo repositório.

A ausência de workflows não impede o uso do GitHub Actions. Significa apenas que essa integração ainda não foi configurada no projeto.

### 2.1. Como interpretar os exemplos deste documento

Os exemplos são classificados em três categorias:

| Classificação | Significado |
|---|---|
| Conceito | Explicação geral de um recurso do GitHub Actions |
| Exemplo didático | Código ilustrativo para estudar ou adaptar |
| Proposta para o Guess Game | Sugestão de automação que poderia ser implementada no projeto |

**Importante:** encontrar um exemplo YAML nesta documentação não significa que exista um arquivo correspondente no repositório. Para uma automação ser executada pelo GitHub Actions, seu arquivo de workflow precisa ser criado e enviado ao GitHub no diretório `.github/workflows/`.

## 3. Para que serve o GitHub Actions?

O principal objetivo é automatizar tarefas que seriam executadas manualmente durante o desenvolvimento e a manutenção de um projeto.

Imagine um projeto desenvolvido com Python, Flask, React e Docker.

Sem automação, o desenvolvedor precisaria executar manualmente:

1. Instalar as dependências do backend.
2. Executar os testes do Python.
3. Instalar as dependências do frontend.
4. Executar os testes do frontend.
5. Construir a aplicação.
6. Verificar se a documentação está compilando.
7. Construir a imagem Docker.
8. Publicar a aplicação.

Com GitHub Actions, essas tarefas podem ser executadas automaticamente sempre que uma alteração for enviada ao GitHub, desde que os workflows correspondentes estejam configurados.

### 3.1. Principais aplicações

| Aplicação | Descrição |
|---|---|
| CI — Integração Contínua | Executar testes e validações a cada alteração |
| CD — Entrega Contínua | Preparar versões para publicação |
| CD — Implantação Contínua | Publicar automaticamente aplicações |
| Testes automatizados | Executar testes unitários, integração e E2E |
| Build | Compilar ou construir aplicações |
| Docker | Construir e publicar imagens de containers |
| Documentação | Validar e publicar documentação |
| Segurança | Executar verificações de vulnerabilidades |
| Automação administrativa | Gerenciar Issues, Pull Requests e labels |
| Agendamento | Executar rotinas em horários definidos |

Essas são possibilidades da plataforma, não funcionalidades que necessariamente estão configuradas em todo repositório.

## 4. Entendendo CI/CD

CI/CD é um conjunto de práticas utilizadas para automatizar e melhorar o processo de desenvolvimento, integração e entrega de software.

### 4.1. CI — Continuous Integration

**Integração Contínua** consiste em integrar frequentemente as alterações desenvolvidas pelos programadores a um repositório compartilhado.

A cada alteração, processos automatizados podem verificar se o código continua funcionando.

Exemplos:

- Executar testes unitários.
- Verificar erros de sintaxe.
- Validar dependências.
- Executar análise estática.
- Construir o projeto.
- Verificar se a aplicação compila.

O objetivo é identificar problemas rapidamente, antes que as alterações sejam integradas à versão principal.

### 4.2. CD — Continuous Delivery

**Entrega Contínua** é a prática de manter o software em condições de ser publicado a qualquer momento.

O processo automatiza a construção, validação e preparação de uma versão.

A publicação em produção pode continuar dependendo de uma aprovação manual.

### 4.3. CD — Continuous Deployment

**Implantação Contínua** amplia a automação: após passar pelas validações necessárias, o software é publicado automaticamente no ambiente de destino.

Por exemplo:

- Uma alteração é enviada ao GitHub.
- Os testes são executados.
- A aplicação é construída.
- Uma imagem Docker é gerada.
- A imagem é publicada em um registry.
- O ambiente de produção recebe a nova versão.

Esse processo exige workflows, credenciais, permissões e infraestrutura de publicação devidamente configurados.

### 4.4. Diferenças entre CI, Continuous Delivery e Continuous Deployment

| Conceito | Objetivo | Publicação em produção |
|---|---|---|
| CI | Validar e integrar alterações | Não necessariamente |
| Continuous Delivery | Preparar versões publicáveis | Normalmente depende de aprovação |
| Continuous Deployment | Automatizar todo o caminho até produção | Automática |

### 4.5. Fluxo conceitual de CI/CD

O diagrama abaixo representa um fluxo genérico de CI/CD. Ele não representa uma automação ativa no Guess Game.

```mermaid
flowchart TD
    A["Desenvolvedor altera o código"] --> B["git add"]
    B --> C["git commit"]
    C --> D["git push"]
    D --> E["GitHub recebe a alteração"]
    E --> F["GitHub Actions inicia o workflow"]
    F --> G["Instala dependências"]
    G --> H["Executa testes"]
    H --> I{"Testes passaram?"}
    I -->|Não| J["Workflow falha"]
    I -->|Sim| K["Build da aplicação"]
    K --> L["Publicação da versão"]
    L --> M["Deploy no ambiente"]
```

Para que esse fluxo aconteça automaticamente, é necessário implementar os workflows correspondentes.

## 5. Como funciona o GitHub Actions?

O GitHub Actions utiliza arquivos de configuração YAML para definir as automações.

Esses arquivos são chamados de **workflows**.

Um workflow descreve:

- Quando a automação deve ser executada.
- Em qual máquina os processos serão executados.
- Quais tarefas precisam ser realizadas.
- Quais comandos devem ser executados.
- Quais ações reutilizáveis serão utilizadas.
- Quais permissões são necessárias.

### 5.1. Estrutura de um workflow

Um workflow é composto por elementos principais:

| Elemento | Descrição |
|---|---|
| Workflow | Processo automatizado completo |
| Event | Evento que inicia a automação |
| Job | Conjunto de tarefas executadas em um ambiente |
| Runner | Máquina que executa um job |
| Step | Etapa individual de um job |
| Action | Componente reutilizável utilizado em uma etapa |
| Trigger | Configuração do evento que inicia o workflow |

### 5.2. Workflow

Um workflow é um processo automatizado definido em um arquivo YAML.

Um repositório pode possuir vários workflows, cada um responsável por uma finalidade.

**Exemplo didático de organização:**

```text
meu-projeto/
└── .github/
    └── workflows/
        ├── backend-tests.yml
        ├── frontend-tests.yml
        ├── docker-build.yml
        └── deploy.yml
```

Nesse exemplo:

- `backend-tests.yml`: executa os testes do backend.
- `frontend-tests.yml`: executa os testes do frontend.
- `docker-build.yml`: constrói imagens Docker.
- `deploy.yml`: realiza o processo de publicação.

Essa estrutura é ilustrativa. Ela não existe no Guess Game analisado.

### 5.3. Event

Um evento é uma atividade que inicia um workflow.

Exemplos:

| Evento | Quando acontece |
|---|---|
| `push` | Quando alterações são enviadas |
| `pull_request` | Quando um Pull Request é aberto ou atualizado |
| `workflow_dispatch` | Quando alguém solicita execução manual |
| `schedule` | Em horários agendados |
| `release` | Quando uma versão é publicada |
| `issues` | Quando uma Issue é criada, editada ou fechada |
| `issue_comment` | Quando um comentário é criado em uma Issue ou Pull Request |
| `workflow_run` | Quando outro workflow é concluído |

**Exemplo didático:**

```yaml
on:
  push:
    branches:
      - main
```

Esse workflow será iniciado quando houver um `push` para a branch `main`.

### 5.4. Job

Um job representa um conjunto de etapas que devem ser executadas em um runner.

Um workflow pode possuir vários jobs.

**Exemplo didático:**

```yaml
jobs:
  backend:
    runs-on: ubuntu-latest

  frontend:
    runs-on: ubuntu-latest
```

Nesse caso, existem dois jobs independentes:

- `backend`.
- `frontend`.

Por padrão, jobs independentes podem ser executados em paralelo.

### 5.5. Runner

Um runner é a máquina responsável por executar os jobs.

O GitHub disponibiliza ambientes hospedados para execução das automações.

Exemplos:

```yaml
runs-on: ubuntu-latest
```

```yaml
runs-on: windows-latest
```

```yaml
runs-on: macos-latest
```

Também é possível utilizar máquinas próprias, chamadas de *self-hosted runners*.

| Runner | Característica |
|---|---|
| GitHub-hosted | Máquina disponibilizada e gerenciada pelo GitHub |
| Self-hosted | Máquina própria configurada para executar workflows |

Um runner hospedado pelo GitHub normalmente recebe um ambiente novo para cada job. Portanto, não se deve presumir que arquivos ou instalações de um job estarão disponíveis em outro job.

### 5.6. Step

Um step é uma etapa individual dentro de um job.

Existem duas formas comuns de declarar etapas.

**Executando comandos com `run`:**

```yaml
steps:
  - name: Exibir mensagem
    run: echo "Olá, GitHub Actions!"
```

**Utilizando uma Action com `uses`:**

```yaml
steps:
  - name: Baixar código
    uses: actions/checkout@v4
```

O primeiro executa um comando diretamente no runner.

O segundo utiliza uma ação reutilizável.

### 5.7. Action

Uma Action é um componente reutilizável que executa uma tarefa específica.

Exemplos:

| Action | Finalidade |
|---|---|
| `actions/checkout` | Baixar o código do repositório |
| `actions/setup-python` | Configurar Python |
| `actions/setup-node` | Configurar Node.js |
| `actions/cache` | Armazenar e recuperar caches |
| `actions/upload-artifact` | Armazenar artefatos de execução |
| `actions/download-artifact` | Baixar artefatos de outra etapa ou job |

As Actions podem ser encontradas no GitHub Marketplace:

[https://github.com/marketplace?type=actions](https://github.com/marketplace?type=actions)

**Atenção:** antes de utilizar uma Action de terceiros, verifique sua origem, documentação, permissões e manutenção. Em ambientes que exigem maior controle da cadeia de fornecimento, considere fixar Actions em um SHA de commit completo, em vez de depender somente de uma tag.

## 6. Onde ficam os arquivos do GitHub Actions?

Os arquivos de configuração devem ser armazenados no diretório:

```text
.github/workflows/
```

A pasta `.github` fica na raiz do repositório.

**Estrutura genérica de exemplo:**

```text
meu-projeto/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── deploy.yml
│
├── src/
├── tests/
├── README.md
└── requirements.txt
```

O GitHub identifica os arquivos de workflow nessa localização.

**Situação do Guess Game:** o ZIP analisado não contém o diretório `.github/workflows/`. Portanto, os arquivos mostrados neste documento precisam ser criados antes que qualquer automação possa ser executada.

## 7. Criando o primeiro workflow

Nesta seção, será criado um exemplo simples para demonstrar como configurar uma automação.

**Exemplo didático — não implementado no Guess Game.**

### 7.1. Criando o diretório

Na raiz do projeto, crie:

```text
.github/workflows/
```

No Windows PowerShell, por exemplo:

```powershell
New-Item -ItemType Directory -Force .github/workflows
```

### 7.2. Criando o arquivo YAML

Crie o arquivo:

```text
.github/workflows/hello.yml
```

Conteúdo:

```yaml
name: Primeiro Workflow

on:
  workflow_dispatch:

jobs:
  exemplo:
    runs-on: ubuntu-latest

    steps:
      - name: Exibir mensagem
        run: echo "Olá, GitHub Actions!"
```

### 7.3. Entendendo o código

- `name`: define o nome do workflow.
- `on`: define os eventos que iniciam a execução.
- `workflow_dispatch`: permite iniciar manualmente o workflow.
- `jobs`: agrupa os trabalhos da automação.
- `exemplo`: identificador do job.
- `runs-on`: define o ambiente de execução.
- `steps`: lista as etapas.
- `name`: identifica a etapa.
- `run`: executa um comando no runner.

### 7.4. Enviando o workflow para o GitHub

Depois de criar o arquivo, ele precisa ser versionado e enviado ao repositório:

```bash
git add .github/workflows/hello.yml
git commit -m "Adiciona primeiro workflow"
git push
```

Após o envio, o workflow poderá aparecer na aba **Actions** do repositório.

A execução manual estará disponível porque o exemplo utiliza `workflow_dispatch`.

Esses comandos demonstram como adicionar uma automação; não indicam que o arquivo já exista no Guess Game.

## 8. Entendendo a sintaxe YAML

YAML é um formato de serialização de dados utilizado para configurar workflows.

Ele utiliza indentação e estruturas de chave e valor.

### 8.1. Pares chave e valor

```yaml
name: Testes do Backend
```

Nesse exemplo:

- `name` é a chave.
- `Testes do Backend` é o valor.

### 8.2. Listas

```yaml
branches:
  - main
  - develop
```

O caractere `-` representa um item da lista.

### 8.3. Objetos aninhados

```yaml
on:
  push:
    branches:
      - main
```

As indentacões indicam a hierarquia dos elementos.

### 8.4. Comentários

```yaml
# Workflow responsável por executar testes

name: Testes
```

O caractere `#` inicia um comentário.

### 8.5. Múltiplas linhas de comandos

```yaml
steps:
  - name: Instalar dependências
    run: |
      python -m pip install --upgrade pip
      pip install pytest
      pip install -r requirements.txt
```

O caractere `|` permite escrever vários comandos em um único bloco.

### 8.6. Cuidado com a indentação

YAML utiliza espaços para definir a hierarquia.

Problemas de indentação podem impedir a execução do workflow.

Não utilize tabulações para substituir espaços na indentação YAML.

## 9. Principais parâmetros de configuração

Os workflows possuem diversas propriedades que controlam seu comportamento.

### 9.1. `name`

Define o nome do workflow.

```yaml
name: Pipeline de Testes
```

### 9.2. `run-name`

Define o nome de uma execução específica.

```yaml
run-name: Testes iniciados por ${{ github.actor }}
```

### 9.3. `on`

Define os eventos que iniciam o workflow.

```yaml
on:
  push:
    branches:
      - main
```

### 9.4. `permissions`

Define as permissões concedidas ao `GITHUB_TOKEN`.

```yaml
permissions:
  contents: read
```

É recomendável conceder somente as permissões necessárias para a execução.

### 9.5. `env`

Define variáveis de ambiente.

```yaml
env:
  APP_ENV: testing
```

Uma variável pode ser definida no nível do workflow, do job ou de uma etapa.

### 9.6. `defaults`

Define configurações padrão para os comandos.

```yaml
defaults:
  run:
    shell: bash
```

Também é possível definir um diretório de trabalho:

```yaml
defaults:
  run:
    working-directory: frontend
```

### 9.7. `if`

Permite executar jobs ou steps somente quando uma condição é verdadeira.

```yaml
if: success()
```

### 9.8. `needs`

Define dependências entre jobs.

```yaml
jobs:
  testes:
    runs-on: ubuntu-latest

  build:
    needs: testes
    runs-on: ubuntu-latest
```

O job `build` aguarda a conclusão bem-sucedida de `testes`.

### 9.9. `timeout-minutes`

Define o tempo máximo de execução de um job ou step.

```yaml
jobs:
  testes:
    runs-on: ubuntu-latest
    timeout-minutes: 15
```

### 9.10. `concurrency`

Permite controlar execuções concorrentes.

```yaml
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
```

Esse exemplo cancela uma execução anterior do mesmo grupo quando uma nova execução é iniciada.

Os exemplos desta seção são fragmentos de configuração, não workflows completos.

## 10. Configurando os eventos (triggers)

Os eventos determinam quando um workflow será iniciado.

### 10.1. Executar após um push

```yaml
on:
  push:
    branches:
      - main
```

O workflow será iniciado após um `push` para `main`.

### 10.2. Executar em Pull Requests

```yaml
on:
  pull_request:
    branches:
      - main
```

O workflow será iniciado quando um Pull Request direcionado à branch `main` for aberto ou atualizado.

### 10.3. Executar em várias branches

```yaml
on:
  push:
    branches:
      - main
      - develop
```

### 10.4. Executar manualmente

```yaml
on:
  workflow_dispatch:
```

O workflow poderá ser iniciado manualmente pela interface do GitHub ou pela CLI.

### 10.5. Executar em horários agendados

```yaml
on:
  schedule:
    - cron: "0 8 * * 1"
```

O exemplo agenda uma execução às 08:00 UTC, às segundas-feiras.

### 10.6. Executar após uma publicação de versão

```yaml
on:
  release:
    types:
      - published
```

### 10.7. Filtrar por arquivos modificados

```yaml
on:
  push:
    paths:
      - "backend/**"
      - "tests/**"
```

Esse exemplo limita o acionamento do workflow a alterações nos caminhos especificados.

Os filtros de eventos devem ser planejados de acordo com as necessidades do projeto.

## 11. Variáveis, secrets e expressões

O GitHub Actions oferece recursos para configurar informações utilizadas durante a execução.

### 11.1. Variáveis de ambiente

Variáveis podem armazenar configurações que não precisam ser tratadas como segredos.

```yaml
env:
  APP_ENV: testing
  LOG_LEVEL: INFO
```

### 11.2. Secrets

Secrets armazenam informações confidenciais, como:

- Tokens de autenticação.
- Credenciais de serviços externos.
- Chaves de acesso.
- Senhas utilizadas em processos de deploy.

Essas informações devem ser cadastradas nas configurações do GitHub, e não diretamente no arquivo YAML.

### 11.3. Utilizando um secret

```yaml
steps:
  - name: Exemplo de autenticação
    env:
      API_TOKEN: ${{ secrets.API_TOKEN }}
    run: |
      echo "Token configurado para a execução"
```

Não imprima o valor do secret nos logs.

### 11.4. Diferença entre variables e secrets

| Recurso | Finalidade |
|---|---|
| Variables | Armazenar configurações não confidenciais |
| Secrets | Armazenar informações confidenciais |

### 11.5. Contextos do GitHub Actions

Os contextos disponibilizam informações sobre o evento, o repositório, a execução e outras propriedades.

Exemplos:

| Contexto | Informação |
|---|---|
| `github` | Informações do evento e do repositório |
| `env` | Variáveis de ambiente |
| `secrets` | Secrets disponíveis |
| `runner` | Informações do runner |
| `steps` | Resultados de etapas anteriores |
| `needs` | Resultados de jobs dos quais o job depende |

### 11.6. Expressões

As expressões permitem acessar valores e avaliar condições.

Exemplo:

```yaml
run: echo "Executado por ${{ github.actor }}"
```

As expressões utilizam a sintaxe `${{ ... }}`.

## 12. Criando uma automação de CI para Python

Nesta seção, será apresentado um exemplo de workflow para um projeto Python.

**Exemplo didático — proposta que poderia ser adaptada ao backend do Guess Game.**

Crie:

```text
.github/workflows/backend-tests.yml
```

Conteúdo:

```yaml
name: Backend - Testes

on:
  push:
    branches:
      - main

  pull_request:
    branches:
      - main

  workflow_dispatch:

permissions:
  contents: read

jobs:
  testes:
    name: Executar testes Python
    runs-on: ubuntu-latest

    steps:
      - name: Baixar código
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Instalar dependências
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest

      - name: Executar testes
        run: pytest -v
```

### 12.1. Explicando o processo

1. O GitHub recebe um `push` ou Pull Request direcionado à branch `main`.
2. O runner Ubuntu é disponibilizado.
3. A Action `checkout` baixa o código.
4. A Action `setup-python` configura o Python.
5. As dependências são instaladas.
6. O Pytest executa os testes.
7. Se os testes falharem, o job será marcado como falho.

**Atenção ao adaptar:** o exemplo pressupõe que `requirements.txt` está na raiz e que a instalação dessas dependências, junto ao Pytest, é suficiente para executar os testes. Verifique se o projeto precisa de dependências adicionais ou variáveis de ambiente.

Esse arquivo não existe no ZIP analisado e não deve ser considerado uma automação ativa.

## 13. Criando uma automação para Node.js e React

O GitHub Actions também pode automatizar testes e builds de aplicações JavaScript e React.

**Exemplo didático — proposta que poderia ser adaptada ao frontend do Guess Game.**

Crie:

```text
.github/workflows/frontend-tests.yml
```

Conteúdo:

```yaml
name: Frontend - Testes e Build

on:
  push:
    branches:
      - main

  pull_request:
    branches:
      - main

  workflow_dispatch:

permissions:
  contents: read

jobs:
  frontend:
    name: Testar e construir frontend
    runs-on: ubuntu-latest

    defaults:
      run:
        working-directory: frontend

    steps:
      - name: Baixar código
        uses: actions/checkout@v4

      - name: Configurar Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "18"
          cache: npm
          cache-dependency-path: frontend/package-lock.json

      - name: Instalar dependências
        run: npm ci

      - name: Executar testes
        run: npm test -- --watchAll=false

      - name: Gerar build
        run: npm run build
```

### 13.1. Entendendo `working-directory`

O parâmetro:

```yaml
defaults:
  run:
    working-directory: frontend
```

Define que os comandos `run` serão executados dentro da pasta `frontend`.

Isso evita a necessidade de repetir `cd frontend` em cada etapa.

### 13.2. Entendendo `npm ci`

O comando:

```bash
npm ci
```

Instala as dependências utilizando o arquivo `package-lock.json`.

É especialmente útil em pipelines automatizadas porque busca reproduzir as versões registradas no arquivo de lock.

**Atenção ao adaptar:** confirme se os scripts `test` e `build` estão definidos no `package.json` e se os comandos correspondem ao comportamento esperado do projeto.

Esse workflow também não está implementado no repositório analisado.

## 14. Criando um workflow com múltiplos jobs

Um workflow pode possuir vários jobs, cada um responsável por uma parte do processo.

**Exemplo didático:**

```yaml
name: Pipeline de CI

on:
  workflow_dispatch:

jobs:
  backend:
    name: Testes Backend
    runs-on: ubuntu-latest

    steps:
      - name: Executar etapa do backend
        run: echo "Executando validações do backend"

  frontend:
    name: Testes Frontend
    runs-on: ubuntu-latest

    steps:
      - name: Executar etapa do frontend
        run: echo "Executando validações do frontend"

  resultado:
    name: Resultado
    needs:
      - backend
      - frontend

    runs-on: ubuntu-latest

    steps:
      - name: Finalizar
        run: echo "Os jobs anteriores foram concluídos"
```

Nesse exemplo:

- `backend` e `frontend` são independentes.
- Os dois podem executar em paralelo.
- `resultado` depende da conclusão bem-sucedida dos dois jobs.

O parâmetro `needs` estabelece a dependência entre os jobs.

## 15. Estratégia Matrix

A estratégia Matrix permite executar o mesmo job em diferentes combinações de versões ou ambientes.

**Exemplo didático:**

```yaml
jobs:
  testes:
    runs-on: ubuntu-latest

    strategy:
      matrix:
        python-version:
          - "3.11"
          - "3.12"

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Exibir versão
        run: python --version
```

Nesse exemplo, o job será executado duas vezes, uma para cada versão do Python.

A Matrix é útil para verificar compatibilidade entre versões.

## 16. Cache de dependências

O cache permite reutilizar arquivos entre execuções, reduzindo o tempo de instalação de dependências.

### 16.1. Cache para Python

```yaml
- name: Configurar Python
  uses: actions/setup-python@v5
  with:
    python-version: "3.12"
    cache: pip
    cache-dependency-path: requirements.txt
```

### 16.2. Cache para Node.js

```yaml
- name: Configurar Node.js
  uses: actions/setup-node@v4
  with:
    node-version: "18"
    cache: npm
    cache-dependency-path: frontend/package-lock.json
```

O cache deve ser configurado considerando os arquivos de dependências efetivamente utilizados pelo projeto.

## 17. Armazenando artefatos

Artefatos são arquivos produzidos durante a execução de um workflow que podem ser armazenados para consulta ou reutilização.

Exemplos:

- Relatórios de testes.
- Arquivos de build.
- Logs.
- Pacotes gerados.
- Resultados de análise.

### 17.1. Enviando artefatos

```yaml
- name: Armazenar relatório
  uses: actions/upload-artifact@v4
  with:
    name: relatorio-testes
    path: reports/
```

### 17.2. Baixando artefatos

```yaml
- name: Baixar relatório
  uses: actions/download-artifact@v4
  with:
    name: relatorio-testes
    path: reports/
```

Os diretórios e arquivos indicados precisam existir e ser produzidos pelas etapas anteriores.

## 18. Criando um pipeline CI/CD com Docker

O GitHub Actions pode construir imagens Docker e publicá-las em um registry.

**Exemplo didático — não implementado no Guess Game.**

O exemplo abaixo demonstra apenas a construção de uma imagem Docker:

```yaml
name: Docker - Build

on:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Baixar código
        uses: actions/checkout@v4

      - name: Configurar Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Construir imagem do backend
        uses: docker/build-push-action@v6
        with:
          context: .
          file: backend/Dockerfile
          push: false
          tags: guessgame-backend:latest
```

### 18.1. Explicando o processo

1. O workflow é iniciado manualmente.
2. O código do repositório é baixado.
3. O Docker Buildx é configurado.
4. A imagem do backend é construída.
5. Como `push` está definido como `false`, a imagem não é publicada em um registry.

### 18.2. Onde encontrar a imagem?

Uma imagem construída em um runner pode ser utilizada durante aquele job, mas não deve ser considerada automaticamente publicada ou disponível em outro ambiente.

Para disponibilizar a imagem externamente, seria necessário configurar a autenticação e o envio para um registry, como o GitHub Container Registry.

### 18.3. Utilizando a imagem

Depois de uma construção local ou de uma publicação em registry, uma imagem pode ser utilizada com comandos Docker.

Exemplo:

```bash
docker images
docker run --rm guessgame-backend:latest
```

O comando de execução depende da configuração da aplicação e de suas variáveis de ambiente.

**Importante:** a existência dos Dockerfiles no projeto não significa que as imagens sejam construídas automaticamente pelo GitHub Actions. No projeto analisado, não existe workflow configurado para isso.

## 19. Criando um processo de deploy

O GitHub Actions também permite automatizar a publicação de aplicações.

Um processo de deploy normalmente envolve:

1. Construir a aplicação.
2. Executar validações.
3. Preparar os artefatos.
4. Autenticar no ambiente de destino.
5. Publicar a nova versão.
6. Verificar se a implantação foi concluída.

### 19.1. Exemplo conceitual de deploy

```yaml
name: Deploy

on:
  workflow_dispatch:

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
      - name: Baixar código
        uses: actions/checkout@v4

      - name: Exibir etapa de deploy
        run: echo "Aqui seria executado o processo de implantação"
```

Esse exemplo não realiza um deploy real. Ele apenas demonstra a estrutura de um job.

Para implementar uma publicação de verdade, seria necessário definir:

- O ambiente de destino.
- O método de implantação.
- As credenciais necessárias.
- Os secrets e as permissões.
- As etapas de validação.
- A estratégia de reversão em caso de falha.

### 19.2. Ambientes

O GitHub permite configurar ambientes para controlar processos de publicação.

Exemplos:

- `development`
- `staging`
- `production`

Ambientes podem utilizar secrets próprios e regras de proteção, como aprovações obrigatórias.

**Situação do Guess Game:** não há workflow de deploy configurado no material analisado.

## 20. Segurança nos workflows

Workflows podem acessar o código, executar comandos e utilizar credenciais. Por isso, devem ser configurados com atenção.

### 20.1. Utilize permissões mínimas

Conceda somente as permissões necessárias.

```yaml
permissions:
  contents: read
```

### 20.2. Não coloque credenciais diretamente no YAML

Evite armazenar tokens, senhas ou chaves de acesso diretamente nos arquivos versionados.

Utilize os Secrets do GitHub.

### 20.3. Tenha cuidado com Pull Requests externos

Workflows acionados por Pull Requests de usuários externos exigem atenção especial, principalmente quando envolvem acesso a secrets ou permissões de escrita.

### 20.4. Verifique as Actions utilizadas

Antes de utilizar uma Action, verifique:

- Origem.
- Reputação.
- Manutenção.
- Documentação.
- Permissões necessárias.
- Histórico de segurança.

### 20.5. Não exponha secrets nos logs

Evite imprimir variáveis confidenciais nos comandos executados pelo runner.

### 20.6. Utilize ambientes protegidos

Para processos de deploy, considere utilizar ambientes com aprovação manual e regras de proteção.

## 21. Acessando e acompanhando os workflows

Depois que um workflow é criado e enviado ao GitHub, suas execuções podem ser acompanhadas pela interface do repositório.

### 21.1. Acessando a aba Actions

1. Abra o repositório no GitHub.
2. Acesse a aba **Actions**.
3. Selecione o workflow desejado.
4. Consulte o histórico de execuções.
5. Abra uma execução para visualizar seus jobs e steps.

Se não houver workflows configurados, não haverá execuções correspondentes a eles.

### 21.2. Estados de execução

| Estado | Significado |
|---|---|
| Success | Execução concluída com sucesso |
| Failure | Execução falhou |
| Cancelled | Execução cancelada |
| In progress | Execução em andamento |
| Queued | Execução aguardando um runner |
| Skipped | Execução ignorada por uma condição |

### 21.3. Executando manualmente

Um workflow com o evento `workflow_dispatch` pode ser iniciado manualmente pela interface do GitHub.

Essa opção somente estará disponível depois que o workflow correspondente tiver sido criado, enviado ao repositório e reconhecido pelo GitHub.

## 22. Utilizando GitHub CLI para gerenciar workflows

A GitHub CLI (`gh`) permite interagir com repositórios e workflows pelo terminal.

Documentação:

[https://cli.github.com/](https://cli.github.com/)

Os exemplos abaixo pressupõem que o GitHub CLI está instalado, autenticado e que o repositório atual está associado a um projeto no GitHub.

### 22.1. Listar workflows

```bash
gh workflow list
```

### 22.2. Visualizar detalhes de um workflow

```bash
gh workflow view
```

### 22.3. Executar workflow manualmente

```bash
gh workflow run ci.yml
```

O workflow precisa existir e possuir o evento `workflow_dispatch`.

### 22.4. Listar execuções

```bash
gh run list
```

### 22.5. Consultar uma execução

```bash
gh run view RUN_ID
```

### 22.6. Visualizar logs

```bash
gh run view RUN_ID --log
```

### 22.7. Acompanhar uma execução

```bash
gh run watch RUN_ID
```

### 22.8. Cancelar uma execução

```bash
gh run cancel RUN_ID
```

### 22.9. Reexecutar um workflow

```bash
gh run rerun RUN_ID
```

### 22.10. Desabilitar um workflow

```bash
gh workflow disable ci.yml
```

### 22.11. Habilitar um workflow

```bash
gh workflow enable ci.yml
```

### 22.12. Excluir uma execução

```bash
gh run delete RUN_ID
```

Esses comandos são exemplos de gerenciamento. No estado atual do Guess Game analisado, não há workflows próprios para listar, executar ou administrar.

## 23. Principais comandos e recursos do GitHub Actions

| Recurso | Finalidade |
|---|---|
| `actions/checkout` | Baixar o código do repositório |
| `actions/setup-python` | Configurar Python |
| `actions/setup-node` | Configurar Node.js |
| `actions/cache` | Gerenciar cache |
| `actions/upload-artifact` | Armazenar artefatos |
| `actions/download-artifact` | Recuperar artefatos |
| `workflow_dispatch` | Permitir execução manual |
| `schedule` | Agendar execuções |
| `needs` | Definir dependências entre jobs |
| `permissions` | Controlar permissões |
| `concurrency` | Controlar execuções concorrentes |

## 24. Estrutura recomendada de workflows para o Guess Game

Esta seção apresenta uma **proposta de organização futura**, considerando os componentes existentes no projeto.

A estrutura abaixo não representa a organização atual do repositório:

```text
Kubernetes_guess_game/
│
├── .github/
│   └── workflows/
│       ├── backend-tests.yml
│       ├── frontend-tests.yml
│       ├── docs-build.yml
│       ├── docker-build.yml
│       └── deploy.yml
│
├── backend/
│   └── Dockerfile
│
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   └── package-lock.json
│
├── docs/
│   ├── Dockerfile
│   └── ...
│
├── guess/
├── repository/
├── tests/
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

### 24.1. Backend

Um workflow do backend poderia:

1. Configurar Python.
2. Instalar dependências.
3. Executar Pytest.
4. Validar o funcionamento dos módulos.

### 24.2. Frontend

Um workflow do frontend poderia:

1. Configurar Node.js.
2. Instalar dependências com `npm ci`.
3. Executar Jest.
4. Executar verificações de build.
5. Opcionalmente, executar testes E2E com Cypress.

### 24.3. Documentação

Um workflow de documentação poderia:

1. Instalar dependências do MkDocs.
2. Executar `mkdocs build --strict`.
3. Validar os arquivos Markdown e links conforme as ferramentas configuradas.
4. Publicar a documentação, caso exista um ambiente de hospedagem.

### 24.4. Docker

Um workflow Docker poderia:

1. Construir a imagem do backend.
2. Construir a imagem do frontend.
3. Construir a imagem da documentação.
4. Validar os Dockerfiles.
5. Publicar imagens em um registry.

**Importante:** essas são responsabilidades possíveis, não automações implementadas. Os comandos e caminhos definitivos devem acompanhar os arquivos de dependências, scripts e Dockerfiles efetivamente existentes no repositório.

## 25. Exemplo de pipeline integrada para o Guess Game

A seguir, uma proposta didática de pipeline que reúne validações do backend e frontend em jobs independentes e condiciona um job final ao sucesso dos dois.

**Este workflow não existe no ZIP analisado.** Para utilizá-lo, seria necessário criar o arquivo `.github/workflows/ci.yml`, revisar os comandos e enviá-lo ao repositório.

Crie:

```text
.github/workflows/ci.yml
```

Conteúdo:

```yaml
name: Guess Game - CI

on:
  push:
    branches:
      - main
      - develop

  pull_request:
    branches:
      - main

  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true

jobs:
  backend:
    name: Testes Backend
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Instalar dependências
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest

      - name: Executar testes
        run: pytest -v

  frontend:
    name: Testes Frontend
    runs-on: ubuntu-latest

    defaults:
      run:
        working-directory: frontend

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Configurar Node.js
        uses: actions/setup-node@v4
        with:
          node-version: "18"
          cache: npm
          cache-dependency-path: frontend/package-lock.json

      - name: Instalar dependências
        run: npm ci

      - name: Executar testes
        run: npm test -- --watchAll=false

      - name: Gerar build
        run: npm run build

  resultado:
    name: Validar Pipeline
    needs:
      - backend
      - frontend

    runs-on: ubuntu-latest

    steps:
      - name: Pipeline concluída
        run: echo "Backend e frontend validados com sucesso!"
```

### 25.1. Como funciona a pipeline?

O evento `push` inicia a execução quando há alterações nas branches `main` ou `develop`.

O evento `pull_request` executa as validações quando um Pull Request é direcionado à branch `main`.

O job `backend` executa os testes Python.

O job `frontend` instala as dependências, executa os testes e gera o build React.

Os dois jobs podem executar em paralelo.

O job `resultado` utiliza `needs` para aguardar o sucesso dos dois jobs.

Se algum dos jobs falhar, o job `resultado` será ignorado por padrão.

### 25.2. Observações para adaptar ao projeto

Antes de utilizar esse exemplo:

- Confira se `requirements.txt` está na raiz.
- Confira se o Pytest consegue importar os pacotes do projeto.
- Confira se o frontend possui o script `test`.
- Confira se o script `build` está configurado.
- Confira se as versões do Python e Node.js correspondem às versões utilizadas no desenvolvimento.
- Confira se as dependências de teste estão declaradas corretamente.
- Verifique se os testes dependem de banco de dados ou de variáveis de ambiente adicionais.

A pipeline deve reproduzir, sempre que possível, as condições necessárias para validar o projeto.

**Até que esse arquivo seja efetivamente criado e enviado ao GitHub, a pipeline permanece apenas uma proposta documentada.**

## 26. Problemas comuns

### 26.1. Workflow não executa

Verifique:

- Se o arquivo está em `.github/workflows/`.
- Se a extensão é `.yml` ou `.yaml`.
- Se a sintaxe YAML está correta.
- Se o evento configurado corresponde à ação realizada.
- Se a branch está contemplada no filtro.
- Se o workflow está habilitado.
- Se o arquivo foi enviado ao GitHub.

### 26.2. Erro de sintaxe YAML

Problemas de indentação podem impedir o carregamento do workflow.

Verifique:

- Espaços utilizados.
- Hierarquia das chaves.
- Listas.
- Aspas.
- Dois-pontos.
- Expressões.

Não utilize tabulações para substituir espaços na indentação YAML.

### 26.3. Erro: arquivo não encontrado

Exemplo:

```text
requirements.txt: No such file or directory
```

Isso pode acontecer quando o workflow tenta acessar um arquivo que está em outro diretório.

Utilize:

```yaml
defaults:
  run:
    working-directory: backend
```

Ou ajuste o caminho no comando.

### 26.4. Erro na instalação das dependências

Confira:

- Se o arquivo de dependências existe.
- Se as versões são compatíveis.
- Se os pacotes estão disponíveis.
- Se o Python ou Node.js configurado é compatível.
- Se a instalação funciona localmente.

### 26.5. Erro de autenticação durante deploy

Verifique:

- Se o secret foi cadastrado.
- Se o nome utilizado no YAML corresponde ao nome do secret.
- Se o token não expirou.
- Se as permissões são suficientes.
- Se o ambiente possui regras de aprovação.

### 26.6. Job fica aguardando

Verifique:

- Disponibilidade de runners.
- Configuração dos labels.
- Configuração do runner próprio.
- Limites de uso e concorrência.

### 26.7. Testes funcionam localmente, mas falham no GitHub

Diferenças de ambiente podem causar falhas.

Verifique:

- Versões de dependências.
- Variáveis de ambiente.
- Sistema operacional.
- Caminhos de arquivos.
- Diferenças entre maiúsculas e minúsculas.
- Serviços externos.
- Configurações de banco de dados.

## 27. Boas práticas

1. **Separe workflows por responsabilidade:** testes, documentação, build e deploy podem ter arquivos independentes.
2. **Execute testes em Pull Requests:** isso evita integrar código que não passou nas validações.
3. **Utilize permissões mínimas:** conceda apenas os acessos necessários.
4. **Proteja credenciais:** utilize Secrets e não publique tokens no YAML.
5. **Utilize cache:** reduza o tempo de instalação de dependências.
6. **Utilize artefatos:** armazene relatórios e builds que precisam ser consultados depois.
7. **Configure timeouts:** evite jobs executando indefinidamente.
8. **Utilize branches e ambientes protegidos:** controle o processo de publicação.
9. **Revise Actions de terceiros:** verifique origem, manutenção e permissões.
10. **Mantenha dependências atualizadas:** acompanhe as versões das Actions e das ferramentas utilizadas.
11. **Evite duplicação:** centralize etapas comuns quando fizer sentido.
12. **Monitore falhas:** acompanhe logs e corrija problemas de execução.
13. **Documente o estado real:** diferencie configurações implementadas de exemplos e propostas futuras.

## 28. Referências oficiais

- [GitHub Actions — Documentação oficial](https://docs.github.com/pt/actions)
- [Entendendo o GitHub Actions](https://docs.github.com/pt/actions/get-started/understand-github-actions)
- [Sintaxe de workflow](https://docs.github.com/pt/actions/reference/workflows-and-actions/workflow-syntax)
- [Eventos que disparam workflows](https://docs.github.com/pt/actions/reference/workflows-and-actions/events-that-trigger-workflows)
- [Criando workflows](https://docs.github.com/pt/actions/how-tos/write-workflows)
- [Gerenciando execuções de workflow](https://docs.github.com/pt/actions/how-tos/manage-workflow-runs)
- [Utilizando secrets](https://docs.github.com/pt/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets)
- [Utilizando variáveis](https://docs.github.com/pt/actions/how-tos/write-workflows/choose-what-workflows-do/use-variables)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)
- [GitHub CLI](https://cli.github.com/)

## 29. Resumo

O GitHub Actions permite automatizar processos de desenvolvimento por meio de arquivos YAML armazenados no diretório `.github/workflows/`.

Os principais conceitos são:

| Conceito | Responsabilidade |
|---|---|
| Workflow | Define o processo automatizado |
| Event | Determina quando executar |
| Job | Agrupa tarefas |
| Runner | Executa os jobs |
| Step | Representa uma etapa |
| Action | Executa uma tarefa reutilizável |
| Secrets | Armazena informações confidenciais |
| Variables | Armazena configurações |
| Artifacts | Armazena arquivos gerados |
| Environment | Representa um ambiente de publicação |

O fluxo básico de CI/CD pode ser representado por:

```text
Desenvolvimento
      |
      v
Git add / Git commit
      |
      v
Git push / Pull Request
      |
      v
GitHub Actions
      |
      v
Instalação de dependências
      |
      v
Testes automatizados
      |
      v
Build da aplicação
      |
      v
Publicação da versão
      |
      v
Deploy
```

**Situação atual do Guess Game:** o projeto possui código, testes, Dockerfiles e documentação, mas o ZIP analisado não contém workflows do GitHub Actions. Portanto, os processos de CI/CD apresentados neste documento são exemplos didáticos e propostas de implementação, não automações já configuradas ou executadas pelo repositório.

**Conceito central:** o GitHub Actions transforma tarefas manuais em processos automatizados, permitindo validar, construir, testar e publicar aplicações de maneira padronizada, repetível e integrada ao fluxo de trabalho do GitHub. Para obter esses benefícios no Guess Game, será necessário criar, validar e versionar os workflows correspondentes.