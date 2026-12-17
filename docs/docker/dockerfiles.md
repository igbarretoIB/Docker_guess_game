# Dockerfiles

!!! note "Relação com Kubernetes"
    Os Dockerfiles continuam sendo a base de construção das imagens do
    backend, do frontend e da documentação. Na entrega Kubernetes, o
    avaliador baixa as imagens públicas do backend e frontend prontas e
    **não precisa reconstruí-las**. O chart monta a configuração NGINX
    do frontend por ConfigMap, substituindo em execução o `default.conf`
    incorporado à imagem. A documentação é executada separadamente pelo
    Docker Compose. Veja o [guia Kubernetes](../kubernetes/kubernetes.md).

## 1. O que é um Dockerfile?

O **Dockerfile** é um arquivo de configuração que contém instruções utilizadas pelo Docker para construir uma imagem.

Ele funciona como uma receita de construção: cada instrução define uma etapa necessária para preparar o ambiente de uma aplicação.

Por meio de um Dockerfile, podemos especificar:

- Qual imagem será utilizada como base;
- Qual versão de uma linguagem ou ferramenta será utilizada;
- Quais bibliotecas e dependências serão instaladas;
- Quais arquivos e diretórios serão copiados para a imagem;
- Quais variáveis de ambiente serão configuradas;
- Qual diretório será utilizado como diretório de trabalho;
- Quais portas serão utilizadas pela aplicação;
- Qual comando será executado quando o container for iniciado.

No projeto **Guess Game**, existem três Dockerfiles:

| Dockerfile | Responsabilidade | Tecnologias |
|---|---|---|
| `backend/Dockerfile` | Construir o ambiente da API. | Python e Flask |
| `frontend/Dockerfile` | Compilar e disponibilizar a interface web. | Node.js, React e NGINX |
| `docs/Dockerfile` | Gerar e disponibilizar a documentação. | Python, MkDocs e NGINX |

Cada Dockerfile possui uma sequência própria de instruções, considerando as necessidades do componente que será executado.

O banco de dados PostgreSQL não possui um Dockerfile próprio no projeto: seu container utiliza diretamente a imagem `postgres:16-alpine`, definida no `docker-compose.yml`.

---

## 2. Diferença entre Dockerfile, imagem e container

Antes de entender as instruções de um Dockerfile, é importante diferenciar três conceitos fundamentais do Docker.

### 2.1. Dockerfile

É o arquivo que descreve como uma imagem deverá ser construída.

Exemplo:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY run.py .

CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]
```

Esse arquivo descreve algumas das etapas necessárias para preparar um ambiente Python e executar uma aplicação Flask.

O Dockerfile não é a aplicação em execução. Ele contém as instruções utilizadas para construir sua imagem.

### 2.2. Imagem Docker

Uma imagem é um pacote construído a partir das instruções de um Dockerfile.

Ela contém os componentes necessários para criar containers, como:

- Sistema de arquivos;
- Bibliotecas;
- Dependências;
- Código-fonte, quando incluído;
- Configurações;
- Metadados de execução.

As imagens são organizadas em camadas, permitindo o reaproveitamento de partes que não foram modificadas entre diferentes construções.

Uma imagem pode ser utilizada para criar vários containers.

### 2.3. Container

Um container é uma instância de uma imagem Docker.

Quando iniciamos um container, o Docker cria um ambiente isolado para executar os processos definidos na imagem.

Por exemplo, a imagem construída a partir de `backend/Dockerfile` pode ser utilizada para criar o container responsável por executar a API Flask.

### 2.4. Relação entre os três elementos

```mermaid
flowchart TD
    A["Dockerfile<br/>Instruções de construção"]
    B["docker build<br/>Processo de construção"]
    C["Imagem Docker<br/>Ambiente empacotado"]
    D["docker run<br/>Criação e inicialização"]
    E["Container<br/>Aplicação em execução"]

    A --> B
    B --> C
    C --> D
    D --> E
```

O fluxo geral é:

1. Criamos ou configuramos um Dockerfile;
2. O Docker interpreta suas instruções;
3. O processo de build gera uma imagem;
4. A imagem é utilizada para criar um container;
5. O container executa a aplicação.

No Guess Game, o Docker Compose automatiza boa parte desse processo, construindo as imagens e iniciando os containers de acordo com as definições do arquivo Compose.

---

## 3. Imagens Docker e imagens-base

Uma imagem Docker é construída a partir de outras imagens ou de uma configuração inicial de sistema de arquivos.

Na maioria dos projetos, utilizamos imagens-base que já possuem os componentes necessários para executar a aplicação.

No Guess Game, são utilizadas as seguintes imagens-base:

| Imagem | Utilização |
|---|---|
| `python:3.12-slim` | Construção do backend e da documentação |
| `node:18.17.0-alpine` | Construção do frontend React |
| `nginx:1.28-alpine` | Servidor do frontend e da documentação |
| `postgres:16-alpine` | Banco de dados PostgreSQL |

As imagens são disponibilizadas em registros, como o Docker Hub.

### 3.1. O que é o Docker Hub?

O [Docker Hub](https://hub.docker.com/) é um registro de imagens Docker.

Ele permite armazenar, distribuir e compartilhar imagens utilizadas na construção e execução de containers.

Podemos encontrar imagens oficiais de tecnologias como Python, Node.js, PostgreSQL e NGINX.

No projeto Guess Game, utilizamos imagens oficiais como base para construir os ambientes dos serviços.

### 3.2. Estrutura de uma referência de imagem

Uma referência de imagem geralmente possui a seguinte estrutura:

```text
nome-da-imagem:tag
```

Exemplo:

```text
python:3.12-slim
```

| Parte | Significado |
|---|---|
| `python` | Nome da imagem. |
| `3.12` | Versão principal e secundária do Python. |
| `slim` | Variante reduzida da imagem. |

Outro exemplo:

```text
node:18.17.0-alpine
```

| Parte | Significado |
|---|---|
| `node` | Imagem oficial do Node.js. |
| `18.17.0` | Versão específica do Node.js. |
| `alpine` | Variante baseada no Alpine Linux. |

A tag permite selecionar uma versão ou variante específica da imagem.

Isso é importante para manter a consistência entre os ambientes de construção e execução.

### 3.3. Como baixar imagens Docker?

Podemos baixar uma imagem diretamente do Docker Hub utilizando:

```bash
docker pull python:3.12-slim
```

Outros exemplos:

```bash
docker pull node:18.17.0-alpine
docker pull nginx:1.28-alpine
docker pull postgres:16-alpine
```

O comando `docker pull` não constrói uma imagem personalizada. Ele apenas baixa uma imagem já existente em um registro.

Não é necessário baixar manualmente todas as imagens antes de executar um build. O Docker pode obtê-las automaticamente durante a construção.

### 3.4. Como verificar as imagens baixadas?

Para listar as imagens disponíveis localmente:

```bash
docker image ls
```

O resultado apresenta informações como:

| Campo | Descrição |
|---|---|
| `REPOSITORY` | Nome da imagem. |
| `TAG` | Versão ou variante. |
| `IMAGE ID` | Identificador da imagem. |
| `CREATED` | Data de criação. |
| `SIZE` | Tamanho da imagem. |

---

## 4. Principais instruções de um Dockerfile

Os Dockerfiles utilizam instruções específicas para definir cada etapa da construção da imagem.

### 4.1. `FROM`

Define a imagem-base utilizada para construir uma nova imagem.

```dockerfile
FROM python:3.12-slim
```

Nesse caso, a imagem personalizada começa a partir de um ambiente que já contém o Python 3.12.

A instrução `FROM` também pode iniciar diferentes estágios de construção, como ocorre nos Dockerfiles do frontend e da documentação.

### 4.2. `WORKDIR`

Define o diretório de trabalho dentro da imagem.

```dockerfile
WORKDIR /app
```

A partir dessa instrução, comandos que utilizam caminhos relativos passam a considerar `/app` como diretório de referência.

Caso o diretório ainda não exista, o Docker o cria.

Por exemplo:

```dockerfile
WORKDIR /app

