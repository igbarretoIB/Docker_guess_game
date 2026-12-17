# Docker Compose — Orquestração dos serviços

!!! note "Escopo: Unidade I e documentação"
    Esta página descreve o arquivo `docker-compose.yml` da Unidade I. Ele
    continua utilizável como alternativa e para iniciar o serviço `docs`,
    mas não instala nem administra a aplicação Kubernetes da Unidade II.
    No k3d, use o [guia Kubernetes](../kubernetes/kubernetes.md): os objetos
    são instalados pelo Helm, o acesso usa port-forward e o armazenamento
    usa PVC. O volume do Compose e o PVC são independentes.

## 1. Introdução

O **Docker Compose** é uma ferramenta utilizada para definir, configurar e executar aplicações compostas por múltiplos containers Docker.

Em vez de executar cada container individualmente por meio de diversos comandos `docker run`, o Docker Compose permite centralizar as configurações em um único arquivo YAML, normalmente chamado `docker-compose.yml` ou `compose.yaml`.

Nesse arquivo são definidos os serviços, imagens, instruções de build, variáveis de ambiente, portas, volumes, redes, dependências e verificações de saúde.

No projeto **Guess Game**, o Docker Compose é responsável por orquestrar quatro serviços:

1. **database:** banco de dados PostgreSQL.
2. **backend:** API desenvolvida com Flask.
3. **frontend:** interface React disponibilizada pelo NGINX.
4. **docs:** documentação técnica construída com MkDocs e disponibilizada pelo NGINX.

Cada serviço possui uma responsabilidade específica, mas os serviços da aplicação podem se comunicar por meio das redes Docker configuradas.

## 2. Arquitetura dos serviços

A aplicação é organizada em quatro serviços independentes.

| Serviço | Tecnologia | Responsabilidade |
|---|---|---|
| `database` | PostgreSQL 16 | Armazenamento persistente dos dados |
| `backend` | Python + Flask | API, regras de negócio e comunicação com o banco |
| `frontend` | React + NGINX | Interface gráfica e encaminhamento de requisições |
| `docs` | MkDocs + NGINX | Construção e publicação da documentação |

### 2.1. Fluxo geral da aplicação

```mermaid
flowchart TB
    USER["Usuário / Navegador"]

    subgraph DOCKER["Ambiente Docker Compose"]
        FRONT["frontend<br/>React + NGINX<br/>Porta 80"]
        BACK["backend<br/>Flask API<br/>Porta 5000"]
        DB[("database<br/>PostgreSQL 16<br/>Porta 5432")]
        DOCS["docs<br/>MkDocs + NGINX<br/>Porta 80"]
    end

    USER -->|"localhost:8080"| FRONT
    USER -->|"localhost:8081"| DOCS
    FRONT -->|"Requisições / API"| BACK
    BACK -->|"Conexão PostgreSQL"| DB
```

O navegador acessa a interface pela porta `8080` e a documentação pela porta `8081`.

O frontend encaminha as requisições destinadas à API conforme a configuração do NGINX. O backend, por sua vez, conecta-se ao PostgreSQL utilizando o nome do serviço `database` como endereço de rede.

O serviço `docs` possui seu próprio processo de construção e publicação e não depende dos serviços da aplicação para iniciar.

### 2.2. Endereços de acesso

| Recurso | Endereço |
|---|---|
| Interface do Guess Game | `http://localhost:8080` |
| Documentação | `http://localhost:8081` |
| API Flask dentro da rede Docker | `http://backend:5000` |
| PostgreSQL dentro da rede Docker | `database:5432` |

Os endereços `backend:5000` e `database:5432` são endereços internos da infraestrutura Docker. Eles não representam portas publicadas diretamente no computador host.

## 3. Estrutura do arquivo docker-compose.yml

O arquivo Compose organiza as configurações em seções principais:

```yaml
services:
  database:
    # Configuração do PostgreSQL

  backend:
    # Configuração da API Flask

  frontend:
    # Configuração do React + NGINX

  docs:
    # Configuração da documentação

volumes:
  postgres_data:

networks:
  guessgame-network:
    driver: bridge
```

As principais seções são:

| Seção | Finalidade |
|---|---|
| `services` | Declara os serviços e seus containers |
| `build` | Configura a construção de imagens |
| `image` | Define uma imagem Docker existente |
| `environment` | Configura variáveis de ambiente |
| `ports` | Publica portas do container no host |
| `expose` | Documenta portas disponibilizadas internamente |
| `depends_on` | Define dependências entre serviços |
| `healthcheck` | Verifica a saúde de um container |
| `volumes` | Define armazenamento persistente |
| `networks` | Configura a comunicação entre containers |
| `restart` | Define a política de reinicialização |

## 4. Serviço database — PostgreSQL

O serviço `database` é responsável pelo armazenamento persistente das informações utilizadas pela aplicação.

Sua configuração utiliza a imagem oficial do PostgreSQL, versão 16, baseada no Alpine Linux.

### 4.1. Configuração do serviço

