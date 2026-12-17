# GitHub CLI (`gh`)

## 1. Introdução ao GitHub CLI

O **GitHub CLI**, também conhecido pelo comando `gh`, é uma ferramenta oficial e gratuita do GitHub que permite interagir com a plataforma diretamente pelo terminal.

Com ele, é possível executar diversas operações que normalmente seriam realizadas pela interface web do GitHub, como:

- Criar, visualizar e administrar repositórios.
- Clonar repositórios para o computador.
- Consultar issues e pull requests.
- Criar e acompanhar solicitações de alteração de código.
- Consultar execuções do GitHub Actions.
- Gerenciar releases.
- Consultar informações da conta autenticada.
- Executar operações da API do GitHub.
- Automatizar tarefas relacionadas ao desenvolvimento.

O GitHub CLI funciona em conjunto com o Git, permitindo que o desenvolvedor administre tanto o código-fonte quanto os recursos hospedados no GitHub sem precisar alternar constantemente entre o terminal e o navegador.

### 1.1. Diferença entre Git, GitHub e GitHub CLI

Embora trabalhem juntos, Git, GitHub e GitHub CLI são ferramentas diferentes.

| Ferramenta | Função principal |
|---|---|
| **Git** | Sistema de controle de versão. Registra alterações, cria commits, gerencia branches e permite integrar versões do código. |
| **GitHub** | Plataforma de hospedagem de repositórios Git e colaboração entre desenvolvedores. |
| **GitHub CLI (`gh`)** | Interface de linha de comando que permite executar operações do GitHub diretamente pelo terminal. |

Uma forma simples de compreender essa relação:

- O **Git** controla as versões do projeto.
- O **GitHub** hospeda os repositórios e permite a colaboração.
- O **GitHub CLI** facilita a administração do GitHub por meio de comandos.

Por exemplo, o comando `git commit` registra uma alteração no histórico local do projeto, enquanto `gh repo create` cria um novo repositório na plataforma GitHub.

### 1.2. Como o GitHub CLI funciona?

O GitHub CLI utiliza a API do GitHub para executar operações relacionadas à plataforma. Após a autenticação, o programa consegue identificar a conta utilizada e realizar as operações autorizadas por ela.

O GitHub CLI também reconhece quando o terminal está dentro de um repositório Git associado ao GitHub. Nesse contexto, vários comandos podem identificar automaticamente o repositório atual, dispensando a necessidade de informar seu proprietário e nome em cada operação.

Exemplo:

```bash
gh repo view
```

O comando apresenta informações sobre o repositório GitHub associado ao diretório atual, quando essa associação está configurada.

Para consultar um repositório específico:

```bash
gh repo view usuario/nome-do-repositorio
```

### 1.3. Quando utilizar o GitHub CLI?

O GitHub CLI é especialmente útil quando o desenvolvedor deseja:

1. Criar um repositório remoto sem acessar o navegador.
2. Clonar projetos diretamente pelo terminal.
3. Publicar um projeto local no GitHub.
4. Consultar informações de repositórios.
5. Gerenciar issues e pull requests.
6. Automatizar tarefas de desenvolvimento.
7. Integrar operações do GitHub a scripts e pipelines.

---

## 2. Instalação do GitHub CLI

O GitHub CLI está disponível para Windows, Linux e macOS.

A instalação pode ser realizada por meio de gerenciadores de pacotes ou dos instaladores disponibilizados pelo projeto oficial.

Documentação oficial:

- https://cli.github.com/
- https://github.com/cli/cli

### 2.1. Instalação no Windows

No Windows, uma das maneiras mais simples de instalar o GitHub CLI é utilizando o **Windows Package Manager (WinGet)**.

Abra o PowerShell ou o Windows Terminal e execute:

```powershell
winget install --id GitHub.cli -e
```

O comando utiliza o WinGet para localizar e instalar o pacote oficial do GitHub CLI.