COPY run.py .
```

O arquivo será copiado para:

```text
/app/run.py
```

### 4.3. `COPY`

Copia arquivos ou diretórios do contexto de construção para dentro da imagem.

Exemplo:

```dockerfile
COPY requirements.txt .
```

Copia o arquivo `requirements.txt` para o diretório de trabalho atual.

Outro exemplo:

```dockerfile
COPY guess/ ./guess/
```

Copia o conteúdo do diretório `guess/` para `/app/guess/`.

Os caminhos de origem são relativos à raiz do contexto de build, e não necessariamente à localização do Dockerfile.

### 4.4. `RUN`

Executa comandos durante a construção da imagem.

Exemplo:

```dockerfile
RUN pip install --no-cache-dir -r requirements.txt
```

Instala as dependências Python declaradas no arquivo `requirements.txt`.

Outro exemplo:

```dockerfile
RUN npm ci
```

Instala as dependências JavaScript de acordo com o `package-lock.json`.

Os comandos `RUN` são executados durante o build, não a cada inicialização do container.

### 4.5. `ENV`

Define variáveis de ambiente que ficam disponíveis nos estágios e containers derivados da imagem.

Exemplo do backend:

```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
```

As duas variáveis configuram o comportamento do interpretador Python.

No frontend:

```dockerfile
ENV REACT_APP_BACKEND_URL=${REACT_APP_BACKEND_URL}
```

Essa variável é disponibilizada durante a compilação do React.

### 4.6. `ARG`

Define um argumento utilizado durante a construção da imagem.

Exemplo do frontend:

```dockerfile
ARG REACT_APP_BACKEND_URL=""
```

O valor pode ser fornecido durante o build pelo Docker Compose ou pelo comando `docker build`.

Diferentemente de `ENV`, o `ARG` é destinado à configuração do processo de construção. Ele não é, por si só, uma variável de ambiente permanente do container.

### 4.7. `EXPOSE`

Documenta a porta utilizada pela aplicação dentro do container.

Exemplo:

```dockerfile
EXPOSE 5000
```

Isso informa que o backend utiliza a porta 5000.

A instrução `EXPOSE` não publica automaticamente essa porta no computador host.

A publicação é configurada separadamente no Docker Compose por meio de `ports`.

### 4.8. `CMD`

Define o comando padrão executado quando o container é iniciado.

Exemplo do backend:

```dockerfile
CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]
```

Exemplo do NGINX:

```dockerfile
CMD ["nginx", "-g", "daemon off;"]
```

O formato JSON, também chamado de formato exec, permite executar o processo diretamente, sem um shell intermediário.

---

# 5. Contexto de construção (Build Context)

O contexto de construção é o conjunto de arquivos que o Docker pode acessar durante a construção de uma imagem.

Ele é definido pelo comando `docker build` ou pela propriedade `build.context` do Docker Compose.

Por exemplo:

```yaml
backend:
  build:
    context: .
    dockerfile: backend/Dockerfile
```

Nesse caso:

- `context: .` define a raiz do projeto como contexto;
- `dockerfile: backend/Dockerfile` indica o arquivo que contém as instruções de construção.

A instrução:

```dockerfile
COPY requirements.txt .
```

procura `requirements.txt` na raiz do contexto, e não dentro de `backend/`.

### 5.1. Contextos utilizados no Guess Game

| Serviço | Contexto | Dockerfile |
|---|---|---|
| Backend | `.` | `backend/Dockerfile` |
| Frontend | `./frontend` | `Dockerfile` |
| Docs | `.` | `./docs/Dockerfile` |

Essa diferença é importante para compreender os caminhos utilizados nas instruções `COPY`.

Por exemplo, no Dockerfile de documentação:

```dockerfile
COPY docs/mkdocs.yml ./mkdocs.yml
```

O arquivo de origem é procurado em:

```text
<raiz-do-projeto>/docs/mkdocs.yml
```

Isso acontece porque o contexto de construção da documentação é a raiz do projeto.

### 5.2. Estrutura simplificada dos arquivos utilizados

```text
Kubernetes_guess_game/
│
├── docker-compose.yml
├── requirements.txt
├── run.py
│
├── backend/
│   └── Dockerfile
│
├── guess/
│   └── ...
│
├── repository/
│   └── ...
│
├── frontend/
│   ├── Dockerfile
│   ├── package.json
│   ├── package-lock.json
│   ├── default.conf
│   └── src/
│       └── ...
│
└── docs/
    ├── Dockerfile
    ├── docs-nginx.conf
    ├── docs-requirements.txt
    ├── mkdocs.yml
    ├── assets/
    ├── stylesheets/
    ├── javascripts/
    └── ...
```

---

### 5.3. Arquivos `.dockerignore`

O Docker utiliza arquivos `.dockerignore` para remover arquivos e diretórios do contexto de construção antes de enviá-lo ao mecanismo de build.

O projeto utiliza dois arquivos:

| Arquivo | Contexto | Finalidade |
|---|---|---|
| `.dockerignore` | Raiz do projeto | Exclui `.env`, `.venv`, caches Python, dependências Node e saídas geradas |
| `frontend/.dockerignore` | Diretório `frontend/` | Exclui `node_modules`, arquivos de build, cobertura e artefatos gerados pelo Cypress |

O `.dockerignore` da raiz mantém `.git` no contexto porque `docs/Dockerfile` executa:

```dockerfile
COPY .git/ ./.git/
```

O histórico Git é utilizado pelo plugin `git-revision-date-localized` para calcular datas de criação e revisão das páginas.

**Importante:** não adicione `.git` ao `.dockerignore` da raiz sem alterar também a estratégia de construção da documentação. Caso contrário, o comando `COPY .git/` falhará.

A separação dos contextos também é relevante:

- Backend: contexto `.` (raiz), com o `.dockerignore` da raiz.
- Documentação: contexto `.` (raiz), com o `.dockerignore` da raiz e o histórico Git preservado.
- Frontend: contexto `./frontend`, com `frontend/.dockerignore`.

# 6. Dockerfile do Backend

O arquivo `backend/Dockerfile` é responsável por construir a imagem utilizada para executar a API Flask.

Ele utiliza a imagem Python 3.12 em sua variante reduzida e possui um único estágio de construção.

## 6.1. Código do Dockerfile

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY run.py .

COPY guess/ ./guess/

COPY repository/ ./repository/

EXPOSE 5000

CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]
```