```yaml
database:
  image: ${POSTGRES_IMAGE:-postgres:16-alpine}

  container_name: guessgame-database

  restart: unless-stopped

  environment:
    POSTGRES_DB: ${POSTGRES_DB:-guessgame}
    POSTGRES_USER: ${POSTGRES_USER:-guessuser}
    POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-guesspassword}

  volumes:
    - postgres_data:/var/lib/postgresql/data

  healthcheck:
    test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
    interval: 10s
    timeout: 5s
    retries: 5
    start_period: 10s

  networks:
    - guessgame-network
```

### 4.2. Imagem Docker

```yaml
image: ${POSTGRES_IMAGE:-postgres:16-alpine}
```

A propriedade `image` determina a imagem utilizada para criar o container.

Nesse caso:

- `postgres`: imagem oficial do PostgreSQL.
- `16`: versão principal do banco de dados.
- `alpine`: variante baseada no Alpine Linux, geralmente menor que imagens convencionais.

Como a propriedade `image` já informa uma imagem disponível, não é necessário construir uma imagem personalizada para esse serviço.

### 4.3. Nome do container

```yaml
container_name: guessgame-database
```

Define um nome fixo para o container.

Isso facilita a identificação do serviço em comandos como:

```bash
docker ps
docker logs guessgame-database
docker inspect guessgame-database
```

O nome do container é diferente do nome do serviço. Para a resolução DNS entre containers na rede Compose, utiliza-se normalmente o nome do serviço, neste caso `database`.

### 4.4. Política de reinicialização

```yaml
restart: unless-stopped
```

Define que o Docker deve reiniciar automaticamente o container quando ele parar inesperadamente ou quando o Docker for reiniciado.

A exceção ocorre quando o container é interrompido manualmente pelo usuário.

A política também não reinicia um container apenas porque seu healthcheck passou a retornar `unhealthy`. Se o processo principal continua ativo, mas a verificação falha, o estado de saúde muda sem que a política `restart` provoque uma reinicialização. Para validar a política, simule a saída inesperada do processo principal, e não uma parada manual com `docker stop` ou `docker compose kill`.

### 4.5. Variáveis de ambiente

```yaml
environment:
  POSTGRES_DB: guessgame
  POSTGRES_USER: guessuser
  POSTGRES_PASSWORD: guesspassword
```

As variáveis configuram a inicialização do PostgreSQL.

| Variável | Função | Valor configurado |
|---|---|---|
| `POSTGRES_DB` | Nome do banco inicial | `guessgame` |
| `POSTGRES_USER` | Usuário inicial | `guessuser` |
| `POSTGRES_PASSWORD` | Senha inicial | `guesspassword` |

Na primeira inicialização com um diretório de dados vazio, a imagem oficial utiliza essas variáveis para inicializar o banco de dados.

**Atenção:** as credenciais estão declaradas diretamente no arquivo Compose. Para ambientes de produção, recomenda-se utilizar secrets ou variáveis externas, evitando manter senhas diretamente no arquivo versionado.

### 4.6. Volume persistente

```yaml
volumes:
  - postgres_data:/var/lib/postgresql/data
```

Essa configuração associa um volume Docker ao diretório utilizado pelo PostgreSQL para armazenar seus dados.

| Elemento | Significado |
|---|---|
| `postgres_data` | Nome do volume Docker |
| `/var/lib/postgresql/data` | Diretório de dados dentro do container |

O volume permite preservar os dados mesmo quando o container é removido e criado novamente.

Sem essa persistência, os dados armazenados exclusivamente no sistema de arquivos do container poderiam ser perdidos durante sua remoção.

A declaração do volume é complementada pela seção global:

```yaml
volumes:
  postgres_data:
```

### 4.7. Healthcheck do PostgreSQL

```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U guessuser -d guessgame"]
  interval: 10s
  timeout: 5s
  retries: 5
```

O `healthcheck` verifica se o PostgreSQL está disponível para receber conexões.

O comando utilizado é:

```bash
pg_isready -U guessuser -d guessgame
```

O `pg_isready` é uma ferramenta disponibilizada pelo PostgreSQL para verificar a disponibilidade do servidor.

Parâmetros:

| Parâmetro | Função |
|---|---|
| `test` | Comando executado na verificação |
| `CMD-SHELL` | Executa o comando por meio de um shell |
| `interval: 10s` | Intervalo entre verificações |
| `timeout: 5s` | Tempo máximo permitido para cada verificação |
| `retries: 5` | Tentativas malsucedidas antes de marcar o serviço como não saudável |

O Docker registra o estado de saúde do container como `starting`, `healthy` ou `unhealthy`, conforme o resultado das verificações.

### 4.8. Rede do serviço

```yaml
networks:
  - guessgame-network
```

Conecta o PostgreSQL à rede interna personalizada do projeto.

Isso permite que outros containers conectados à mesma rede acessem o banco utilizando o endereço:

```text
database:5432
```

## 5. Serviço backend — Flask

O serviço `backend` executa a API desenvolvida com Flask.

Sua responsabilidade é implementar as regras de negócio, disponibilizar os endpoints HTTP e realizar a comunicação com o banco PostgreSQL.

### 5.1. Configuração do serviço

