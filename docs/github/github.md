# GitHub — Guia completo

## 1. O que é o GitHub?

O **GitHub** é uma plataforma de hospedagem e colaboração de projetos que utiliza o Git como sistema de controle de versão.

Ele permite armazenar projetos remotamente, acompanhar alterações no código-fonte, colaborar com outros desenvolvedores, organizar tarefas e automatizar processos de desenvolvimento.

Por meio do GitHub, é possível:

- Hospedar repositórios públicos e privados.
- Armazenar e compartilhar códigos-fonte.
- Controlar o histórico de alterações dos arquivos.
- Trabalhar em equipe no mesmo projeto.
- Criar branches para desenvolver funcionalidades separadamente.
- Revisar alterações por meio de Pull Requests.
- Organizar atividades utilizando Issues e Projects.
- Automatizar processos com GitHub Actions.
- Documentar projetos utilizando arquivos Markdown.
- Publicar páginas e documentação com GitHub Pages.

Site oficial:

[https://github.com/](https://github.com/)

Documentação oficial:

[https://docs.github.com/](https://docs.github.com/)

## 2. Diferença entre Git e GitHub

Embora sejam frequentemente utilizados em conjunto, Git e GitHub são ferramentas diferentes.

| Característica | Git | GitHub |
|---|---|---|
| Tipo | Sistema de controle de versão | Plataforma de hospedagem e colaboração |
| Execução | Localmente no computador | Na nuvem |
| Histórico de alterações | Sim | Armazena o histórico dos repositórios |
| Repositórios | Locais | Remotos |
| Trabalho em equipe | Por meio de operações de sincronização | Pull Requests, Issues, permissões e revisões |
| Conexão com internet | Não é necessária para operações locais | Necessária para acessar a plataforma |
| Exemplos de comandos | `git add`, `git commit`, `git push` | Interface web, GitHub CLI e API |

**Git** é responsável por controlar as versões do projeto. **GitHub** armazena repositórios Git remotamente e oferece recursos para colaboração.

### 2.1. Como Git e GitHub trabalham juntos?

O fluxo mais comum consiste em desenvolver o projeto localmente, registrar as alterações utilizando Git e enviar os commits para um repositório hospedado no GitHub.

```mermaid
flowchart TD
    A["Computador local"] --> B["Diretório do projeto"]
    B --> C["Git: git add"]
    C --> D["Git: git commit"]
    D --> E["GitHub: git push"]
    E --> F["Repositório remoto"]
    F --> G["Outros desenvolvedores"]
    G --> H["git pull"]
    H --> A
```

O Git também permite trabalhar localmente sem conexão com a internet. A conexão com o GitHub é necessária para operações que acessam o repositório remoto, como `push`, `pull` e `fetch`.

## 3. Acessando o GitHub

O GitHub pode ser acessado por diferentes interfaces.

### 3.1. Interface web

A interface web é a maneira mais simples de utilizar o GitHub.

Acesse:

[https://github.com/](https://github.com/)

Na plataforma é possível:

- Visualizar repositórios.
- Criar novos projetos.
- Editar arquivos diretamente pelo navegador.
- Criar diretórios e arquivos.
- Consultar histórico de commits.
- Criar e revisar Pull Requests.
- Gerenciar colaboradores.
- Consultar Issues.
- Configurar autenticação e segurança.

### 3.2. Git pela linha de comando

O Git permite executar operações diretamente pelo terminal.

Exemplos:

```bash
git clone https://github.com/usuario/repositorio.git
git status
git add .
git commit -m "Primeiro commit"
git push
```

### 3.3. GitHub Desktop

O GitHub Desktop é uma aplicação gráfica que permite trabalhar com repositórios Git sem executar todos os comandos manualmente.

Site:

[https://desktop.github.com/](https://desktop.github.com/)

### 3.4. GitHub CLI

O GitHub CLI é uma ferramenta de linha de comando que permite interagir diretamente com os recursos do GitHub.

Com ele, é possível criar repositórios, consultar Pull Requests, abrir Issues, realizar autenticação e executar outras operações.

Site:

[https://cli.github.com/](https://cli.github.com/)

A documentação específica do GitHub CLI está disponível em `gh.md`.

## 4. Criando e configurando uma conta

Para utilizar os recursos de colaboração e hospedagem do GitHub, é necessário possuir uma conta.

### 4.1. Criando uma conta

1. Acesse [https://github.com/](https://github.com/).
2. Clique em **Sign up**.
3. Informe um endereço de e-mail.
4. Defina uma senha segura.
5. Escolha um nome de usuário.
6. Conclua as etapas de verificação.
7. Confirme o endereço de e-mail.

O nome de usuário será utilizado nos endereços dos seus repositórios.

Por exemplo:

```text
https://github.com/usuario
```

Um repositório chamado `meu-projeto` terá o endereço:

```text
https://github.com/usuario/meu-projeto
```

### 4.2. Configurando o perfil

Após criar a conta, é recomendável configurar o perfil.

Acesse:

```text
https://github.com/settings/profile
```

É possível configurar:

- Nome de exibição.
- Biografia.
- Empresa.
- Localização.
- Site pessoal.
- Foto de perfil.
- Informações públicas.

O perfil funciona como uma apresentação dos projetos e contribuições do desenvolvedor.

### 4.3. Configurando a segurança

Acesse:

```text
https://github.com/settings/security
```

Recomenda-se habilitar a autenticação de dois fatores (2FA).

Esse recurso adiciona uma camada de proteção à conta, exigindo uma segunda forma de verificação durante o processo de autenticação.

Também é recomendável:

- Utilizar uma senha exclusiva.
- Ativar autenticação de dois fatores.
- Manter os métodos de recuperação atualizados.
- Não compartilhar tokens ou chaves privadas.
- Revisar periodicamente as aplicações autorizadas.

## 5. Configurando o Git no computador

Antes de conectar o computador ao GitHub, é necessário instalar e configurar o Git.

### 5.1. Verificando a instalação

No Windows, abra o PowerShell ou Git Bash.

No Linux, abra o terminal.

Execute:

```bash
git --version
```

Se o Git estiver instalado, será apresentada sua versão.

### 5.2. Instalando no Windows

Acesse:

[https://git-scm.com/downloads/win](https://git-scm.com/downloads/win)

Baixe o instalador e execute as etapas de instalação.

Também é possível instalar utilizando o Windows Package Manager:

```powershell
winget install --id Git.Git -e --source winget
```

Após a instalação, feche e abra novamente o terminal.

Verifique:

```powershell
git --version
```

### 5.3. Instalando no Linux

Em distribuições Ubuntu e Debian:

```bash
sudo apt update
sudo apt install git -y
```

Em distribuições Fedora:

```bash
sudo dnf install git -y
```

Em distribuições Arch Linux:

```bash
sudo pacman -S git
```

Verifique:

```bash
git --version
```

### 5.4. Configurando o nome e o e-mail

Depois de instalar o Git, configure a identidade que será associada aos commits.

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu-email@example.com"
```

O e-mail deve ser um endereço associado à sua conta GitHub, ou um endereço privado fornecido pelo GitHub, caso queira preservar seu e-mail pessoal.

Essas informações serão utilizadas na identificação dos autores dos commits.

Verifique as configurações:

```bash
git config --global --list
```

Configurações individuais:

```bash
git config --global user.name
git config --global user.email
```

### 5.5. Configurando o editor padrão

É possível definir qual editor será aberto quando o Git precisar de uma edição de texto.

Para Visual Studio Code:

```bash
git config --global core.editor "code --wait"
```

Para Nano:

```bash
git config --global core.editor "nano"
```

### 5.6. Configurando a branch principal

Para definir `main` como nome padrão da branch inicial dos novos repositórios:

```bash
git config --global init.defaultBranch main
```

## 6. Como funcionam os repositórios?

Um **repositório** é uma estrutura que armazena os arquivos de um projeto e seu histórico de versões.

Um repositório Git pode existir localmente no computador ou remotamente no GitHub.

### 6.1. Repositório local

É o repositório armazenado no computador.

Exemplo:

```text
meu-projeto/
├── .git/
├── README.md
├── main.py
├── requirements.txt
└── src/
```

O diretório `.git` armazena os metadados e o histórico de controle de versão do projeto.

### 6.2. Repositório remoto

É o repositório hospedado no GitHub.

Exemplo:

```text
https://github.com/usuario/meu-projeto
```

Ele permite que outras pessoas acessem o projeto de acordo com as permissões configuradas.

### 6.3. Repositório público e privado

O GitHub permite criar repositórios com diferentes níveis de visibilidade.

| Tipo | Característica |
|---|---|
| Public | Pode ser visualizado por qualquer pessoa |
| Private | Somente pessoas autorizadas podem acessar |

Um repositório público não significa que qualquer pessoa pode modificá-lo. Para enviar alterações diretamente, o usuário precisa ter permissão de escrita.

## 7. Criando um repositório no GitHub

Existem duas maneiras comuns de criar um repositório: pela interface web ou pelo terminal.

### 7.1. Criando pela interface web

1. Acesse sua conta GitHub.
2. Clique no botão **New repository**.
3. Informe o nome do repositório.
4. Adicione uma descrição, se necessário.
5. Escolha entre público e privado.
6. Se desejar, marque a opção para adicionar um README.
7. Clique em **Create repository**.

Exemplo:

```text
Repository name: meu-projeto
Description: Projeto de estudo de Git e GitHub
Visibility: Public
```

Após a criação, o GitHub disponibilizará os endereços para conexão por HTTPS e SSH.

### 7.2. Criando um repositório local

Primeiro, crie o diretório do projeto.

Windows PowerShell:

```powershell
mkdir meu-projeto
cd meu-projeto
```

Linux:

```bash
mkdir meu-projeto
cd meu-projeto
```

Inicialize o Git:

```bash
git init
```

Crie um arquivo README:

```bash
echo "# Meu Projeto" > README.md
```

Adicione o arquivo:

```bash
git add README.md
```

Registre o primeiro commit:

```bash
git commit -m "Primeiro commit"
```

Nesse momento, existe um repositório Git local.

### 7.3. Conectando o repositório local ao GitHub

Depois de criar um repositório remoto vazio no GitHub, conecte-o ao repositório local.

Utilizando HTTPS:

```bash
git remote add origin https://github.com/usuario/meu-projeto.git
```

Utilizando SSH:

```bash
git remote add origin git@github.com:usuario/meu-projeto.git
```

Defina a branch principal:

```bash
git branch -M main
```

Envie o projeto:

```bash
git push -u origin main
```

O parâmetro `-u` configura a associação entre a branch local `main` e a branch remota `origin/main`, facilitando os próximos comandos `git push` e `git pull`.

### 7.4. Conferindo a conexão remota

Execute:

```bash
git remote -v
```

Exemplo de saída:

```text
origin  https://github.com/usuario/meu-projeto.git (fetch)
origin  https://github.com/usuario/meu-projeto.git (push)
```

O nome `origin` é apenas uma convenção para identificar o repositório remoto principal.

## 8. Criando diretórios e arquivos

O GitHub permite organizar os arquivos em diretórios e subdiretórios.

É importante entender que o Git controla arquivos, e não diretórios vazios. Um diretório passa a aparecer no repositório quando contém arquivos versionados.

### 8.1. Criando diretórios localmente

No Windows PowerShell:

```powershell
mkdir src
mkdir docs
mkdir tests
```

No Linux:

```bash
mkdir src docs tests
```

Criando uma estrutura com subdiretórios:

```bash
mkdir -p src/api
mkdir -p src/models
mkdir -p docs/tutorial
mkdir -p tests/unit
```

No PowerShell, também é possível criar diretórios aninhados:

```powershell
New-Item -ItemType Directory -Force -Path src/api
New-Item -ItemType Directory -Force -Path src/models
New-Item -ItemType Directory -Force -Path docs/tutorial
New-Item -ItemType Directory -Force -Path tests/unit
```

### 8.2. Criando arquivos

No PowerShell:

```powershell
New-Item README.md -ItemType File
New-Item .gitignore -ItemType File
New-Item src/main.py -ItemType File
```

No Linux:

```bash
touch README.md
touch .gitignore
touch src/main.py
```

### 8.3. Criando diretórios no GitHub pela interface web

O GitHub não possui uma operação independente de versionamento de diretórios vazios.

Para criar um diretório pela interface:

1. Acesse o repositório.
2. Clique em **Add file**.
3. Escolha **Create new file**.
4. Informe o nome do diretório seguido de `/` e o nome do arquivo.

Exemplo:

```text
docs/README.md
```

Ao criar e confirmar o arquivo, o diretório `docs` passa a existir no repositório.

### 8.4. Mantendo diretórios vazios

Caso seja necessário manter um diretório sem conteúdo, uma convenção comum é criar um arquivo chamado `.gitkeep`.

Exemplo:

```text
meu-projeto/
├── data/
│   └── .gitkeep
├── logs/
│   └── .gitkeep
└── outputs/
    └── .gitkeep
```

O `.gitkeep` não é um recurso especial do Git. É apenas um arquivo convencional utilizado para manter o diretório representado no repositório.

## 9. Conectando o computador ao GitHub

Para acessar repositórios privados ou enviar alterações ao GitHub, é necessário autenticar o computador.

Existem duas formas principais de conexão:

1. HTTPS com autenticação por token ou gerenciador de credenciais.
2. SSH utilizando um par de chaves criptográficas.

### 9.1. Entendendo HTTPS

HTTPS utiliza endereços iniciados por:

```text
https://github.com/usuario/repositorio.git
```

É uma forma simples de conexão e normalmente funciona mesmo em redes com restrições a conexões SSH.

Para operações que exigem autenticação, o GitHub não aceita mais a senha comum da conta como senha do Git. É necessário utilizar um método de autenticação compatível, como Git Credential Manager, GitHub CLI ou Personal Access Token.

### 9.2. Entendendo SSH

SSH significa Secure Shell.

É um protocolo que permite estabelecer conexões autenticadas e criptografadas entre computadores e servidores.

No GitHub, a autenticação SSH utiliza duas chaves:

| Chave | Característica |
|---|---|
| Chave pública | Pode ser enviada ao GitHub |
| Chave privada | Permanece no computador do usuário |

A chave pública é cadastrada na conta GitHub. A chave privada permanece protegida no computador e é utilizada para comprovar a identidade durante a conexão.

O endereço SSH de um repositório possui o seguinte formato:

```text
git@github.com:usuario/repositorio.git
```

## 10. Configurando autenticação SSH

A configuração SSH é recomendada para quem utiliza Git frequentemente pelo terminal.

### 10.1. Verificando se já existem chaves SSH

No Windows PowerShell:

```powershell
Get-ChildItem ~/.ssh
```

No Linux:

```bash
ls -la ~/.ssh
```

Procure arquivos como:

```text
id_ed25519
id_ed25519.pub
```

O arquivo sem a extensão `.pub` representa a chave privada.

O arquivo `.pub` representa a chave pública.

**Nunca compartilhe a chave privada.**

### 10.2. Gerando uma chave SSH

O GitHub recomenda utilizar o algoritmo Ed25519 quando disponível.

Windows PowerShell:

```powershell
ssh-keygen -t ed25519 -C "seu-email@example.com"
```

Linux:

```bash
ssh-keygen -t ed25519 -C "seu-email@example.com"
```

Durante o processo:

1. O terminal solicitará o local de armazenamento da chave.
2. Pressione Enter para utilizar o caminho padrão.
3. Informe uma senha para proteger a chave privada, se desejar.
4. Confirme a senha.

Os arquivos serão armazenados normalmente em:

```text
~/.ssh/
```

Exemplo:

```text
.ssh/
├── id_ed25519
└── id_ed25519.pub
```

### 10.3. Iniciando o agente SSH no Windows

O agente SSH permite manter a chave carregada para autenticação.

Abra o PowerShell como administrador e execute:

```powershell
Get-Service ssh-agent
```

Configure o serviço para iniciar automaticamente:

```powershell
Set-Service -Name ssh-agent -StartupType Automatic
```

Inicie o serviço:

```powershell
Start-Service ssh-agent
```

Depois, em um terminal com o usuário que utilizará a chave, carregue-a:

```powershell
ssh-add $env:USERPROFILE\.ssh\id_ed25519
```

### 10.4. Iniciando o agente SSH no Linux

Execute:

```bash
eval "$(ssh-agent -s)"
```

Adicione a chave:

```bash
ssh-add ~/.ssh/id_ed25519
```

Para verificar as chaves carregadas:

```bash
ssh-add -l
```

### 10.5. Copiando a chave pública

No Windows PowerShell:

```powershell
Get-Content ~/.ssh/id_ed25519.pub | Set-Clipboard
```

No Linux, caso tenha o utilitário `xclip`:

```bash
xclip -selection clipboard < ~/.ssh/id_ed25519.pub
```

Ou visualize a chave:

```bash
cat ~/.ssh/id_ed25519.pub
```

Copie todo o conteúdo da chave pública.

### 10.6. Cadastrando a chave no GitHub

1. Acesse sua conta GitHub.
2. Clique na foto de perfil.
3. Entre em **Settings**.
4. Acesse **SSH and GPG keys**.
5. Clique em **New SSH key**.
6. Informe um título para identificar o computador.
7. Escolha o tipo de chave de autenticação.
8. Cole o conteúdo da chave pública.
9. Clique em **Add SSH key**.

Endereço direto:

```text
https://github.com/settings/keys
```

### 10.7. Testando a conexão SSH

Execute:

```bash
ssh -T git@github.com
```

Na primeira conexão, pode aparecer uma pergunta sobre confiar na identidade do servidor. Confira a impressão digital publicada pelo GitHub e, se estiver correta, confirme.

Uma conexão bem-sucedida apresenta uma mensagem semelhante a:

```text
Hi usuario! You've successfully authenticated,
but GitHub does not provide shell access.
```

Essa mensagem confirma que a autenticação SSH funcionou.

O GitHub não disponibiliza um terminal shell para acessar seus servidores. O SSH é utilizado para autenticação e operações com os repositórios.

## 11. Configurando autenticação por token (PAT)

Outra maneira de autenticar operações Git via HTTPS é utilizando um Personal Access Token (PAT).

Um PAT é uma credencial gerada pelo GitHub que pode conceder permissões específicas à conta.

Ele funciona como uma senha de aplicação e deve ser tratado como uma informação confidencial.

### 11.1. Criando um token

Acesse:

```text
https://github.com/settings/personal-access-tokens
```

Na área de configurações de desenvolvedor, também é possível acessar:

**Settings → Developer settings → Personal access tokens**

O GitHub oferece duas categorias principais:

- Fine-grained tokens: permitem definir permissões e repositórios específicos.
- Tokens (classic): utilizam escopos de permissão mais amplos.

Sempre que possível, prefira os tokens Fine-grained.

### 11.2. Configurando um Fine-grained token

1. Acesse a área de Personal Access Tokens.
2. Selecione Fine-grained tokens.
3. Clique em Generate new token.
4. Informe um nome para o token.
5. Defina uma data de expiração.
6. Selecione o proprietário do recurso.
7. Escolha os repositórios que poderão ser acessados.
8. Configure as permissões necessárias.
9. Gere o token.

Para operações comuns de leitura e escrita em repositórios, configure somente as permissões necessárias, como acesso de leitura e escrita ao conteúdo dos repositórios.

As permissões devem ser ajustadas de acordo com a operação pretendida.

### 11.3. Utilizando o token no Git

Clone um repositório utilizando HTTPS:

```bash
git clone https://github.com/usuario/repositorio.git
```

Quando solicitado:

```text
Username: seu-usuario
Password: seu-token
```

No campo de senha, informe o token, e não a senha da conta GitHub.

### 11.4. Armazenando credenciais com segurança

É recomendável utilizar um gerenciador de credenciais, como o Git Credential Manager, para evitar informar o token repetidamente.

O Git Credential Manager pode ser instalado e configurado conforme a documentação:

[https://github.com/git-ecosystem/git-credential-manager](https://github.com/git-ecosystem/git-credential-manager)

Evite colocar tokens diretamente nos comandos:

```bash
# NÃO RECOMENDADO
git clone https://TOKEN@github.com/usuario/repositorio.git
```

Isso pode expor a credencial no histórico do terminal, em logs ou em outros locais.

Nunca publique tokens em arquivos do projeto, repositórios, prints ou mensagens.

## 12. Diferenças entre HTTPS, SSH e PAT

| Método | Como funciona | Vantagem | Atenção |
|---|---|---|---|
| HTTPS com Git Credential Manager | Gerencia a autenticação de forma integrada | Configuração simples | Depende do gerenciador de credenciais |
| HTTPS com PAT | Utiliza um token no lugar da senha | Permissões configuráveis | Token precisa ser protegido e renovado |
| SSH | Utiliza chaves pública e privada | Autenticação prática após a configuração | Requer configuração inicial das chaves |

**Recomendação:** para o uso cotidiano do Git no computador, SSH é uma ótima opção. Para HTTPS, utilize preferencialmente Git Credential Manager ou GitHub CLI, evitando manipular tokens manualmente.

## 13. Clonando repositórios do GitHub

Clonar significa copiar um repositório remoto para o computador local.

O processo cria um diretório contendo os arquivos do projeto e o histórico Git.

### 13.1. Clonando por HTTPS

Acesse o repositório no GitHub.

Clique em **Code**, selecione HTTPS e copie o endereço.

Execute:

```bash
git clone https://github.com/usuario/repositorio.git
```

### 13.2. Clonando por SSH

Clique em **Code**, selecione SSH e copie o endereço.

Execute:

```bash
git clone git@github.com:usuario/repositorio.git
```

A autenticação SSH deve estar configurada previamente para acessar repositórios privados ou realizar operações que exigem autenticação.

### 13.3. Clonando para um diretório específico

É possível escolher o nome da pasta local:

```bash
git clone https://github.com/usuario/repositorio.git meu-diretorio
```

Nesse caso, o repositório será armazenado no diretório `meu-diretorio`.

### 13.4. Clonando uma branch específica

Para clonar somente uma branch:

```bash
git clone -b develop https://github.com/usuario/repositorio.git
```

Para clonar uma branch sem baixar todo o histórico:

```bash
git clone --depth 1 -b main https://github.com/usuario/repositorio.git
```

Essa operação é conhecida como clone superficial (shallow clone).

### 13.5. Clonando repositórios de outras pessoas

Repositórios públicos podem ser clonados por qualquer pessoa.

Exemplo:

```bash
git clone https://github.com/microsoft/vscode.git
```

A clonagem não concede permissão para modificar o repositório original.

Para propor alterações, normalmente é necessário criar um fork e enviar um Pull Request.

## 14. Trabalhando com repositórios locais

Depois de clonar ou inicializar um repositório, é possível trabalhar normalmente com os arquivos.

### 14.1. Entrando no diretório

```bash
cd repositorio
```

### 14.2. Verificando o estado do projeto

```bash
git status
```

Esse comando apresenta:

- Arquivos modificados.
- Arquivos novos.
- Arquivos removidos.
- Alterações preparadas para commit.
- Branch atual.

### 14.3. Adicionando arquivos ao controle de versão

Adicionar um arquivo específico:

```bash
git add README.md
```

Adicionar todos os arquivos modificados e não ignorados:

```bash
git add .
```

### 14.4. Registrando alterações

```bash
git commit -m "Descrição da alteração"
```

Um commit representa um registro de alterações no histórico do repositório.

### 14.5. Enviando alterações ao GitHub

```bash
git push
```

Esse comando envia os commits locais para o repositório remoto configurado.

### 14.6. Atualizando o projeto local

```bash
git pull
```

Esse comando busca e integra as alterações do repositório remoto à branch local atual.

### 14.7. Buscando atualizações sem integrar

```bash
git fetch
```

O `fetch` atualiza as referências remotas, mas não integra automaticamente as alterações à branch local.

## 15. Criando e gerenciando branches

Uma branch é uma linha independente de desenvolvimento.

Ela permite desenvolver funcionalidades, corrigir problemas e experimentar mudanças sem alterar diretamente a branch principal.

### 15.1. Listando branches

```bash
git branch
```

Listar branches locais e remotas:

```bash
git branch -a
```

### 15.2. Criando uma branch

```bash
git branch feature/nova-funcionalidade
```

### 15.3. Mudando de branch

```bash
git switch feature/nova-funcionalidade
```

Também é possível criar e acessar uma branch em um único comando:

```bash
git switch -c feature/nova-funcionalidade
```

### 15.4. Enviando uma branch ao GitHub

```bash
git push -u origin feature/nova-funcionalidade
```

### 15.5. Excluindo uma branch local

```bash
git branch -d feature/nova-funcionalidade
```

### 15.6. Excluindo uma branch remota

```bash
git push origin --delete feature/nova-funcionalidade
```

## 16. Pull Requests

Um Pull Request (PR) é uma solicitação para integrar alterações de uma branch em outra.

É muito utilizado em projetos colaborativos.

Um fluxo comum é:

1. Criar uma branch.
2. Implementar as alterações.
3. Criar commits.
4. Enviar a branch ao GitHub.
5. Abrir um Pull Request.
6. Solicitar revisão.
7. Corrigir eventuais problemas.
8. Aprovar e integrar as alterações.

Exemplo:

```mermaid
flowchart TD
    A["Branch main"] --> B["Criar branch feature"]
    B --> C["Desenvolver funcionalidade"]
    C --> D["git add e git commit"]
    D --> E["git push"]
    E --> F["Abrir Pull Request"]
    F --> G["Revisão do código"]
    G --> H["Merge"]
    H --> I["Branch main atualizada"]
```

O Pull Request pode ser criado pela interface web do GitHub ou pelo GitHub CLI.

## 17. Forks e colaboração

Um fork é uma cópia de um repositório hospedada na conta de outro usuário.

Ele permite contribuir com projetos sem possuir permissão direta de escrita no repositório original.

### 17.1. Como criar um fork

1. Acesse o repositório desejado.
2. Clique em **Fork**.
3. Escolha a conta de destino.
4. Confirme a criação.

O GitHub criará uma cópia do projeto na sua conta.

### 17.2. Clonando o fork

```bash
git clone git@github.com:seu-usuario/repositorio.git
```

### 17.3. Configurando o repositório original

Após clonar o fork, adicione o repositório original como `upstream`:

```bash
git remote add upstream https://github.com/autor-original/repositorio.git
```

Confira os remotos:

```bash
git remote -v
```

Normalmente:

- `origin`: seu fork.
- `upstream`: repositório original.

### 17.4. Atualizando o fork

Busque as alterações do repositório original:

```bash
git fetch upstream
```

Integre as alterações da branch principal:

```bash
git switch main
git merge upstream/main
```

Envie a atualização para seu fork:

```bash
git push origin main
```

## 18. Histórico e desfazendo alterações

O Git mantém o histórico das alterações registradas em commits.

### 18.1. Consultando o histórico

```bash
git log
```

Visualização resumida:

```bash
git log --oneline
```

Visualização com branches e grafo:

```bash
git log --oneline --graph --all
```

### 18.2. Consultando diferenças

Verificar alterações ainda não preparadas:

```bash
git diff
```

Verificar alterações preparadas:

```bash
git diff --staged
```

### 18.3. Descartando alterações locais

Descartar alterações não preparadas de um arquivo:

```bash
git restore README.md
```

Retirar um arquivo da área de preparação:

```bash
git restore --staged README.md
```

A segunda operação não apaga as modificações do arquivo. Ela apenas remove o arquivo da área de preparação.

### 18.4. Revertendo um commit

```bash
git revert HASH_DO_COMMIT
```

O `revert` cria um novo commit que desfaz as alterações de um commit anterior.

### 18.5. Resetando commits

```bash
git reset --soft HEAD~1
```

Remove o último commit, mantendo as alterações na área de preparação.

```bash
git reset --mixed HEAD~1
```

Remove o último commit e mantém as alterações nos arquivos, retirando-as da área de preparação.

```bash
git reset --hard HEAD~1
```

Remove o último commit e descarta as alterações correspondentes no diretório de trabalho e na área de preparação.

**Atenção:** `git reset --hard` pode causar perda de alterações. Utilize somente quando compreender as consequências.

## 19. Arquivo .gitignore

O `.gitignore` define arquivos e diretórios que não devem ser incluídos no controle de versão.

É especialmente útil para evitar o envio de arquivos temporários, ambientes virtuais, credenciais, dependências e arquivos gerados automaticamente.

Exemplo de `.gitignore` para projetos Python:

```gitignore
# Ambientes virtuais
.venv/
venv/
env/

# Cache Python
__pycache__/
*.py[cod]

# Arquivos de ambiente
.env
.env.*

# Jupyter
.ipynb_checkpoints/

# IDEs
.vscode/
.idea/

# Logs
*.log

# Arquivos temporários
*.tmp
*.bak

# Dados locais
data/
outputs/
```

Para projetos JavaScript:

```gitignore
# Dependências
node_modules/

# Build
build/
dist/

# Variáveis de ambiente
.env
.env.*

# Logs
npm-debug.log*
yarn-debug.log*

# Cache
.cache/
```

O `.gitignore` não remove arquivos que já estão sendo controlados pelo Git. Se um arquivo já estiver versionado, será necessário removê-lo do índice, sem necessariamente apagá-lo do computador:

```bash
git rm --cached arquivo.txt
```

Depois, registre a alteração:

```bash
git add .gitignore
git commit -m "Atualiza arquivos ignorados"
```

## 20. Principais comandos Git para trabalhar com GitHub

### 20.1. Configuração

| Comando | Função |
|---|---|
| `git --version` | Consulta a versão do Git |
| `git config --global user.name "Nome"` | Configura o nome |
| `git config --global user.email "email"` | Configura o e-mail |
| `git config --global --list` | Lista configurações |
| `git config --global init.defaultBranch main` | Define a branch inicial padrão |

### 20.2. Repositórios

| Comando | Função |
|---|---|
| `git init` | Inicializa um repositório |
| `git clone URL` | Clona um repositório |
| `git status` | Consulta o estado do projeto |
| `git remote -v` | Lista os repositórios remotos |
| `git remote add origin URL` | Adiciona um remoto |
| `git remote set-url origin URL` | Altera o endereço remoto |
| `git remote remove origin` | Remove um remoto |

### 20.3. Arquivos e commits

| Comando | Função |
|---|---|
| `git add arquivo` | Adiciona um arquivo à preparação |
| `git add .` | Adiciona as alterações não ignoradas |
| `git commit -m "mensagem"` | Registra um commit |
| `git log` | Exibe o histórico |
| `git log --oneline` | Exibe o histórico resumido |
| `git diff` | Exibe diferenças |
| `git restore arquivo` | Descarta alterações não preparadas |
| `git rm arquivo` | Remove um arquivo versionado |

### 20.4. Sincronização

| Comando | Função |
|---|---|
| `git fetch` | Busca atualizações remotas |
| `git pull` | Busca e integra atualizações |
| `git push` | Envia commits |
| `git push -u origin main` | Envia e configura rastreamento |
| `git push origin --delete branch` | Exclui uma branch remota |

### 20.5. Branches

| Comando | Função |
|---|---|
| `git branch` | Lista branches locais |
| `git branch -a` | Lista branches locais e remotas |
| `git branch nome` | Cria uma branch |
| `git switch nome` | Alterna de branch |
| `git switch -c nome` | Cria e acessa uma branch |
| `git merge nome` | Integra uma branch |
| `git branch -d nome` | Exclui uma branch local |

## 21. Boas práticas ao utilizar GitHub

Algumas práticas ajudam a manter os projetos organizados e seguros.

### 21.1. Escreva mensagens de commit claras

Evite mensagens genéricas:

```bash
git commit -m "alterações"
git commit -m "teste"
git commit -m "ajustes"
```

Prefira mensagens que expliquem o objetivo da alteração:

```bash
git commit -m "Adiciona autenticação de usuários"
git commit -m "Corrige validação dos formulários"
git commit -m "Atualiza documentação da API"
```

### 21.2. Utilize branches

Evite desenvolver funcionalidades diretamente na branch principal.

Prefira criar branches específicas:

```bash
git switch -c feature/login
git switch -c fix/correcao-api
git switch -c docs/atualiza-readme
```

### 21.3. Mantenha o README atualizado

Todo projeto deve possuir um README que explique:

- Objetivo do projeto.
- Tecnologias utilizadas.
- Requisitos de instalação.
- Como executar.
- Como utilizar.
- Estrutura dos diretórios.
- Como contribuir.

### 21.4. Não publique credenciais

Nunca envie para o GitHub:

- Senhas.
- Tokens.
- Chaves privadas.
- Arquivos `.env` com informações confidenciais.
- Credenciais de bancos de dados.
- Chaves de acesso de serviços em nuvem.

Utilize `.gitignore` e mecanismos de gerenciamento de segredos.

### 21.5. Atualize o repositório frequentemente

Antes de começar a trabalhar, verifique se existem alterações remotas:

```bash
git pull
```

Depois de finalizar uma alteração:

```bash
git status
git add .
git commit -m "Descrição da alteração"
git push
```

### 21.6. Revise alterações antes de enviar

Antes de realizar um commit:

```bash
git status
git diff
git diff --staged
```

Isso ajuda a identificar arquivos indevidos, alterações não intencionais e informações confidenciais.

## 22. Fluxo completo de trabalho: projeto local para GitHub

A seguir está um exemplo completo de criação de projeto local, inicialização do Git e publicação no GitHub.

### Etapa 1 — Criar o diretório

Windows PowerShell:

```powershell
mkdir projeto-exemplo
cd projeto-exemplo
```

Linux:

```bash
mkdir projeto-exemplo
cd projeto-exemplo
```

### Etapa 2 — Criar arquivos e diretórios

```text
projeto-exemplo/
├── README.md
├── .gitignore
├── src/
│   └── main.py
├── tests/
└── docs/
```

### Etapa 3 — Inicializar o Git

```bash
git init
```

### Etapa 4 — Adicionar os arquivos

```bash
git add .
```

### Etapa 5 — Criar o primeiro commit

```bash
git commit -m "Estrutura inicial do projeto"
```

### Etapa 6 — Criar o repositório no GitHub

Pela interface web:

1. Acesse sua conta.
2. Clique em New repository.
3. Informe `projeto-exemplo`.
4. Escolha a visibilidade.
5. Crie o repositório sem inicializar arquivos, pois o projeto já existe localmente.

### Etapa 7 — Conectar o repositório remoto

Com SSH:

```bash
git remote add origin git@github.com:usuario/projeto-exemplo.git
```

Ou HTTPS:

```bash
git remote add origin https://github.com/usuario/projeto-exemplo.git
```

### Etapa 8 — Definir a branch principal

```bash
git branch -M main
```

### Etapa 9 — Enviar o projeto

```bash
git push -u origin main
```

### Etapa 10 — Verificar no GitHub

Acesse:

```text
https://github.com/usuario/projeto-exemplo
```

Os arquivos e diretórios versionados estarão disponíveis no repositório remoto.

## 23. Resolvendo problemas comuns

### 23.1. Erro: Permission denied (publickey)

Esse erro geralmente indica um problema de autenticação SSH.

Verifique:

```bash
ssh -T git@github.com
```

Confira se:

- A chave pública está cadastrada no GitHub.
- A chave privada existe no computador.
- A chave foi carregada no agente SSH.
- O endereço remoto utiliza SSH.
- A conta GitHub possui acesso ao repositório.

### 23.2. Erro: Repository not found

Esse erro pode acontecer quando:

- O endereço do repositório está incorreto.
- O repositório foi removido.
- O usuário não possui permissão de acesso.
- O repositório é privado e a autenticação está incorreta.

Confira o endereço:

```bash
git remote -v
```

### 23.3. Erro: Authentication failed

Verifique se está utilizando uma forma de autenticação válida.

No caso de HTTPS:

- Não utilize a senha comum da conta.
- Utilize um token válido ou Git Credential Manager.
- Confira a expiração e as permissões do token.

### 23.4. Erro: Updates were rejected

Esse erro pode ocorrer quando o repositório remoto possui commits que ainda não existem localmente.

Busque e integre as alterações:

```bash
git pull --rebase origin main
```

Depois:

```bash
git push
```

Caso ocorram conflitos, será necessário resolvê-los antes de concluir o rebase.

### 23.5. Conflitos de merge

Conflitos acontecem quando alterações incompatíveis precisam ser integradas.

O Git pode apresentar marcadores semelhantes a:

```text
<<<<<<< HEAD
Código da versão atual
=======
Código da versão recebida
>>>>>>> outra-branch
```

É necessário editar o arquivo, escolher ou combinar as alterações corretas e remover os marcadores.

Depois:

```bash
git add arquivo-com-conflito
```

Se estiver realizando um merge:

```bash
git commit
```

Se estiver realizando um rebase:

```bash
git rebase --continue
```

## 24. GitHub e recursos complementares

Além do armazenamento de código, o GitHub disponibiliza recursos que ajudam a organizar o ciclo de desenvolvimento.

| Recurso | Finalidade |
|---|---|
| Repositories | Hospedar projetos |
| Issues | Registrar tarefas, erros e solicitações |
| Pull Requests | Revisar e integrar alterações |
| Projects | Organizar atividades e planejamento |
| Actions | Automatizar processos e pipelines |
| Releases | Publicar versões do projeto |
| Packages | Armazenar pacotes |
| Wiki | Documentar projetos |
| GitHub Pages | Hospedar páginas estáticas |
| Discussions | Promover discussões da comunidade |

### 24.1. GitHub Actions

O GitHub Actions permite automatizar tarefas de desenvolvimento.

Exemplos:

- Executar testes automaticamente.
- Verificar qualidade do código.
- Construir imagens Docker.
- Publicar aplicações.
- Executar pipelines CI/CD.

Os workflows normalmente são armazenados em:

```text
.github/workflows/
```

Exemplo de estrutura:

```text
projeto/
├── .github/
│   └── workflows/
│       └── tests.yml
├── src/
├── tests/
└── README.md
```

### 24.2. GitHub Pages

O GitHub Pages permite publicar sites estáticos diretamente a partir de um repositório.

É útil para:

- Portfólios.
- Documentações.
- Sites de projetos.
- Páginas pessoais.

Documentação:

[https://docs.github.com/en/pages](https://docs.github.com/en/pages)

## 25. Referências oficiais

- [GitHub — Site oficial](https://github.com/)
- [GitHub Docs — Documentação oficial](https://docs.github.com/)
- [Getting started with your GitHub account](https://docs.github.com/en/get-started/onboarding/getting-started-with-your-github-account)
- [About remote repositories](https://docs.github.com/en/get-started/git-basics/about-remote-repositories)
- [About authentication to GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github)
- [Connecting to GitHub with SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)
- [Managing personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)
- [Creating a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository)
- [Cloning a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)
- [Git — Documentação oficial](https://git-scm.com/doc)
- [GitHub CLI](https://cli.github.com/)

---

## 26. Resumo do fluxo de trabalho

O fluxo básico para trabalhar com Git e GitHub pode ser resumido nos seguintes comandos:

```bash
# 1. Clonar o repositório
git clone git@github.com:usuario/projeto.git

# 2. Acessar o diretório
cd projeto

# 3. Verificar o estado
git status

# 4. Atualizar o projeto
git pull

# 5. Criar uma branch
git switch -c feature/nova-funcionalidade

# 6. Desenvolver e adicionar alterações
git add .

# 7. Criar um commit
git commit -m "Adiciona nova funcionalidade"

# 8. Enviar a branch ao GitHub
git push -u origin feature/nova-funcionalidade

# 9. Criar um Pull Request pela interface web

# 10. Após a integração, atualizar a branch principal
git switch main
git pull
```

**Conceito central:** o Git controla as versões do projeto localmente, enquanto o GitHub hospeda os repositórios remotamente e fornece ferramentas para colaboração, revisão, organização e automação do desenvolvimento.