Após a instalação, feche e abra novamente o terminal para atualizar o ambiente de execução, caso necessário.

Para verificar se a instalação foi concluída:

```powershell
gh --version
```

Para consultar os comandos disponíveis:

```powershell
gh --help
```

**Alternativa: instalador MSI**

Também é possível realizar a instalação manualmente por meio do instalador disponibilizado na página oficial:

https://github.com/cli/cli/releases

Nesse caso, selecione o instalador correspondente ao Windows e siga as instruções apresentadas.

### 2.2. Instalação no Linux

No Linux, o procedimento depende da distribuição utilizada.

#### Ubuntu e Debian

Para Ubuntu e Debian, é recomendado utilizar o repositório oficial do GitHub CLI.

Primeiro, atualize os pacotes:

```bash
sudo apt update
```

Em seguida, execute os comandos de instalação do repositório oficial:

```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
    && sudo mkdir -p -m 755 /etc/apt/keyrings \
    && out=$(mktemp) \
    && wget -nv -O "$out" https://cli.github.com/packages/githubcli-archive-keyring.gpg \
    && cat "$out" | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
    && sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
    && sudo mkdir -p -m 755 /etc/apt/sources.list.d \
    && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
    && sudo apt update \
    && sudo apt install gh -y
```

Esse procedimento:

1. Verifica se o utilitário `wget` está instalado.
2. Cria o diretório utilizado para armazenar chaves de repositórios.
3. Baixa a chave de assinatura do repositório oficial.
4. Configura o repositório do GitHub CLI no sistema.
5. Atualiza a lista de pacotes.
6. Instala o pacote `gh`.

Para atualizar o GitHub CLI posteriormente:

```bash
sudo apt update
sudo apt install gh
```

#### Fedora e distribuições compatíveis com DNF

Em sistemas que utilizam DNF5:

```bash
sudo dnf install dnf5-plugins
sudo dnf config-manager addrepo --from-repofile=https://cli.github.com/packages/rpm/gh-cli.repo
sudo dnf install gh
```

Para atualizar:

```bash
sudo dnf update gh
```

A instalação deve seguir as instruções correspondentes à versão do gerenciador DNF disponível na distribuição.

### 2.3. Verificação da instalação

Independentemente do sistema operacional, a instalação pode ser validada com:

```bash
gh --version
```

Exemplo de saída:

```text
gh version 2.x.x
```

A versão exibida depende da versão instalada.

Também é possível consultar a ajuda geral:

```bash
gh --help
```

---

## 3. Configuração inicial do Git

Antes de utilizar o GitHub CLI para administrar repositórios, é importante compreender que o Git e o GitHub CLI possuem configurações próprias.

O Git precisa conhecer a identidade que será registrada nos commits. Já o GitHub CLI precisa estar autenticado para executar operações na conta do GitHub.

### 3.1. Verificar se o Git está instalado

O Git é uma ferramenta independente do GitHub CLI.

Para verificar sua instalação:

```bash
git --version
```

Se o Git ainda não estiver instalado, no Windows é possível utilizar:

```powershell
winget install --id Git.Git -e
```

No Ubuntu e Debian:

```bash
sudo apt update
sudo apt install git -y
```

Após a instalação, verifique novamente:

```bash
git --version
```

### 3.2. Configurar nome e e-mail do Git

O Git utiliza o nome e o e-mail configurados para identificar o autor dos commits.

Para configurar o nome:

```bash
git config --global user.name "Seu Nome"
```

Para configurar o e-mail:

```bash
git config --global user.email "seu-email@example.com"
```

O parâmetro `--global` indica que a configuração será aplicada aos repositórios utilizados pelo usuário no computador.

Para verificar as configurações:

```bash
git config --global --list
```

Exemplo:

```text
user.name=Seu Nome
user.email=seu-email@example.com
```

**Importante:** o nome e o e-mail configurados no Git não realizam a autenticação no GitHub. Eles identificam o autor dos commits, enquanto a autenticação é feita pelo GitHub CLI ou por outro mecanismo de credenciais.