```yaml
backend:
  image: ${BACKEND_IMAGE:-guessgame-backend}:${BACKEND_TAG:-1.0.0}

  build:
    context: .
    dockerfile: backend/Dockerfile

  restart: unless-stopped

  environment:
    FLASK_DB_TYPE: postgres
    FLASK_DB_NAME: ${POSTGRES_DB:-guessgame}
    FLASK_DB_USER: ${POSTGRES_USER:-guessuser}
    FLASK_DB_PASSWORD: ${POSTGRES_PASSWORD:-guesspassword}
    FLASK_DB_HOST: database

  depends_on:
    database:
      condition: service_healthy

  expose:
    - "5000"

  healthcheck:
    test:
      - CMD
      - python
      - -c
      - "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')"
    interval: 10s
    timeout: 5s
    retries: 5
    start_period: 20s

  networks:
    - guessgame-network
```

### 5.2. Construção da imagem

```yaml
build:
  context: .
  dockerfile: backend/Dockerfile
```

Diferentemente do PostgreSQL, o backend utiliza uma imagem construída a partir dos arquivos do próprio projeto.

A propriedade `build` configura o processo de construção da imagem.

**Contexto de build:**

```yaml
context: .
```

O ponto representa o diretório atual do projeto, que é utilizado como contexto de construção.

Isso permite que o Docker acesse os arquivos necessários para montar a imagem do backend.

**Dockerfile:**

```yaml
dockerfile: backend/Dockerfile
```

Indica que o Dockerfile está localizado em:

```text
backend/
└── Dockerfile
```

O caminho do Dockerfile é relativo ao contexto de construção.

### 5.3. Variáveis de ambiente

```yaml
environment:
  FLASK_DB_TYPE: postgres
  FLASK_DB_NAME: guessgame
  FLASK_DB_USER: guessuser
  FLASK_DB_PASSWORD: guesspassword
  FLASK_DB_HOST: database
```

Essas variáveis fornecem ao backend as informações necessárias para estabelecer a conexão com o PostgreSQL.

| Variável | Finalidade |
|---|---|
| `FLASK_DB_TYPE` | Identifica o tipo de banco utilizado |
| `FLASK_DB_NAME` | Define o banco de dados |
| `FLASK_DB_USER` | Define o usuário de conexão |
| `FLASK_DB_PASSWORD` | Define a senha de conexão |
| `FLASK_DB_HOST` | Define o endereço do banco |

A variável mais importante para a comunicação entre containers é:

```yaml
FLASK_DB_HOST: database
```

O valor `database` corresponde ao nome do serviço PostgreSQL definido no Compose.

O Docker utiliza seu DNS interno para resolver esse nome e encontrar o endereço IP do container.

Não se deve utilizar `localhost` para essa conexão, pois dentro do container do backend o endereço `localhost` representa o próprio container, e não o PostgreSQL.

### 5.4. Dependência do banco de dados

```yaml
depends_on:
  database:
    condition: service_healthy
```

O backend depende do serviço `database`.

A condição:

```yaml
condition: service_healthy
```

determina que o Compose deve aguardar o PostgreSQL apresentar estado `healthy` antes de iniciar o backend.

Isso é importante porque a simples criação ou inicialização do container PostgreSQL não significa necessariamente que o banco já esteja pronto para receber conexões.

O healthcheck do PostgreSQL é utilizado como referência para essa condição.

### 5.5. Exposição da porta

```yaml
expose:
  - "5000"
```

A API Flask disponibiliza internamente a porta TCP `5000`.

A propriedade `expose` documenta a porta interna utilizada pelo serviço e permite que outros containers conectados à mesma rede acessem o backend.

Por exemplo:

```text
http://backend:5000
```

**Diferença entre `expose` e `ports`:**

- `expose`: informa a porta interna do serviço, sem publicá-la diretamente no host.
- `ports`: estabelece o mapeamento entre uma porta do host e uma porta do container.

Neste projeto, o backend utiliza `expose`, e não possui um mapeamento `ports` no Compose apresentado.

### 5.6. Healthcheck do backend

```yaml
healthcheck:
  test:
    - CMD
    - python
    - -c
    - "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')"
  interval: 10s
  timeout: 5s
  retries: 5
  start_period: 20s
```

A verificação utiliza o próprio interpretador Python para realizar uma requisição HTTP ao endpoint `/health`.

O comando executado equivale a:

```python
import urllib.request

urllib.request.urlopen("http://127.0.0.1:5000/health")
```

Se a requisição falhar, o comando retorna um erro e a verificação é considerada malsucedida.

O endpoint `/health` precisa existir e responder corretamente para que o container seja considerado saudável.

Parâmetros:

| Parâmetro | Função |
|---|---|
| `CMD` | Executa o comando diretamente |
| `python` | Utiliza o interpretador Python |
| `-c` | Executa uma instrução Python passada como texto |
| `interval: 10s` | Intervalo entre verificações |
| `timeout: 5s` | Tempo máximo de cada verificação |
| `retries: 5` | Tentativas malsucedidas permitidas |
| `start_period: 20s` | Período inicial de tolerância para a inicialização |