## 6.2. Imagem-base

```dockerfile
FROM python:3.12-slim
```

Define a imagem oficial do Python que será utilizada como base.

- `python`: imagem oficial com o interpretador Python;
- `3.12`: versão do Python;
- `slim`: variante reduzida da imagem.

A variante slim reduz a quantidade de componentes incluídos na imagem-base.

## 6.3. Variáveis de ambiente

```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
```

A variável:

```dockerfile
ENV PYTHONDONTWRITEBYTECODE=1
```

Impede que o Python gere arquivos `.pyc` durante a execução.

A variável:

```dockerfile
ENV PYTHONUNBUFFERED=1
```

Impede que a saída do Python seja armazenada em buffer.

Com isso, mensagens de `print()`, logs e erros são enviados diretamente para a saída padrão do container.

Essa configuração facilita o acompanhamento dos logs utilizando:

```bash
docker compose logs backend
```

ou:

```bash
docker compose logs backend
```

## 6.4. Diretório de trabalho

```dockerfile
WORKDIR /app
```

Define `/app` como diretório de trabalho dentro do container.

As instruções seguintes que utilizarem caminhos relativos considerarão esse diretório.

A estrutura interna será organizada a partir de `/app`.

## 6.5. Cópia do arquivo de dependências

```dockerfile
COPY requirements.txt .
```

Copia o arquivo `requirements.txt` da raiz do contexto de build para `/app`.

Esse arquivo contém as dependências Python necessárias para o projeto, incluindo bibliotecas utilizadas pelo backend.

A cópia é feita separadamente do restante do código para favorecer o reaproveitamento do cache de camadas.

Se o arquivo de dependências não mudar, o Docker poderá reutilizar a camada de instalação em builds posteriores.

## 6.6. Instalação das dependências

```dockerfile
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt
```

Essa instrução executa dois comandos:

1. Atualiza o gerenciador de pacotes `pip`;
2. Instala as bibliotecas declaradas em `requirements.txt`.

O operador `&&` executa o segundo comando somente se o primeiro terminar com sucesso.

A opção `--no-cache-dir` evita manter o cache local do pip, reduzindo o espaço ocupado pela instalação.

## 6.7. Cópia dos arquivos da aplicação

```dockerfile
COPY run.py .
```

Copia o arquivo `run.py` para `/app`.

Ele é utilizado pelo Flask CLI para localizar a aplicação.

Em seguida:

```dockerfile
COPY guess/ ./guess/
```

Copia o diretório `guess/`, que contém os módulos principais do backend, incluindo a inicialização da aplicação e as rotas.

Por fim:

```dockerfile
COPY repository/ ./repository/
```

Copia os módulos responsáveis pela persistência e pelo acesso aos dados.

A estrutura resultante é:

```text
/app/
│
├── run.py
├── requirements.txt
│
├── guess/
│   └── ...
│
└── repository/
    └── ...
```

## 6.8. Porta da aplicação

```dockerfile
EXPOSE 5000
```

Documenta que a API Flask utiliza a porta TCP 5000 dentro do container.

No projeto, o backend disponibiliza essa porta internamente para os demais serviços.

A propriedade `EXPOSE` não publica a porta diretamente no host.

## 6.9. Comando de inicialização

```dockerfile
CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]
```

Define o comando executado quando o container é iniciado.

| Argumento | Função |
|---|---|
| `flask` | Executa a interface de linha de comando do Flask |
| `--app run.py` | Indica o arquivo utilizado para localizar a aplicação |
| `run` | Inicia o servidor integrado do Flask |
| `--host=0.0.0.0` | Faz o servidor escutar em todas as interfaces de rede do container |
| `--port=5000` | Define a porta TCP 5000 |

O endereço `0.0.0.0` é importante porque permite que o servidor aceite conexões vindas de outras interfaces de rede do container, incluindo a rede Docker.

---

# 7. Dockerfile do Frontend

O arquivo `frontend/Dockerfile` é responsável por construir a interface React e disponibilizar os arquivos gerados utilizando o NGINX.

Diferentemente do backend, ele utiliza um **build multi-stage**, ou seja, possui dois estágios:

1. `builder`: instala as dependências e compila a aplicação React;
2. Estágio NGINX: recebe os arquivos compilados e disponibiliza a interface web.

Essa separação permite utilizar Node.js apenas durante a construção da aplicação, sem precisar mantê-lo na imagem final.

## 7.1. Código do Dockerfile

```dockerfile
FROM node:18.17.0-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN npm ci

COPY . .

ARG REACT_APP_BACKEND_URL=""

ENV REACT_APP_BACKEND_URL=${REACT_APP_BACKEND_URL}

RUN npm run build

FROM nginx:1.28-alpine

RUN rm -rf /usr/share/nginx/html/*

COPY --from=builder /app/build /usr/share/nginx/html

COPY default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

## 7.2. Primeiro estágio: construção do React

```dockerfile
FROM node:18.17.0-alpine AS builder
```

Define a imagem-base do primeiro estágio.

- `node`: imagem oficial do Node.js;
- `18.17.0`: versão utilizada;
- `alpine`: variante baseada no Alpine Linux;
- `AS builder`: atribui o nome `builder` ao estágio.

O nome `builder` permite que os arquivos gerados sejam referenciados posteriormente pelo segundo estágio.

### 7.2.1. Diretório de trabalho

```dockerfile
WORKDIR /app
```

Define `/app` como diretório de trabalho.

Os comandos seguintes serão executados considerando esse diretório.

### 7.2.2. Cópia dos arquivos de dependências

```dockerfile
COPY package.json package-lock.json ./
```

Copia os arquivos de gerenciamento do projeto Node.js.

O `package.json` contém informações do projeto, scripts e dependências.

O `package-lock.json` registra as versões específicas das dependências, incluindo dependências transitivas.

A cópia desses arquivos ocorre antes da cópia do restante do código para favorecer o cache do Docker.

### 7.2.3. Instalação das dependências

```dockerfile
RUN npm ci
```

Instala as dependências registradas no `package-lock.json`.

O comando `npm ci` é apropriado para builds automatizados porque utiliza as versões registradas no arquivo de lock e não o atualiza durante a instalação.

### 7.2.4. Cópia do código-fonte

```dockerfile
COPY . .
```

Copia o conteúdo do contexto de build do frontend para `/app`.

Como o contexto configurado no Compose é `./frontend`, essa instrução copia os arquivos desse diretório.

Entre eles estão os componentes React, arquivos TypeScript, CSS, imagens e demais configurações utilizadas pelo projeto.

### 7.2.5. Argumento de construção

```dockerfile
ARG REACT_APP_BACKEND_URL=""
```

Declara um argumento de construção utilizado para configurar a URL base do backend.

O valor padrão é uma string vazia.

No Docker Compose, esse argumento é informado por:

```yaml
frontend:
  build:
    context: ./frontend
    dockerfile: Dockerfile
    args:
      REACT_APP_BACKEND_URL: ""