---

## 4. Autenticação da conta GitHub

Para executar operações que exigem acesso à conta, como criar repositórios privados ou publicar código, é necessário autenticar o GitHub CLI.

### 4.1. Realizar o login

Execute:

```bash
gh auth login
```

O GitHub CLI apresentará algumas perguntas para configurar a autenticação.

Normalmente, o processo envolve:

1. Selecionar o serviço de hospedagem: `GitHub.com`.
2. Escolher o protocolo de comunicação do Git: `HTTPS` ou `SSH`.
3. Escolher o método de autenticação.
4. Autorizar o acesso à conta.

Para uma utilização inicial, o método de autenticação pelo navegador é uma alternativa prática.

Quando solicitado, escolha a opção de autenticação via navegador e siga as instruções apresentadas no terminal.

O programa poderá apresentar um código temporário para ser informado na página de autorização do GitHub.

Depois de concluir a autorização, o terminal reconhecerá a conta autenticada.

### 4.2. HTTPS ou SSH?

Durante a configuração, o GitHub CLI permite escolher o protocolo utilizado nas operações Git.

| Protocolo | Características |
|---|---|
| HTTPS | Utiliza endereços de repositório iniciados por `https://`. Pode utilizar as credenciais administradas pelo GitHub CLI. |
| SSH | Utiliza endereços iniciados por `git@github.com:` e depende da configuração de uma chave SSH autorizada no GitHub. |

Para quem está começando, HTTPS costuma ser uma opção simples.

Se o usuário escolher HTTPS e aceitar configurar a autenticação do Git com as credenciais do GitHub, o CLI poderá configurar-se como auxiliar de credenciais do Git.

Isso permite executar comandos como:

```bash
git push
git pull
git fetch
```

sem precisar configurar manualmente um token em cada operação.

### 4.3. Verificar a autenticação

Para verificar se a conta foi autenticada corretamente:

```bash
gh auth status
```

Esse comando apresenta informações sobre o estado da autenticação e a conta ativa.

### 4.4. Configurar o Git para utilizar as credenciais do GitHub CLI

Se necessário, execute:

```bash
gh auth setup-git
```

Esse comando configura o Git para utilizar o GitHub CLI como auxiliar de credenciais para o host autenticado.

É especialmente útil quando se deseja utilizar os comandos tradicionais do Git com a autenticação já configurada pelo `gh`.

### 4.5. Consultar a conta autenticada

Para consultar informações sobre a conta atual:

```bash
gh api user
```

Esse comando realiza uma consulta à API do GitHub e apresenta informações do usuário autenticado.

### 4.6. Encerrar a sessão

Para sair da conta:

```bash
gh auth logout
```

Para verificar novamente o estado da autenticação:

```bash
gh auth status
```

**Cuidados com credenciais:** não compartilhe tokens de autenticação, não os coloque diretamente em arquivos do projeto e não os publique em repositórios. O GitHub CLI administra as credenciais de acordo com os mecanismos disponíveis no sistema operacional.

---

## 5. Estrutura dos comandos do GitHub CLI

Os comandos do GitHub CLI seguem uma estrutura hierárquica.

```text
gh [grupo] [subcomando] [argumentos] [opções]
```

Exemplo:

```bash
gh repo create meu-projeto --private
```

Nesse exemplo:

| Elemento | Significado |
|---|---|
| `gh` | Executável do GitHub CLI. |
| `repo` | Grupo de comandos relacionado a repositórios. |
| `create` | Operação de criação. |
| `meu-projeto` | Nome do repositório. |
| `--private` | Opção que define o repositório como privado. |

O GitHub CLI organiza seus recursos em grupos de comandos, como:

- `gh auth`: autenticação.
- `gh repo`: gerenciamento de repositórios.
- `gh issue`: gerenciamento de issues.
- `gh pr`: gerenciamento de pull requests.
- `gh release`: gerenciamento de releases.
- `gh workflow`: gerenciamento de workflows.
- `gh run`: consulta e gerenciamento de execuções do GitHub Actions.
- `gh api`: acesso à API do GitHub.

Para consultar a ajuda de um grupo:

```bash
gh repo --help
```

Para consultar a ajuda de uma operação específica:

```bash
gh repo create --help
```

---

## 6. Criar repositórios no GitHub

O comando `gh repo create` permite criar um novo repositório diretamente pelo terminal.

### 6.1. Criar um repositório interativamente

Execute:

```bash
gh repo create
```

O GitHub CLI apresentará perguntas para configurar o novo repositório, como:

- Nome do repositório.
- Descrição.
- Visibilidade pública ou privada.
- Criação de um README.
- Possibilidade de clonar o repositório localmente.

Esse modo é interessante para quem está começando, pois o programa orienta o usuário durante a criação.

### 6.2. Criar um repositório público

Para criar um repositório público:

```bash
gh repo create meu-projeto --public
```

O repositório será criado no GitHub com visibilidade pública.

### 6.3. Criar um repositório privado

Para criar um repositório privado:

```bash
gh repo create meu-projeto --private
```

Nesse caso, o acesso ao repositório será restrito às pessoas autorizadas.

### 6.4. Criar um repositório com descrição e README

É possível definir informações adicionais:

```bash
gh repo create meu-projeto \
    --public \
    --description "Projeto de estudo de Git e GitHub" \
    --add-readme
```

No PowerShell, para facilitar a leitura, também é possível executar o comando em uma única linha:

```powershell
gh repo create meu-projeto --public --description "Projeto de estudo de Git e GitHub" --add-readme
```

As opções utilizadas são:

| Opção | Função |
|---|---|
| `--public` | Cria um repositório público. |
| `--private` | Cria um repositório privado. |
| `--description` | Define uma descrição. |
| `--add-readme` | Adiciona um arquivo README. |
| `--clone` | Clona o novo repositório localmente. |
| `--gitignore` | Define um modelo de `.gitignore`. |
| `--license` | Define uma licença. |

### 6.5. Criar e clonar um repositório em uma única operação

Para criar um repositório e cloná-lo imediatamente:

```bash
gh repo create meu-projeto --public --clone
```

O GitHub CLI cria o repositório remoto e realiza a clonagem para o computador.

### 6.6. Publicar um projeto local no GitHub

Uma das funcionalidades mais úteis do GitHub CLI é permitir que um projeto já existente no computador seja publicado no GitHub.

Imagine que exista uma pasta chamada `meu-projeto` com o código-fonte de uma aplicação.

Primeiro, acesse a pasta:

```bash
cd meu-projeto
```

Inicialize o Git, caso ainda não exista um repositório local:

```bash
git init
```

Adicione os arquivos:

```bash
git add .
```

Crie o primeiro commit:

```bash
git commit -m "Primeiro commit"
```

Agora, utilize o GitHub CLI:

```bash
gh repo create meu-projeto --public --source=. --remote=origin --push
```

Esse comando:

1. Cria um repositório remoto no GitHub.
2. Utiliza o diretório atual como origem do projeto.
3. Configura o repositório remoto com o nome `origin`.
4. Publica os commits locais no GitHub.

O parâmetro `--source=.` indica que a origem do código será o diretório atual.

O parâmetro `--remote=origin` define o nome do repositório remoto.

O parâmetro `--push` solicita o envio dos commits locais para o novo repositório.

**Importante:** para que o envio seja realizado, o projeto precisa possuir commits locais. Além disso, a conta autenticada precisa ter permissão para criar o repositório.

---

## 7. Consultar e acessar repositórios

O grupo `gh repo` reúne comandos para consultar, criar, clonar e administrar repositórios.

### 7.1. Listar repositórios da conta

Para visualizar os repositórios associados à conta autenticada:

```bash
gh repo list
```