O `start_period` permite que a aplicação tenha tempo para inicializar antes que as falhas das primeiras verificações sejam contabilizadas normalmente.

### 5.7. Rede do backend

```yaml
networks:
  - guessgame-network
```

O backend está conectado à mesma rede personalizada do PostgreSQL.

Isso permite estabelecer a comunicação interna:

```text
backend → database:5432
```

### 5.8. Escalabilidade do backend

O serviço `backend` não declara `container_name`. Essa ausência é intencional: nomes fixos de container impedem que o Compose crie várias instâncias do mesmo serviço.

É possível iniciar três réplicas com:

```powershell
docker compose up -d --scale backend=3
```

As réplicas utilizam a mesma imagem, as mesmas variáveis de ambiente e o mesmo serviço PostgreSQL. O NGINX localiza as instâncias pelo nome DNS `backend`, conforme a configuração do upstream em `frontend/default.conf`.

## 6. Serviço frontend — React + NGINX

O serviço `frontend` disponibiliza a interface gráfica da aplicação.

A interface é desenvolvida com React e servida por um servidor NGINX dentro do container.

O NGINX também participa do encaminhamento das requisições destinadas à API, conforme as configurações do frontend e do arquivo de configuração do próprio NGINX.

### 6.1. Configuração do serviço

```yaml
frontend:
  image: ${FRONTEND_IMAGE:-guessgame-frontend}:${FRONTEND_TAG:-1.0.0}

  build:
    context: ./frontend
    dockerfile: Dockerfile
    args:
      REACT_APP_BACKEND_URL: ""

  container_name: guessgame-frontend

  restart: unless-stopped

  ports:
    - "${FRONTEND_PORT:-8080}:80"

  depends_on:
    backend:
      condition: service_healthy

  healthcheck:
    test: ["CMD-SHELL", "wget -q -O /dev/null http://127.0.0.1/ || exit 1"]
    interval: 10s
    timeout: 5s
    retries: 5
    start_period: 10s

  networks:
    - guessgame-network
```

### 6.2. Construção da imagem

```yaml
build:
  context: ./frontend
  dockerfile: Dockerfile
```

O contexto de construção é o diretório:

```text
frontend/
```

Diferentemente do backend, que utiliza a raiz do projeto como contexto, o frontend utiliza seu próprio diretório.

Isso permite ao Docker acessar os arquivos necessários para construir a interface, como:

- `Dockerfile`;
- `package.json`;
- `package-lock.json`;
- arquivos-fonte do React;
- configurações do NGINX.

O Dockerfile utilizado está localizado em:

```text
frontend/Dockerfile
```

### 6.3. Argumentos de construção

```yaml
args:
  REACT_APP_BACKEND_URL: ""
```

A propriedade `args` define argumentos enviados ao Dockerfile durante a construção da imagem.

Neste projeto, é definido:

```yaml
REACT_APP_BACKEND_URL: ""
```

O valor vazio pressupõe que o frontend utilizará o encaminhamento configurado no NGINX para acessar a API.

Essa configuração depende de como o frontend constrói suas URLs e de como o NGINX está configurado para encaminhar as requisições.

É importante diferenciar `args` de `environment`:

- `args`: valores disponíveis durante a construção da imagem.
- `environment`: variáveis disponibilizadas ao container durante sua execução.

### 6.4. Publicação da porta

```yaml
ports:
  - "8080:80"
```

A propriedade `ports` publica uma porta do container no computador host.

Sua sintaxe é:

```text
PORTA_HOST:PORTA_CONTAINER
```

Neste caso:

| Porta | Significado |
|---|---|
| `8080` | Porta disponível no computador host |
| `80` | Porta utilizada pelo NGINX dentro do container |

O acesso à interface pode ser realizado pelo navegador:

```text
http://localhost:8080
```

### 6.5. Dependência do backend

```yaml
depends_on:
  backend:
    condition: service_healthy
```

O frontend depende do backend.

A condição `service_healthy` determina que o Compose aguarde o backend apresentar estado saudável antes de iniciar o frontend.

O healthcheck do backend utiliza o endpoint:

```text
http://127.0.0.1:5000/health
```

Dessa forma, o Compose utiliza a verificação de saúde do backend para controlar a ordem de inicialização.

### 6.6. Healthcheck do frontend

```yaml
healthcheck:
  test: ["CMD-SHELL", "wget -q -O /dev/null http://127.0.0.1/ || exit 1"]
  interval: 10s
  timeout: 5s
  retries: 5
```

A verificação utiliza o comando `wget` para realizar uma requisição HTTP local ao NGINX.

```bash
wget -q -O /dev/null http://127.0.0.1/ || exit 1
```

Significado dos parâmetros:

| Elemento | Função |
|---|---|
| `CMD-SHELL` | Executa o comando por meio de um shell |
| `wget` | Realiza a requisição HTTP |
| `-q` | Executa em modo silencioso |
| `-O /dev/null` | Descarta o conteúdo da resposta |
| `http://127.0.0.1/` | Endereço local do NGINX |
| `\|\| exit 1` | Retorna erro caso a requisição falhe |

O objetivo é verificar se o servidor NGINX está respondendo dentro do container.