```

O valor pode ser utilizado durante a compilação do frontend.

### 7.2.6. Variável de ambiente para a compilação

```dockerfile
ENV REACT_APP_BACKEND_URL=${REACT_APP_BACKEND_URL}
```

Transforma o argumento de construção em uma variável de ambiente disponível durante o processo de build.

Em aplicações React tradicionais criadas com Create React App, variáveis com prefixo `REACT_APP_` podem ser incorporadas aos arquivos JavaScript durante a compilação.

Portanto, alterar essa variável depois que a imagem final foi construída não modifica automaticamente os arquivos JavaScript já gerados.

### 7.2.7. Compilação da aplicação

```dockerfile
RUN npm run build
```

Executa o script `build` definido no `package.json`.

Esse processo compila a aplicação React, processa seus arquivos e gera os recursos estáticos utilizados pelo servidor web.

No projeto, o resultado é armazenado no diretório:

```text
/app/build
```

Esse diretório será transferido para o segundo estágio.

## 7.3. Segundo estágio: servidor NGINX

```dockerfile
FROM nginx:1.28-alpine
```

Inicia um novo estágio utilizando a imagem oficial do NGINX.

Esse estágio é independente do primeiro: não herda automaticamente os arquivos, dependências ou ferramentas instalados no `builder`.

Apenas os arquivos explicitamente copiados serão transferidos entre os estágios.

### 7.3.1. Limpeza do diretório padrão

```dockerfile
RUN rm -rf /usr/share/nginx/html/*
```

Remove os arquivos existentes no diretório padrão de conteúdo do NGINX.

O diretório:

```text
/usr/share/nginx/html
```

é utilizado para disponibilizar os arquivos estáticos aos navegadores.

A limpeza evita que a página padrão do NGINX seja exibida junto com a aplicação React.

### 7.3.2. Transferência dos arquivos compilados

```dockerfile
COPY --from=builder /app/build /usr/share/nginx/html
```

Essa instrução transfere os arquivos produzidos no primeiro estágio para o segundo.

| Elemento | Significado |
|---|---|
| `--from=builder` | Identifica o estágio de origem |
| `/app/build` | Diretório gerado pela compilação React |
| `/usr/share/nginx/html` | Diretório público do NGINX |

O NGINX passa a disponibilizar os arquivos compilados da aplicação.

Não é necessário instalar Node.js na imagem final para servir esses arquivos.

### 7.3.3. Configuração personalizada do NGINX

```dockerfile
COPY default.conf /etc/nginx/conf.d/default.conf
```

Copia o arquivo `frontend/default.conf` para o diretório de configurações do NGINX.

Esse arquivo define o comportamento do servidor, incluindo:

- Porta de escuta;
- Diretório dos arquivos estáticos;
- Tratamento das rotas do React;
- Encaminhamento das requisições para o backend Flask;
- Configurações de proxy reverso.

### 7.3.4. Porta do NGINX

```dockerfile
EXPOSE 80
```

Documenta que o NGINX utiliza a porta 80 dentro do container.

No Docker Compose, essa porta é publicada por:

```yaml
ports:
  - "8080:80"
```

O acesso externo ocorre pelo endereço:

```text
http://localhost:8080
```

### 7.3.5. Comando de inicialização

```dockerfile
CMD ["nginx", "-g", "daemon off;"]
```

Inicia o NGINX em primeiro plano.

O parâmetro `daemon off;` impede que o servidor se transforme em um processo em segundo plano.

Isso é importante porque o container permanece ativo enquanto seu processo principal estiver executando.

---

# 8. Dockerfile da Documentação

O arquivo `docs/Dockerfile` é responsável por construir e disponibilizar a documentação técnica do Guess Game.

Ele utiliza **build multi-stage**, separando o ambiente de geração do site do ambiente que o disponibiliza.

Os dois estágios são:

1. `docs-builder`: utiliza Python, MkDocs e Git para gerar o site estático e consultar o histórico do repositório;
2. `docs-server`: utiliza NGINX para disponibilizar os arquivos gerados.

Essa estratégia evita manter Python, pip, Git e as dependências do MkDocs na imagem final.

## 8.1. Código do Dockerfile

```dockerfile
# ============================================================
# Estágio 1: Construção da documentação
# ============================================================

FROM python:3.12-slim AS docs-builder

WORKDIR /app

# Instala o Git necessário para consultar o histórico.
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

# Copia os arquivos de dependências.
COPY requirements.txt .
COPY docs/docs-requirements.txt .

# Instala as dependências Python.
RUN pip install --no-cache-dir \
    -r requirements.txt \
    -r docs-requirements.txt

# Copia a configuração do MkDocs.
COPY docs/mkdocs.yml ./mkdocs.yml

# Copia os arquivos da documentação.
COPY docs/ ./docs/

# Copia os módulos Python utilizados pela documentação.
COPY guess/ ./guess/
COPY repository/ ./repository/

# Disponibiliza o histórico Git para o plugin de revisão.
COPY .git/ ./.git/

# Gera o site estático.
RUN mkdocs build --clean


# ============================================================
# Estágio 2: Publicação da documentação com NGINX
# ============================================================

FROM nginx:1.28-alpine AS docs-server

# Remove a página padrão do NGINX.
RUN rm -rf /usr/share/nginx/html/*

# Copia o site gerado no primeiro estágio.
COPY --from=docs-builder /app/site/ /usr/share/nginx/html/

# Copia a configuração personalizada do NGINX.
COPY docs/docs-nginx.conf /etc/nginx/conf.d/default.conf

# Expõe a porta HTTP.
EXPOSE 80

# Inicia o NGINX em primeiro plano.
CMD ["nginx", "-g", "daemon off;"]
```

## 8.2. Primeiro estágio: docs-builder

```dockerfile
FROM python:3.12-slim AS docs-builder
```

Define a imagem Python utilizada para construir a documentação.

- `python`: imagem oficial do Python;
- `3.12`: versão do interpretador;
- `slim`: variante reduzida;
- `AS docs-builder`: nome atribuído ao estágio de construção.

O nome `docs-builder` permite referenciar os arquivos gerados nesse estágio posteriormente.

### 8.2.1. Diretório de trabalho

```dockerfile
WORKDIR /app
```

Define `/app` como diretório de trabalho dentro do estágio Python.

As instruções seguintes que utilizarem caminhos relativos considerarão esse diretório.

### 8.2.2. Instalação do Git

```dockerfile
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*
```

Instala o Git no ambiente utilizado para construir a documentação.

Essa instalação é necessária porque o projeto utiliza o plugin `mkdocs-git-revision-date-localized`, que consulta o histórico do repositório para obter informações sobre as datas dos arquivos.

O plugin utiliza a biblioteca GitPython, que precisa encontrar o executável `git` disponível no ambiente.

A instrução executa três operações:

1. `apt-get update`: atualiza a lista de pacotes disponíveis;
2. `apt-get install`: instala o Git sem recomendações adicionais;
3. `rm -rf /var/lib/apt/lists/*`: remove os arquivos temporários das listas de pacotes, reduzindo o espaço utilizado na camada.

O Git é instalado somente no estágio `docs-builder`. Ele não precisa estar presente na imagem final do NGINX.

### 8.2.3. Cópia dos arquivos de dependências

```dockerfile
COPY requirements.txt .
COPY docs/docs-requirements.txt .
```

O Docker copia dois arquivos de dependências.

**Primeiro arquivo:**

```dockerfile
COPY requirements.txt .
```

Copia o `requirements.txt` localizado na raiz do projeto para `/app`.

Esse arquivo contém as dependências Python gerais do projeto.

**Segundo arquivo:**

```dockerfile
COPY docs/docs-requirements.txt .
```

Copia o arquivo adicional de dependências da documentação para `/app`.

Ele contém as ferramentas necessárias para construir o site, incluindo o MkDocs e seus plugins.

### 8.2.4. Instalação das dependências

```dockerfile
RUN pip install --no-cache-dir \
    -r requirements.txt \
    -r docs-requirements.txt
```

Instala as dependências declaradas nos dois arquivos.

O parâmetro `-r` informa ao pip que deve ler as dependências de um arquivo.

A opção `--no-cache-dir` evita manter o cache local do pip.

Entre as ferramentas utilizadas estão o MkDocs, o tema Material, o mkdocstrings e os plugins configurados no projeto.

### 8.2.5. Cópia da configuração do MkDocs

```dockerfile
COPY docs/mkdocs.yml ./mkdocs.yml
```

Copia o arquivo de configuração do MkDocs para:

```text
/app/mkdocs.yml
```

O arquivo original está localizado em:

```text
docs/mkdocs.yml
```

Essa configuração define o tema, os plugins, as extensões Markdown, a navegação, os recursos adicionais e as informações do repositório.

Entre as configurações relacionadas ao GitHub estão:

```yaml
repo_url: https://github.com/igbarretoIB/Kubernetes_guess_game
repo_name: igbarretoIB/Kubernetes_guess_game
edit_uri: edit/main/docs/
```

Essas propriedades têm as seguintes responsabilidades:

| Propriedade | Função |
|---|---|
| `repo_url` | Define o endereço do repositório no GitHub. |
| `repo_name` | Define o nome apresentado para o repositório. |
| `edit_uri` | Define o caminho utilizado para acessar a edição dos arquivos no GitHub. |

Os valores de URL e branch devem corresponder ao repositório e à branch efetivamente utilizados pelo projeto.

Essas configurações permitem integrar a documentação ao repositório, oferecendo acesso ao código-fonte e atalhos para visualizar ou editar os arquivos.

### 8.2.6. Cópia dos arquivos da documentação

```dockerfile
COPY docs/ ./docs/
```

Copia o conteúdo do diretório `docs/` do projeto para `/app/docs/`.

Isso inclui os arquivos e diretórios necessários para construir a documentação, como:

- Arquivos Markdown;
- Imagens e recursos;
- Folhas de estilo;
- Scripts JavaScript;
- Configurações auxiliares;
- Arquivos de suporte.

A estrutura resultante é utilizada pelo MkDocs durante o build.

### 8.2.7. Cópia dos módulos Python

```dockerfile
COPY guess/ ./guess/
COPY repository/ ./repository/
```

Copia os diretórios `guess/` e `repository/` para dentro do ambiente de construção.

Esses módulos são utilizados pela documentação técnica, inclusive pelo plugin `mkdocstrings`, que permite documentar componentes do código Python.

Essas cópias não significam que o container final da documentação executará o backend ou o banco de dados. Elas são necessárias durante o estágio de construção.

### 8.2.8. Cópia do histórico Git

```dockerfile
COPY .git/ ./.git/
```

Copia o diretório `.git` da raiz do projeto para `/app/.git`.

Esse diretório contém os metadados e o histórico do repositório Git, incluindo os commits utilizados para identificar as datas de criação e modificação dos arquivos.

Essa etapa é necessária para que o plugin `mkdocs-git-revision-date-localized` consiga consultar o histórico durante a execução do MkDocs.

É importante diferenciar duas configurações:

- `repo_url`, `repo_name` e `edit_uri` integram a documentação ao GitHub;
- `.git` disponibiliza o histórico local necessário ao plugin de datas de revisão.

O endereço público do GitHub, isoladamente, não fornece ao plugin o histórico local durante o build.

**Atenção ao contexto de construção:** como o Dockerfile utiliza `COPY .git/`, o diretório `.git` precisa estar disponível no contexto de build. Portanto, o `.dockerignore` não pode excluí-lo.

Em ambientes de integração contínua, como GitHub Actions, também é necessário garantir que o checkout disponibilize o histórico necessário. Quando o plugin precisa consultar o histórico completo, uma configuração apropriada é utilizar `fetch-depth: 0` na ação de checkout.

### 8.2.9. Geração do site estático

```dockerfile
RUN mkdocs build --clean
```

Executa a construção da documentação.

O MkDocs lê a configuração, processa os arquivos Markdown, aplica o tema, executa os plugins e gera os arquivos estáticos do site.

Durante esse processo, o plugin de datas de revisão pode consultar o histórico Git disponibilizado no estágio anterior.

A opção `--clean` solicita a limpeza do diretório de saída antes da geração.

O resultado é produzido em:

```text
/app/site/
```

Esse diretório contém os arquivos HTML, CSS, JavaScript, imagens e demais recursos que serão disponibilizados pelo NGINX.

## 8.3. Segundo estágio: docs-server

```dockerfile
FROM nginx:1.28-alpine AS docs-server
```

Inicia um novo estágio utilizando a imagem NGINX.

Esse estágio recebe apenas os arquivos necessários para disponibilizar a documentação.

O Python, o pip, o Git e as dependências do MkDocs não são instalados novamente nesse ambiente.

### 8.3.1. Limpeza do diretório padrão

```dockerfile
RUN rm -rf /usr/share/nginx/html/*
```

Remove os arquivos existentes no diretório padrão do NGINX.

O objetivo é evitar que arquivos da página padrão do servidor sejam misturados com a documentação.

### 8.3.2. Transferência do site gerado

```dockerfile
COPY --from=docs-builder /app/site/ /usr/share/nginx/html/
```

Copia o site estático produzido no primeiro estágio para o diretório público do NGINX.

| Elemento | Significado |
|---|---|
| `--from=docs-builder` | Identifica o estágio de origem |
| `/app/site/` | Diretório gerado pelo MkDocs |
| `/usr/share/nginx/html/` | Diretório público do NGINX |

Essa instrução é a ligação entre os dois estágios.

O primeiro estágio gera os arquivos e o segundo recebe esses arquivos para disponibilizá-los.

O diretório `.git` não é copiado para o estágio final. Assim, o histórico do repositório é utilizado durante a construção, mas não precisa integrar a imagem de publicação.

### 8.3.3. Configuração personalizada do NGINX

```dockerfile
COPY docs/docs-nginx.conf /etc/nginx/conf.d/default.conf
```

Copia a configuração personalizada do NGINX para:

```text
/etc/nginx/conf.d/default.conf
```

O arquivo de origem é:

```text
docs/docs-nginx.conf
```

Essa configuração define como o NGINX deve servir o site estático da documentação.

Diferentemente do NGINX do frontend, esse servidor não precisa encaminhar requisições para a API Flask.

Sua responsabilidade é disponibilizar os arquivos HTML, CSS, JavaScript e demais recursos produzidos pelo MkDocs.

### 8.3.4. Porta do NGINX

```dockerfile
EXPOSE 80
```

Documenta que o NGINX utiliza a porta 80 dentro do container.

No Docker Compose, a porta é publicada por:

```yaml
ports:
  - "8081:80"
```

Dessa maneira, o usuário pode acessar a documentação pelo navegador:

```text
http://localhost:8081
```

### 8.3.5. Comando de inicialização

```dockerfile
CMD ["nginx", "-g", "daemon off;"]
```

Inicia o servidor NGINX em primeiro plano.

O container permanece ativo enquanto o processo principal do NGINX estiver executando.

## 8.4. Integração com GitHub e histórico de versões

A integração com o GitHub ocorre por meio de duas partes complementares.

**Configuração do MkDocs**

O arquivo `mkdocs.yml` define as informações do repositório:

```yaml
repo_url: https://github.com/igbarretoIB/Kubernetes_guess_game
repo_name: igbarretoIB/Kubernetes_guess_game
edit_uri: edit/main/docs/
```

Essas configurações permitem que o tema Material apresente atalhos relacionados ao repositório e à edição das páginas.

**Disponibilização do histórico durante o build**

O Dockerfile instala o Git e copia `.git` para o estágio `docs-builder`.

Essa preparação permite que o plugin `mkdocs-git-revision-date-localized` consulte o histórico e apresente informações de criação e atualização dos arquivos da documentação.

O plugin também precisa estar instalado em `docs/docs-requirements.txt` e habilitado no `mkdocs.yml`.

Exemplo de configuração:

```yaml
plugins:
  - search

  - git-revision-date-localized:
      enable_creation_date: true
      type: date

  - glightbox:
      zoomable: true
      draggable: true
      auto_caption: true
```

A configuração apresentada é ilustrativa: deve ser mantida em conjunto com os demais plugins já utilizados pelo projeto.

### 8.4.1. Considerações sobre GitHub Actions

Se a documentação for construída por meio de GitHub Actions, é importante garantir que o checkout disponibilize o histórico Git.

Um exemplo de configuração é:

```yaml
- name: Checkout do repositório
  uses: actions/checkout@v4
  with:
    fetch-depth: 0
```

O parâmetro `fetch-depth: 0` solicita o histórico completo do repositório, em vez de limitar o checkout ao commit mais recente.

Isso é especialmente importante quando o plugin precisa consultar datas de criação e modificação de arquivos ao longo do histórico.

O Dockerfile não executa o GitHub Actions. Ele apenas utiliza os arquivos disponíveis no contexto de construção. O workflow é responsável por preparar o checkout antes de executar o build.

## 8.5. Funcionamento do build multi-stage da documentação

O processo pode ser representado da seguinte maneira:

```mermaid
flowchart TD
    A["Docker Compose<br/>context: ."] --> B["docs/Dockerfile"]

    B --> C["Estágio 1<br/>docs-builder"]
    C --> D["Imagem Python 3.12"]
    D --> E["Instalação do Git"]
    E --> F["Cópia dos requirements"]
    F --> G["Instalação das dependências"]
    G --> H["Cópia do mkdocs.yml"]
    H --> I["Cópia dos arquivos docs/"]
    I --> J["Cópia de guess/ e repository/"]
    J --> K["Cópia do histórico .git"]
    K --> L["mkdocs build --clean"]
    L --> M["/app/site/"]

    M --> N["Estágio 2<br/>docs-server"]
    N --> O["Imagem NGINX 1.28 Alpine"]
    O --> P["Limpeza do diretório HTML"]
    P --> Q["COPY --from=docs-builder"]
    Q --> R["/usr/share/nginx/html/"]
    R --> S["Documentação publicada"]
```

O fluxo ocorre da seguinte maneira:

1. O Docker inicia o estágio `docs-builder`;
2. O ambiente Python é preparado;
3. O Git é instalado;
4. Os arquivos de dependências são copiados;
5. As dependências são instaladas;
6. A configuração do MkDocs é copiada;
7. Os arquivos da documentação são copiados;
8. Os módulos Python necessários à documentação são copiados;
9. O histórico Git é disponibilizado;
10. O MkDocs gera o site estático e consulta o histórico quando necessário;
11. O Docker inicia o estágio `docs-server`;
12. O NGINX recebe os arquivos gerados;
13. A configuração personalizada do NGINX é instalada;
14. O servidor é iniciado.

O resultado final é uma imagem baseada em NGINX que contém a documentação já construída, sem precisar incluir o ambiente de desenvolvimento Python, o Git ou o histórico do repositório.

---

# 9. O que é build multi-stage?

O **multi-stage build** é uma técnica do Docker que permite dividir a construção de uma imagem em diferentes estágios.

Cada instrução `FROM` inicia um novo estágio, que pode utilizar uma imagem-base diferente.

Os estágios podem ter nomes, definidos por `AS`, e os arquivos necessários podem ser transferidos entre eles por meio de `COPY --from`.

Essa estratégia permite separar:

- Ferramentas utilizadas para construir uma aplicação;
- Dependências necessárias durante a compilação;
- Arquivos finais necessários para executar ou disponibilizar a aplicação.

A documentação oficial do Docker explica que os estágios anteriores podem fornecer apenas os artefatos necessários ao estágio final, sem incluir automaticamente todas as ferramentas de construção na imagem resultante.

### 9.1. Exemplo simplificado

```dockerfile
FROM node:18-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN npm ci

COPY . .

RUN npm run build

FROM nginx:alpine

COPY --from=builder /app/build /usr/share/nginx/html

CMD ["nginx", "-g", "daemon off;"]
```

Nesse exemplo:

- O primeiro estágio utiliza Node.js para compilar a aplicação;
- O segundo estágio utiliza NGINX para servir os arquivos compilados;
- O comando `COPY --from=builder` transfere somente o diretório de arquivos gerados.

### 9.2. Vantagens

Entre as principais vantagens estão:

- Separação entre construção e execução;
- Imagens finais potencialmente menores;
- Menor quantidade de ferramentas no ambiente final;
- Organização das etapas de construção;
- Redução de componentes desnecessários na imagem de produção;
- Possibilidade de utilizar imagens-base diferentes em cada estágio.

### 9.3. Multi-stage no Guess Game

| Serviço | Estágio de construção | Estágio final | Resultado |
|---|---|---|---|
| Backend | Não possui | Python 3.12 | API Flask |
| Frontend | `builder` com Node.js | NGINX | Interface React |
| Docs | `docs-builder` com Python | `docs-server` com NGINX | Documentação MkDocs |

O backend não utiliza multi-stage porque seu Dockerfile possui apenas um estágio Python.

O frontend utiliza multi-stage porque precisa do Node.js para compilar o React, mas utiliza NGINX para servir os arquivos finais.

A documentação utiliza multi-stage porque precisa do Python e do MkDocs para gerar o site, mas utiliza NGINX para publicar o resultado.

---

# 10. Comparação entre os três Dockerfiles

Os três Dockerfiles seguem o mesmo princípio: construir um ambiente isolado para executar um componente da aplicação.

Entretanto, cada um possui necessidades diferentes.

| Característica | Backend | Frontend | Docs |
|---|---|---|---|
| Imagem inicial | `python:3.12-slim` | `node:18.17.0-alpine` | `python:3.12-slim` |
| Quantidade de estágios | 1 | 2 | 2 |
| Ferramenta de construção | pip | npm | pip e MkDocs |
| Instalação de dependências | `pip install` | `npm ci` | `pip install` |
| Geração de artefatos | Não há etapa separada | `npm run build` | `mkdocs build --clean` |
| Servidor final | Flask | NGINX | NGINX |
| Porta interna | 5000 | 80 | 80 |
| Imagem-base final | Python | NGINX | NGINX |

### 10.1. Por que o backend não utiliza multi-stage?

O backend precisa manter o ambiente Python e as dependências necessárias para executar a API Flask.

O Dockerfile atual instala as dependências e copia os módulos da aplicação para o mesmo estágio.

Não existe uma etapa separada de geração de arquivos estáticos que precise ser transferida para outro ambiente.

### 10.2. Por que o frontend utiliza multi-stage?

O frontend precisa do Node.js e do npm para instalar as dependências e compilar o React.

Entretanto, depois que a aplicação é compilada, os arquivos gerados são estáticos.

O NGINX consegue disponibilizar esses arquivos sem precisar manter o Node.js instalado.

Por isso, utilizamos um estágio para compilar e outro para executar.

### 10.3. Por que a documentação utiliza multi-stage?

O MkDocs precisa de Python e de suas dependências para gerar as páginas HTML.

Porém, depois da geração, o resultado é composto por arquivos estáticos.

O NGINX consegue disponibilizar esses arquivos sem precisar manter o ambiente Python ou o MkDocs instalado.

Por isso, também utilizamos dois estágios.

---

# 11. Como o Docker Compose utiliza os Dockerfiles?

Os Dockerfiles descrevem como as imagens devem ser construídas.

O Docker Compose utiliza essas instruções por meio da propriedade `build`.

No Guess Game, existem três configurações de construção.

### 11.1. Backend

```yaml
backend:
  build:
    context: .
    dockerfile: backend/Dockerfile
```

O Compose utiliza a raiz do projeto como contexto e o arquivo `backend/Dockerfile` como instrução de construção.

Isso permite que o Dockerfile acesse arquivos como:

```text
requirements.txt
run.py
guess/
repository/
```

### 11.2. Frontend

```yaml
frontend:
  build:
    context: ./frontend
    dockerfile: Dockerfile
    args:
      REACT_APP_BACKEND_URL: ""
```

O Compose utiliza o diretório `frontend/` como contexto.

O Dockerfile pode acessar arquivos como:

```text
package.json
package-lock.json
default.conf
src/
public/
```

O argumento `REACT_APP_BACKEND_URL` é transmitido durante a construção da imagem.

### 11.3. Documentação

```yaml
docs:
  build:
    context: .
    dockerfile: ./docs/Dockerfile
```

O Compose utiliza a raiz do projeto como contexto e o Dockerfile localizado em `docs/Dockerfile`.

Isso é necessário porque o Dockerfile copia arquivos localizados em diferentes diretórios do projeto:

```text
requirements.txt
docs/
guess/
repository/
```

### 11.4. Relação entre Compose e Dockerfiles

```mermaid
flowchart TD
    A["docker-compose.yml"]

    A --> B["Serviço database"]
    A --> C["Serviço backend"]
    A --> D["Serviço frontend"]
    A --> E["Serviço docs"]

    B --> F["Imagem postgres:16-alpine"]

    C --> G["backend/Dockerfile"]
    D --> H["frontend/Dockerfile"]
    E --> I["docs/Dockerfile"]

    G --> J["Imagem Backend"]
    H --> K["Imagem Frontend"]
    I --> L["Imagem Docs"]

    J --> M["Container backend"]
    K --> N["Container frontend"]
    L --> O["Container docs"]

    F --> P["Container database"]
```

O Compose não substitui os Dockerfiles.

Ele organiza a construção das imagens e a execução dos containers que compõem a aplicação.

O serviço `database` é uma exceção: utiliza diretamente a imagem oficial do PostgreSQL, sem Dockerfile personalizado.

---

# 12. Processo completo de construção e execução

O processo completo pode ser dividido em etapas.

## 12.1. Obtenção das imagens-base

Durante a construção, o Docker verifica se as imagens-base estão disponíveis localmente.

As imagens utilizadas nos Dockerfiles são:

```text
python:3.12-slim
node:18.17.0-alpine
nginx:1.28-alpine
```

O PostgreSQL também utiliza uma imagem-base, definida diretamente no Docker Compose:

```text
postgres:16-alpine
```

Se necessário, o Docker baixa essas imagens do registro.

## 12.2. Construção das imagens personalizadas

O Docker executa as instruções de cada Dockerfile.

No backend:

1. Obtém a imagem Python;
2. Configura as variáveis de ambiente;
3. Define o diretório de trabalho;
4. Copia o arquivo de dependências;
5. Instala as bibliotecas;
6. Copia os módulos da aplicação;
7. Define a porta interna;
8. Define o comando de inicialização.

No frontend:

1. Obtém a imagem Node.js;
2. Copia os arquivos de dependências;
3. Instala as dependências;
4. Copia o código-fonte;
5. Configura o argumento do backend;
6. Compila a aplicação React;
7. Inicia o estágio NGINX;
8. Limpa o diretório público;
9. Copia os arquivos compilados;
10. Copia a configuração personalizada do NGINX;
11. Define a porta e o comando de inicialização.

Na documentação:

1. Obtém a imagem Python;
2. Copia os arquivos de dependências;
3. Instala as dependências gerais e específicas da documentação;
4. Copia a configuração do MkDocs;
5. Copia os arquivos da documentação;
6. Copia os módulos Python necessários;
7. Executa `mkdocs build --clean`;
8. Inicia o estágio NGINX;
9. Limpa o diretório público;
10. Copia os arquivos gerados pelo MkDocs;
11. Copia a configuração personalizada do NGINX;
12. Define a porta e o comando de inicialização.

## 12.3. Criação dos containers

Depois da construção das imagens, o Docker Compose utiliza essas imagens para criar os containers.

Além dos três serviços construídos pelos Dockerfiles, o serviço `database` utiliza diretamente a imagem:

```text
postgres:16-alpine
```

Assim, os quatro serviços são preparados para execução.

## 12.4. Inicialização

O Docker Compose inicia os serviços respeitando as dependências declaradas.

O PostgreSQL precisa passar no healthcheck antes da inicialização do backend.

O backend precisa passar no healthcheck antes da inicialização do frontend.

A documentação é independente dessas dependências.

## 12.5. Disponibilização

Após a inicialização:

| Serviço | Endereço |
|---|---|
| Frontend | `http://localhost:8080` |
| Documentação | `http://localhost:8081` |
| Backend | Rede interna Docker, porta `5000` |
| PostgreSQL | Rede interna Docker, porta `5432` |

---

# 13. Principais comandos relacionados aos Dockerfiles

Os comandos abaixo devem ser executados a partir da raiz do projeto, salvo quando indicado.

### 13.1. Construir a imagem do backend

```bash
docker build -f backend/Dockerfile -t guessgame-backend:1.0 .
```

O parâmetro `-f` informa o caminho do Dockerfile.

O argumento `.` define a raiz do projeto como contexto de construção.

### 13.2. Construir a imagem do frontend

```bash
docker build -t guessgame-frontend:1.0 ./frontend
```

Nesse caso, o diretório `frontend/` é utilizado como contexto e o Dockerfile padrão desse diretório é utilizado.

### 13.3. Construir a imagem da documentação

```bash
docker build -f docs/Dockerfile -t guessgame-docs:1.0 .
```

A raiz do projeto é utilizada como contexto, permitindo acessar `requirements.txt`, `docs/`, `guess/` e `repository/`.

### 13.4. Construir todas as imagens pelo Docker Compose

```bash
docker compose build
```

Constrói as imagens dos serviços que possuem a propriedade `build`.

No projeto, isso inclui:

- `backend`;
- `frontend`;
- `docs`.

O PostgreSQL utiliza a imagem declarada diretamente no Compose.

### 13.5. Construir um serviço específico

```bash
docker compose build backend
```

```bash
docker compose build frontend
```

```bash
docker compose build docs
```

### 13.6. Construir novamente utilizando imagens-base atualizadas

```bash
docker compose build --pull
```

Solicita ao Docker que verifique e obtenha versões atualizadas das imagens-base utilizadas no build.

### 13.7. Construir e iniciar os serviços

```bash
docker compose up --build -d
```

Solicita a construção das imagens necessárias e inicia os serviços em segundo plano.

Para reconstruir e iniciar somente a documentação:

```bash
docker compose up --build -d docs
```

---

### 13.8. Arquivos .dockerignore

O arquivo `.dockerignore` define quais arquivos e diretórios devem ser excluídos do contexto enviado ao Docker durante o build. Ele ajuda a reduzir o tamanho do contexto, evitar cópias desnecessárias e impedir que arquivos locais ou credenciais sejam enviados para a construção das imagens.

Neste projeto existem dois arquivos com responsabilidades diferentes:

| Arquivo | Contexto de build | Responsabilidade |
|---|---|---|
| `.dockerignore` | Raiz do repositório (`context: .`) | Exclui `.env`, ambientes virtuais, caches Python, dependências locais e artefatos gerados. |
| `frontend/.dockerignore` | Diretório `frontend/` (`context: ./frontend`) | Exclui dependências e artefatos locais específicos do frontend. |

O `.dockerignore` da raiz não exclui o diretório `.git`, pois `docs/Dockerfile` copia o histórico Git para que o plugin de datas de revisão do MkDocs possa funcionar durante a construção da documentação. O arquivo `.env` é excluído; apenas `.env.example` permanece permitido como modelo de configuração.

Exemplo de padrões utilizados na raiz:

```dockerignore
.env
.env.*
!.env.example
.venv
**/.venv
**/__pycache__
**/*.py[cod]
**/node_modules
frontend/build
docs/site
```

O `.dockerignore` não substitui o `.gitignore`: o primeiro controla o que entra no contexto de build do Docker, enquanto o segundo controla quais arquivos o Git considera ignorados.

---

# 14. Considerações finais

Os Dockerfiles são fundamentais para padronizar a construção dos ambientes utilizados pelo Guess Game.

Cada componente possui um Dockerfile específico, permitindo que suas dependências e configurações sejam isoladas.

A estratégia adotada no projeto apresenta três abordagens:

- **Backend:** imagem Python com instalação das dependências e execução da API Flask;
- **Frontend:** construção React utilizando Node.js e disponibilização dos arquivos estáticos com NGINX;
- **Documentação:** geração do site com MkDocs e disponibilização dos arquivos estáticos com NGINX.

A utilização de imagens-base oficiais, instalação controlada de dependências, organização das instruções e aproveitamento do cache torna o processo de construção mais padronizado e reproduzível.

Além disso, os multi-stage builds do frontend e da documentação permitem separar as ferramentas utilizadas durante a construção dos componentes necessários para a execução.

Em conjunto com o Docker Compose, os Dockerfiles permitem construir e executar os diferentes componentes da aplicação de maneira integrada e organizada.

## 15. Referências oficiais

- [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)
- [Docker — Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)
- [Docker — Build context](https://docs.docker.com/build/concepts/context/)
- [Docker Compose — Build](https://docs.docker.com/reference/compose-file/build/)
- [Python Docker Official Image](https://hub.docker.com/_/python)
- [Node.js Docker Official Image](https://hub.docker.com/_/node)
- [NGINX Docker Official Image](https://hub.docker.com/_/nginx)
- [MkDocs Documentation](https://www.mkdocs.org/)