Para limitar a quantidade de resultados:

```bash
gh repo list --limit 20
```

Para listar repositórios de uma organização:

```bash
gh repo list nome-da-organizacao
```

### 7.2. Visualizar informações de um repositório

Para consultar informações de um repositório:

```bash
gh repo view usuario/nome-do-repositorio
```

O comando apresenta informações como descrição, README e outros dados disponíveis do projeto.

Se o terminal já estiver dentro do repositório local associado ao GitHub, é possível utilizar:

```bash
gh repo view
```

### 7.3. Abrir um repositório no navegador

Para abrir o repositório atual no navegador:

```bash
gh repo view --web
```

Para abrir um repositório específico:

```bash
gh repo view usuario/nome-do-repositorio --web
```

Outra alternativa é utilizar:

```bash
gh browse
```

Esse comando abre a página do repositório associado ao diretório atual.

---

## 8. Clonar repositórios do GitHub

Clonar um repositório significa copiar seu conteúdo e histórico Git para o computador local, permitindo trabalhar no projeto.

O GitHub CLI oferece o comando:

```bash
gh repo clone
```

### 8.1. Clonar um repositório

A estrutura básica é:

```bash
gh repo clone usuario/nome-do-repositorio
```

Exemplo:

```bash
gh repo clone igbarretoIB/Orquestracao-Workflow-Shopbrasil-airflow
```

O comando realiza o download do repositório e cria uma pasta local com o nome do projeto.

### 8.2. Clonar um repositório para uma pasta específica

Também é possível definir o nome do diretório local:

```bash
gh repo clone usuario/nome-do-repositorio minha-pasta
```

Exemplo:

```bash
gh repo clone igbarretoIB/Orquestracao-Workflow-Shopbrasil-airflow shopbrasil
```

Nesse caso, o conteúdo do repositório será armazenado na pasta `shopbrasil`.

### 8.3. Acessar o projeto clonado

Após a clonagem:

```bash
cd shopbrasil
```

Verifique a situação do repositório:

```bash
git status
```

Consulte os repositórios remotos configurados:

```bash
git remote -v
```

É possível verificar que o GitHub CLI realizou a clonagem e configurou o endereço remoto utilizado pelo Git.

### 8.4. Diferença entre `gh repo clone` e `git clone`

Os dois comandos permitem clonar repositórios, mas possuem diferenças na integração com o GitHub.

| Comando | Característica |
|---|---|
| `git clone URL` | Comando do Git. Clona um repositório a partir de um endereço Git. |
| `gh repo clone usuario/repositorio` | Comando do GitHub CLI. Utiliza a identificação do repositório no GitHub e integra-se à autenticação e aos recursos do CLI. |

Exemplo utilizando Git:

```bash
git clone https://github.com/usuario/repositorio.git
```

Exemplo utilizando GitHub CLI:

```bash
gh repo clone usuario/repositorio
```

Ambos produzem um repositório Git local.

---

## 9. Principais comandos do GitHub CLI

A seguir estão alguns dos comandos mais utilizados no desenvolvimento de projetos.

### 9.1. Comandos gerais

| Comando | Descrição |
|---|---|
| `gh --version` | Exibe a versão instalada. |
| `gh --help` | Apresenta a ajuda geral. |
| `gh status` | Apresenta um resumo da atividade do usuário no GitHub. |
| `gh browse` | Abre o repositório atual no navegador. |
| `gh config list` | Lista configurações do GitHub CLI. |
| `gh config set editor "code -w"` | Define o Visual Studio Code como editor utilizado pelo CLI. |

### 9.2. Comandos de autenticação

| Comando | Descrição |
|---|---|
| `gh auth login` | Realiza a autenticação. |
| `gh auth status` | Consulta o estado da autenticação. |
| `gh auth logout` | Encerra a sessão. |
| `gh auth switch` | Alterna entre contas autenticadas. |
| `gh auth setup-git` | Configura o Git para utilizar as credenciais do GitHub CLI. |
| `gh auth refresh` | Atualiza as credenciais e permissões de autenticação. |