### 6.7. Rede do frontend

```yaml
networks:
  - guessgame-network
```

O frontend também está conectado à rede personalizada.

Isso permite a comunicação interna com o backend:

```text
frontend → backend:5000
```

O encaminhamento efetivo das requisições depende das regras configuradas no NGINX.

## 7. Serviço docs — MkDocs + NGINX

O serviço `docs` é responsável por construir e disponibilizar a documentação técnica do projeto.

Ele utiliza um Dockerfile próprio, localizado em:

```text
docs/Dockerfile
```

A construção da documentação é realizada com MkDocs em uma etapa de build. Em seguida, os arquivos HTML gerados são disponibilizados por um servidor NGINX.

Esse processo utiliza uma construção multi-stage, separando o ambiente necessário para gerar a documentação do ambiente utilizado para servi-la.

### 7.1. Configuração do serviço

```yaml
docs:
  image: ${DOCS_IMAGE:-guessgame-docs}:${DOCS_TAG:-1.0.0}

  build:
    context: .
    dockerfile: ./docs/Dockerfile

  container_name: guessgame-docs

  restart: unless-stopped

  ports:
    - "${DOCS_PORT:-8081}:80"

  healthcheck:
    test: ["CMD-SHELL", "wget -q -O /dev/null http://127.0.0.1/ || exit 1"]
    interval: 30s
    timeout: 5s
    retries: 3
    start_period: 10s
```

### 7.2. Contexto de construção

```yaml
build:
  context: .
  dockerfile: ./docs/Dockerfile
```

O contexto de build é a raiz do projeto:

```yaml
context: .
```

Isso é necessário porque o Dockerfile da documentação precisa acessar arquivos e diretórios que estão fora da pasta `docs`.

Entre eles estão os arquivos de dependências e os diretórios utilizados para construir a documentação.

O Dockerfile está localizado em:

```text
docs/Dockerfile
```

A configuração do Compose utiliza:

```yaml
dockerfile: ./docs/Dockerfile
```

O caminho é interpretado em relação ao contexto de construção.

### 7.3. Construção multi-stage

O Dockerfile da documentação utiliza duas etapas principais:

1. `docs-builder`: ambiente Python utilizado para instalar as dependências e executar o MkDocs.
2. `docs-server`: ambiente NGINX utilizado para disponibilizar os arquivos estáticos gerados.

O fluxo é:

```mermaid
flowchart TD
    A["Docker Compose"] --> B["docs/Dockerfile"]
    B --> C["Estágio 1: docs-builder"]
    C --> D["Imagem Python"]
    D --> E["Instalação das dependências"]
    E --> F["Execução do mkdocs build"]
    F --> G["Geração do diretório site/"]
    G --> H["Estágio 2: docs-server"]
    H --> I["Imagem NGINX"]
    I --> J["Cópia dos arquivos site/"]
    J --> K["Configuração do NGINX"]
    K --> L["Documentação publicada"]
```

O estágio de construção utiliza Python e MkDocs para processar os arquivos Markdown, aplicar o tema, executar os plugins e gerar os arquivos HTML, CSS e JavaScript.

O estágio final utiliza NGINX para servir o resultado da construção.

A vantagem dessa estratégia é que o container final não precisa manter todo o ambiente Python e as dependências de construção do MkDocs.

### 7.4. Nome do container

```yaml
container_name: guessgame-docs
```

Define o nome fixo do container responsável pela documentação.

Isso facilita a consulta de informações e logs:

```bash
docker ps
docker logs guessgame-docs
docker inspect guessgame-docs
```

### 7.5. Política de reinicialização

```yaml
restart: unless-stopped
```

Define que o container deve ser reiniciado automaticamente quando necessário, exceto quando for interrompido manualmente.

### 7.6. Publicação da documentação

```yaml
ports:
  - "8081:80"
```

O NGINX utiliza a porta interna `80`, enquanto o computador host disponibiliza a porta `8081`.

O endereço de acesso é:

```text
http://localhost:8081
```

A documentação é disponibilizada como conteúdo estático gerado pelo MkDocs.

Isso significa que o MkDocs é executado durante a construção da imagem, e não a cada acesso de um usuário à documentação.

### 7.7. Rede e dependências

Diferentemente dos serviços `database`, `backend` e `frontend`, o serviço `docs` não declara `networks`, `depends_on` ou `expose`.

O serviço possui, porém, um `healthcheck`, que consulta a página raiz do NGINX a cada 30 segundos. Como não declara uma rede personalizada, o Compose o conecta à rede padrão do projeto.

A documentação pode ser construída e executada independentemente do PostgreSQL, da API Flask e da interface React.

## 8. Volumes persistentes

A seção `volumes` declara os volumes gerenciados pelo Docker utilizados pelos serviços.

No projeto, existe um volume nomeado:

```yaml
volumes:
  postgres_data:
```

Esse volume é utilizado pelo PostgreSQL:

```yaml
database:
  volumes:
    - postgres_data:/var/lib/postgresql/data
```

### 8.1. Como funciona a persistência

O volume permite que os dados armazenados pelo PostgreSQL sobrevivam à remoção e recriação do container.

Por exemplo:

```text
Container database
        |
        v
/var/lib/postgresql/data
        |
        v
Volume postgres_data
        |
        v
Dados persistentes
```

O volume é gerenciado pelo Docker e utiliza o driver local padrão, pois não foi especificado outro driver.

### 8.2. Diferença entre volume e sistema de arquivos do container

| Característica | Sistema de arquivos do container | Volume Docker |
|---|---|---|
| Persistência após remoção do container | Não é garantida | Sim |
| Gerenciamento | Docker/container | Docker |
| Uso no projeto | Arquivos do serviço | Dados do PostgreSQL |
| Recriação do container | Pode perder dados locais | Preserva os dados do volume |

**Atenção:** o comando `docker compose down` normalmente preserva os volumes nomeados. Já `docker compose down -v` remove também os volumes declarados pelo projeto, podendo apagar os dados persistidos do banco.

## 9. Redes Docker

A seção `networks` define as redes utilizadas para comunicação entre os serviços.

No projeto, existe uma rede personalizada:

```yaml
networks:
  guessgame-network:
    driver: bridge
```

### 9.1. Driver bridge

O driver `bridge` cria uma rede virtual que permite a comunicação entre containers conectados a ela.

Os serviços conectados podem utilizar os nomes dos serviços como endereços DNS.

Por exemplo:

```text
backend → database:5432
frontend → backend:5000
```

### 9.2. Serviços conectados à rede

Os serviços que declaram explicitamente a rede personalizada são:

```yaml
database:
  networks:
    - guessgame-network

backend:
  networks:
    - guessgame-network

frontend:
  networks:
    - guessgame-network
```

O serviço `docs` não declara essa rede e utiliza a rede padrão do Compose.

### 9.3. Comunicação interna e acesso externo

É importante diferenciar comunicação interna de publicação de portas.

A comunicação interna ocorre entre containers conectados à mesma rede.

Já a publicação de portas permite que aplicações externas ao ambiente Docker, como um navegador no computador host, acessem serviços dentro dos containers.

Neste projeto:

| Serviço | Comunicação interna | Publicação no host |
|---|---|---|
| `database` | `database:5432` | Não configurada |
| `backend` | `backend:5000` | Não configurada |
| `frontend` | Porta interna 80 | `8080:80` |
| `docs` | Porta interna 80 | `8081:80` |

## 10. Dependências e ordem de inicialização

O Docker Compose permite estabelecer dependências entre serviços por meio de `depends_on`.

No projeto, existem duas dependências explícitas:

```mermaid
flowchart TD
    DB["database"]
    BACK["backend"]
    FRONT["frontend"]
    DOCS["docs"]

    DB -->|"service_healthy"| BACK
    BACK -->|"service_healthy"| FRONT
    DOCS -.->|"Independente"| DOCS
```

A sequência esperada é:

1. O PostgreSQL é iniciado.
2. O healthcheck verifica se o PostgreSQL está disponível.
3. O backend é iniciado após o banco atingir estado `healthy`.
4. O healthcheck verifica o endpoint `/health` do backend.
5. O frontend é iniciado após o backend atingir estado `healthy`.
6. A documentação é construída e executada independentemente desses serviços.

**Importante:** `depends_on` controla a ordem de inicialização, mas não substitui o tratamento de falhas de conexão dentro da aplicação. Um serviço pode ficar indisponível posteriormente, mesmo depois de ter sido considerado saudável.

## 11. Portas utilizadas no projeto

O Compose utiliza dois mapeamentos de portas publicados no host:

```yaml
frontend:
  ports:
    - "8080:80"

docs:
  ports:
    - "8081:80"
```

A API Flask e o PostgreSQL não possuem portas publicadas diretamente no host no arquivo apresentado.

| Serviço | Porta interna | Porta no host | Acesso |
|---|---:|---:|---|
| PostgreSQL | 5432 | — | Interno |
| Flask | 5000 | — | Interno |
| Frontend NGINX | 80 | 8080 | `localhost:8080` |
| Docs NGINX | 80 | 8081 | `localhost:8081` |

A porta interna é a porta em que o processo escuta dentro do container. A porta do host é aquela utilizada para acessar o serviço externamente ao ambiente Docker.

## 12. Comandos Docker Compose

Os comandos abaixo devem ser executados no diretório raiz do projeto, onde está localizado o arquivo `docker-compose.yml`.

### 12.1. Verificar a configuração

```bash
docker compose config
```

Valida e apresenta a configuração final interpretada pelo Docker Compose.

É útil para identificar erros de sintaxe, problemas de configuração e inconsistências no arquivo YAML.

### 12.2. Construir as imagens

```bash
docker compose build
```

Constrói as imagens dos serviços que possuem configuração `build`.

No projeto, isso inclui:

- `backend`;
- `frontend`;
- `docs`.

O PostgreSQL utiliza a imagem definida por `POSTGRES_IMAGE`, cujo valor padrão é `postgres:16-alpine`. A referência é declarada diretamente na propriedade `image` do serviço.

Para construir apenas um serviço:

```bash
docker compose build backend
docker compose build frontend
docker compose build docs
```

### 12.3. Iniciar todos os serviços

```bash
docker compose up -d
```

Cria e inicia os containers definidos no arquivo Compose.

O parâmetro `-d` executa os containers em segundo plano, liberando o terminal.

### 12.4. Construir e iniciar os serviços

```bash
docker compose up --build -d
```

Combina a construção das imagens com a inicialização dos serviços.

É útil quando houve alterações nos arquivos utilizados para construir as imagens.

Para atualizar apenas a documentação:

```bash
docker compose up --build -d docs
```

### 12.5. Iniciar um serviço específico

```bash
docker compose up -d database
docker compose up -d backend
docker compose up -d frontend
docker compose up -d docs
```

O Compose também considera as dependências declaradas quando inicia um serviço.

### 12.6. Listar os containers

```bash
docker compose ps
```

Apresenta os serviços e seus respectivos containers, incluindo informações de estado e portas.

Para consultar apenas a documentação:

```bash
docker compose ps docs
```

### 12.7. Consultar logs

```bash
docker compose logs
```

Apresenta os logs dos serviços.

Para acompanhar os logs em tempo real:

```bash
docker compose logs -f
```

Para consultar um serviço específico:

```bash
docker compose logs -f database
docker compose logs -f backend
docker compose logs -f frontend
docker compose logs -f docs
```

### 12.8. Reiniciar serviços

```bash
docker compose restart
```

Reinicia os serviços em execução.

Para reiniciar apenas um serviço:

```bash
docker compose restart backend
docker compose restart frontend
docker compose restart docs
```

### 12.9. Parar os serviços

```bash
docker compose stop
```

Interrompe os containers sem removê-los.

Para parar apenas um serviço:

```bash
docker compose stop docs
```

### 12.10. Remover os containers

```bash
docker compose down
```

Interrompe e remove os containers e as redes criadas pelo projeto Compose.

Os volumes nomeados são preservados por padrão.

Para remover também os volumes:

```bash
docker compose down -v
```

**Atenção:** esse comando pode remover o volume `postgres_data` e, consequentemente, os dados persistidos do PostgreSQL.

## 13. Atualização e reconstrução dos serviços

Quando os arquivos de um serviço são alterados, pode ser necessário reconstruir sua imagem.

Por exemplo, depois de modificar arquivos do backend:

```bash
docker compose build backend
docker compose up -d backend
```

Depois de modificar arquivos do frontend:

```bash
docker compose build frontend
docker compose up -d frontend
```

Depois de modificar a documentação:

```bash
docker compose build docs
docker compose up -d docs
```

Ou, em um único comando:

```bash
docker compose up --build -d docs
```

A reconstrução da documentação executa novamente o processo de build do MkDocs e gera uma nova imagem com os arquivos atualizados.

### 13.1. Atualização por tags de imagem

O Compose define imagens versionadas para backend, frontend e documentação por meio das variáveis do arquivo `.env`:

```dotenv
BACKEND_IMAGE=guessgame-backend
BACKEND_TAG=1.0.0
FRONTEND_IMAGE=guessgame-frontend
FRONTEND_TAG=1.0.0
DOCS_IMAGE=guessgame-docs
DOCS_TAG=1.0.0
POSTGRES_IMAGE=postgres:16-alpine
```

Como os três serviços da aplicação possuem `build` e `image`, é possível alterar a tag, construir apenas o componente desejado e recriá-lo:

```powershell
# Exemplo: atualizar somente o backend para a tag 1.0.1.
# Primeiro altere BACKEND_TAG=1.0.1 no arquivo .env.
docker compose build backend
docker compose up -d --no-deps --scale backend=3 backend
```

Para atualizar o frontend ou a documentação, altere respectivamente `FRONTEND_TAG` ou `DOCS_TAG` e execute o build e o `up` somente daquele serviço.

O PostgreSQL utiliza uma imagem externa definida por `POSTGRES_IMAGE`; sua atualização requer consultar a compatibilidade da versão e realizar backup. Uma atualização de versão principal pode exigir migração dos dados.

## 14. Diagnóstico de problemas

### 14.1. Verificar o estado dos serviços

```bash
docker compose ps
```

Verifique se os containers estão em execução e se os healthchecks estão indicando o estado esperado.

### 14.2. Verificar os logs do PostgreSQL

```bash
docker compose logs database
```

Utilize esse comando para investigar falhas de inicialização, problemas de autenticação e indisponibilidade do banco.

### 14.3. Verificar os logs do backend

```bash
docker compose logs backend
```

Ajuda a identificar erros da aplicação Flask, problemas de conexão com o banco e falhas no endpoint `/health`.

### 14.4. Verificar os logs do frontend

```bash
docker compose logs frontend
```

Permite investigar problemas de inicialização do NGINX e publicação da interface.

### 14.5. Verificar os logs da documentação

```bash
docker compose logs docs
```

Ajuda a identificar problemas relacionados à inicialização do NGINX que disponibiliza a documentação.

Falhas durante a construção do MkDocs devem ser investigadas durante o build da imagem:

```bash
docker compose build docs
```