### 9.3. Comandos de repositórios

| Comando | Descrição |
|---|---|
| `gh repo create` | Cria um repositório. |
| `gh repo list` | Lista repositórios. |
| `gh repo view` | Consulta informações do repositório. |
| `gh repo clone usuario/repositorio` | Clona um repositório. |
| `gh repo fork` | Cria um fork de um repositório. |
| `gh repo sync` | Sincroniza um fork com seu repositório de origem. |
| `gh repo delete` | Exclui um repositório. |
| `gh repo archive` | Arquiva um repositório. |

Atenção: operações como exclusão e arquivamento podem ser irreversíveis ou alterar a disponibilidade do projeto. Utilize-as com cuidado.

### 9.4. Comandos de Issues

Issues são utilizadas para registrar problemas, tarefas, melhorias e discussões relacionadas a um projeto.

| Comando | Descrição |
|---|---|
| `gh issue list` | Lista issues. |
| `gh issue view 10` | Visualiza a issue número 10. |
| `gh issue create` | Cria uma issue. |
| `gh issue close 10` | Fecha uma issue. |
| `gh issue reopen 10` | Reabre uma issue. |
| `gh issue comment 10` | Adiciona um comentário. |

### 9.5. Comandos de Pull Requests

Pull Requests permitem propor alterações em um repositório para revisão e integração com outra branch.

| Comando | Descrição |
|---|---|
| `gh pr list` | Lista pull requests. |
| `gh pr view 10` | Visualiza um pull request. |
| `gh pr create` | Cria um pull request. |
| `gh pr checkout 10` | Acessa localmente a branch de um pull request. |
| `gh pr review 10` | Registra uma revisão. |
| `gh pr merge 10` | Integra um pull request. |
| `gh pr close 10` | Fecha um pull request. |
| `gh pr status` | Consulta o estado dos pull requests relacionados ao usuário. |

### 9.6. Comandos do GitHub Actions

O GitHub Actions permite automatizar tarefas, como testes, integração contínua e implantação de aplicações.

O GitHub CLI permite consultar workflows e suas execuções.

| Comando | Descrição |
|---|---|
| `gh workflow list` | Lista os workflows do repositório. |
| `gh workflow view` | Consulta informações de um workflow. |
| `gh workflow run nome.yml` | Dispara manualmente um workflow compatível com execução manual. |
| `gh run list` | Lista execuções dos workflows. |
| `gh run view ID` | Consulta uma execução específica. |
| `gh run watch ID` | Acompanha uma execução em andamento. |
| `gh run download ID` | Baixa artefatos de uma execução. |
| `gh run rerun ID` | Executa novamente uma execução. |

### 9.7. Comandos de Releases

Releases são versões publicadas de um projeto, normalmente associadas a tags Git.

| Comando | Descrição |
|---|---|
| `gh release list` | Lista releases. |
| `gh release view` | Visualiza uma release. |
| `gh release create v1.0.0` | Cria uma release. |
| `gh release download v1.0.0` | Baixa os arquivos de uma release. |
| `gh release delete v1.0.0` | Exclui uma release. |

### 9.8. Consultar a API do GitHub

O comando `gh api` permite realizar requisições à API do GitHub utilizando a autenticação já configurada no CLI.

Exemplo:

```bash
gh api user
```

Consulta informações do usuário autenticado.

Para consultar os repositórios de um usuário:

```bash
gh api users/USUARIO/repos
```

Para consultar informações de um repositório:

```bash
gh api repos/USUARIO/REPOSITORIO
```

Esse recurso é útil para automações, integração com scripts e consultas que não possuem um comando específico no GitHub CLI.

---

## 10. Git e GitHub CLI trabalhando juntos

É importante compreender que o GitHub CLI não substitui os comandos do Git.