### 14.6. Reconstruir a documentação

Se os arquivos Markdown, configurações, plugins ou dependências da documentação forem alterados, execute:

```bash
docker compose up --build -d docs
```

Depois, consulte:

```bash
docker compose ps docs
docker compose logs -f docs
```

Acesse:

```text
http://localhost:8081
```

## 15. Boas práticas e segurança

Algumas práticas importantes para manter a infraestrutura organizada e segura:

- Evitar armazenar senhas diretamente no arquivo Compose em ambientes de produção.
- Utilizar variáveis externas ou secrets para credenciais.
- Manter imagens Docker e dependências atualizadas.
- Utilizar healthchecks para verificar a disponibilidade dos serviços.
- Utilizar volumes para preservar dados importantes.
- Evitar publicar portas internas que não precisam ser acessadas diretamente pelo host.
- Reconstruir as imagens após alterações nos arquivos utilizados durante o build.
- Consultar os logs para identificar falhas de inicialização e execução.
- Manter os serviços organizados por responsabilidade.

## 16. Referências oficiais

- [Docker Compose — Documentação oficial](https://docs.docker.com/compose/)
- [Docker Compose — Services](https://docs.docker.com/reference/compose-file/services/)
- [Docker Compose — Build](https://docs.docker.com/reference/compose-file/build/)
- [Docker Compose — Networks](https://docs.docker.com/reference/compose-file/networks/)
- [Docker Compose — Volumes](https://docs.docker.com/reference/compose-file/volumes/)
- [Docker — Healthchecks](https://docs.docker.com/reference/dockerfile/#healthcheck)
- [PostgreSQL — Documentação oficial](https://www.postgresql.org/docs/)
- [MkDocs — Documentação oficial](https://www.mkdocs.org/)
- [NGINX — Documentação oficial](https://nginx.org/en/docs/)

## 17. Testes de validação realizados

A infraestrutura foi iniciada com o Docker Compose e validada por meio de verificações de saúde, escalabilidade, encaminhamento HTTP, reinicialização de processo e persistência do banco.

### 18.1. Estado dos serviços e escala

O comando abaixo permite conferir o estado dos serviços e das replicas do backend:

```powershell
docker compose ps
docker compose ps backend
```

Na validação, os serviços ficaram saudáveis e o backend foi executado com tres replicas:

```powershell
docker compose up -d --scale backend=3
```

### 18.2. API e balanceamento NGINX

A API foi consultada pela porta publicada pelo frontend/NGINX, sem acessar diretamente os containers Flask:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

Foram realizadas 30 requisições ao endpoint `/health`, sem falhas. A inspecao dos logs de acesso do NGINX identificou os endereços IP das tres replicas como destinos do upstream `flask_backend`, confirmando o encaminhamento e a distribuicao entre instâncias.

Para inspecionar a configuracao efetiva do NGINX:

```powershell
docker compose exec frontend nginx -T
```

### 18.3. Reinicializacao automatica do backend

A politica `restart: unless-stopped` foi validada encerrando o processo principal de uma replica em ambiente de teste. A replica voltou a executar, ficou saudavel e o contador de reinicializações foi observado em `RestartCount=1`.

O contador pode ser consultado com:

```powershell
$backendId = (docker compose ps -q backend | Select-Object -First 1).Trim()
docker inspect $backendId --format 'Status={{.State.Status}} | Restart={{.HostConfig.RestartPolicy.Name}} | RestartCount={{.RestartCount}}'
```

A politica reinicia o container quando o processo principal termina. Ela não reinicia automaticamente um processo que continua ativo, mesmo que o healthcheck reporte `unhealthy`.

### 18.4. Persistencia do PostgreSQL

A persistência foi verificada consultando a quantidade de partidas antes e depois de reiniciar somente o servico PostgreSQL:

```powershell
docker compose exec database psql -U guessuser -d guessgame -c "SELECT COUNT(*) AS total_partidas FROM game;"
docker compose restart database
docker compose ps database
docker compose exec database psql -U guessuser -d guessgame -c "SELECT COUNT(*) AS total_partidas FROM game;"
```

Resultado observado:

| Momento | Partidas |
|---|---:|
| Antes do reinício | 8 |
| Depois do reinício, com o banco `healthy` | 8 |

A permanência dos oito registros confirma que os dados foram preservados no volume nomeado `postgres_data`. O comando `docker compose down -v` não foi utilizado durante o teste, pois removeria o volume.

### 18.5. Enderecos de acesso

- Aplicação: `http://localhost:8080`
- Documentacao: `http://localhost:8081`

## 18. Considerações finais

O Docker Compose centraliza a configuração e a execução dos quatro serviços do Guess Game.

O PostgreSQL é responsável pela persistência dos dados, o Flask implementa a API e as regras de negócio, o React disponibiliza a interface gráfica e o NGINX serve a aplicação. Separadamente, o serviço de documentação utiliza MkDocs para gerar o conteúdo técnico e NGINX para publicá-lo.

Essa arquitetura permite construir, iniciar, atualizar, monitorar e administrar os componentes da aplicação de maneira organizada, reproduzível e independente.