O Git continua sendo utilizado para controlar as versões do código, enquanto o GitHub CLI facilita as operações relacionadas à plataforma.

### 10.1. Principais comandos Git

| Comando | Descrição |
|---|---|
| `git init` | Inicializa um repositório Git local. |
| `git clone URL` | Clona um repositório. |
| `git status` | Consulta o estado dos arquivos. |
| `git add .` | Adiciona alterações à área de preparação. |
| `git commit -m "mensagem"` | Registra um commit. |
| `git log` | Exibe o histórico de commits. |
| `git branch` | Lista branches. |
| `git switch -c nome` | Cria e acessa uma nova branch. |
| `git switch main` | Alterna para a branch `main`. |
| `git merge nome` | Integra uma branch à branch atual. |
| `git pull` | Busca e integra alterações do remoto. |
| `git push` | Envia commits ao repositório remoto. |
| `git fetch` | Busca atualizações do remoto sem integrá-las automaticamente. |
| `git remote -v` | Lista os endereços dos repositórios remotos. |

### 10.2. Exemplo de fluxo de trabalho

Considere um desenvolvedor que deseja criar um projeto, publicar o código no GitHub e continuar trabalhando nele.

O fluxo pode ser realizado da seguinte maneira.

**Etapa 1 — Criar uma pasta para o projeto**

```bash
mkdir meu-projeto
cd meu-projeto
```

**Etapa 2 — Inicializar o Git**

```bash
git init
```

**Etapa 3 — Criar um arquivo**

```bash
echo "# Meu Projeto" > README.md
```

**Etapa 4 — Adicionar os arquivos**

```bash
git add .
```

**Etapa 5 — Criar o primeiro commit**

```bash
git commit -m "Primeiro commit"
```

**Etapa 6 — Criar o repositório remoto e publicar o código**

```bash
gh repo create meu-projeto --public --source=. --remote=origin --push
```

**Etapa 7 — Consultar o repositório**

```bash
gh repo view
```

**Etapa 8 — Criar novas alterações**

Depois de modificar os arquivos, adicione as alterações:

```bash
git add .
```

Crie um novo commit:

```bash
git commit -m "Atualiza documentação do projeto"
```

Envie as alterações para o GitHub:

```bash
git push
```

Nesse fluxo, o Git controla o histórico local e o GitHub CLI cria e configura o repositório remoto. Depois disso, o Git pode continuar realizando as operações de versionamento e sincronização.

---

## 11. Resumo: Git ou GitHub CLI?

Uma dúvida comum é saber quando utilizar cada ferramenta.

| Necessidade | Ferramenta / comando |
|---|---|
| Criar um repositório local | `git init` |
| Criar um repositório remoto | `gh repo create` |
| Clonar um repositório | `gh repo clone` ou `git clone` |
| Consultar repositórios da conta | `gh repo list` |
| Consultar informações de um repositório | `gh repo view` |
| Registrar alterações | `git add` e `git commit` |
| Enviar alterações ao GitHub | `git push` |
| Baixar e integrar alterações | `git pull` |
| Consultar a autenticação | `gh auth status` |
| Criar um pull request | `gh pr create` |
| Consultar issues | `gh issue list` |
| Consultar workflows | `gh workflow list` |

A principal diferença é que o GitHub CLI facilita o gerenciamento da plataforma GitHub, enquanto o Git permanece responsável pelo controle de versão do código.

---

## 12. Referências oficiais

- [GitHub CLI — Site oficial](https://cli.github.com/)
- [GitHub CLI — Repositório oficial](https://github.com/cli/cli)
- [GitHub CLI — Manual de comandos](https://cli.github.com/manual/)
- [GitHub Docs — Guia de início rápido](https://docs.github.com/en/github-cli/github-cli/quickstart)
- [GitHub Docs — Autenticação com GitHub CLI](https://docs.github.com/en/github-cli/github-cli/authenticating-with-github-cli)
- [GitHub CLI — Instalação no Linux](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)

