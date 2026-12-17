# NGINX — Hospedagem da documentação

!!! note "Serviço separado do Kubernetes"
    O container `docs` descrito aqui continua utilizável com Docker Compose
    mesmo quando o jogo está no k3d. Ele não faz parte do chart Helm, não
    depende dos Pods do jogo e publica a porta `DOCS_PORT` do host, 8081
    por padrão. Após modificar fontes da documentação, reconstrua a imagem
    com `docker compose up -d --no-deps --build docs`.

## 1. Introdução

O NGINX é um servidor web utilizado para disponibilizar conteúdo por meio do protocolo HTTP e HTTPS. Também pode atuar como proxy reverso, balanceador de carga e servidor de arquivos estáticos.

Neste projeto, o NGINX é utilizado para hospedar a documentação técnica do Guess Game, gerada pelo MkDocs.

Sua responsabilidade é receber as requisições HTTP dos usuários e entregar os arquivos estáticos correspondentes, como:

- HTML: estrutura das páginas.
- CSS: estilos e aparência visual.
- JavaScript: funcionalidades e interações.
- Imagens: recursos visuais da documentação.
- Outros arquivos estáticos: fontes, ícones e arquivos auxiliares.

Diferentemente do servidor de desenvolvimento do MkDocs, que executa Python e disponibiliza funcionalidades de desenvolvimento, o NGINX utiliza os arquivos previamente gerados pelo comando `mkdocs build`.

Isso permite disponibilizar a documentação por meio de um servidor web independente, sem exigir que o MkDocs ou Python permaneçam em execução durante a hospedagem.

## 2. Arquitetura da hospedagem

A documentação utiliza uma arquitetura composta por três elementos principais:

1. **MkDocs:** responsável por transformar os arquivos Markdown em um site estático.
2. **Docker:** responsável por empacotar e executar o ambiente de hospedagem.
3. **NGINX:** responsável por receber requisições HTTP e entregar os arquivos gerados pelo MkDocs.

O fluxo de funcionamento é:

```mermaid
flowchart TD
    A[Arquivos Markdown] --> B[mkdocs.yml]
    B --> C[mkdocs build]
    C --> D[Site estático]
    D --> E[Imagem Docker]
    E --> F[Container NGINX]
    G[Usuário / Browser] -->|HTTP| F
    F --> H[Arquivos HTML, CSS, JS e imagens]
    H --> G
```

O processo de geração e hospedagem é dividido em duas etapas.

### 2.1. Geração da documentação

O MkDocs utiliza o arquivo `mkdocs.yml` para identificar as configurações do site, os temas, os plugins e os arquivos de documentação. No repositório, a configuração está em `docs/mkdocs.yml`; o Dockerfile a copia para `/app/mkdocs.yml` e copia os arquivos-fonte para `/app/docs/`. Por isso, durante o build, `docs_dir: docs` aponta para `/app/docs/`.

Os arquivos Markdown estão organizados na pasta:

```text
Kubernetes_guess_game/
├── requirements.txt
├── docker-compose.yml
├── guess/
├── repository/
└── docs/
    ├── Dockerfile
    ├── docs-nginx.conf
    ├── docs-requirements.txt
    ├── mkdocs.yml
    ├── index.md
    ├── guia_do_usuario.md
    ├── api/
    ├── backend/
    ├── docker/
    ├── frontend/
    ├── github/
    ├── inicio/
    ├── nginx/
    ├── referencias/
    ├── testes/
    ├── assets/
    ├── stylesheets/
    ├── javascripts/
    └── docs/
        └── páginas que documentam o próprio MkDocs
```

O comando:

```powershell
mkdocs build
```

gera o site estático no diretório `site/`.

Essa pasta contém os arquivos que serão disponibilizados pelo NGINX.

### 2.2. Hospedagem pelo NGINX

Depois da geração do site, o Dockerfile copia os arquivos produzidos pelo MkDocs para:

```text
/usr/share/nginx/html/
```

Esse é o diretório utilizado como raiz do servidor web na configuração do NGINX.

Quando um usuário acessa a documentação pelo navegador, o NGINX procura o arquivo correspondente à URL solicitada e retorna seu conteúdo.

## 3. Organização dos arquivos

A estrutura relacionada à hospedagem da documentação é:

```text
Kubernetes_guess_game/
├── requirements.txt
├── docker-compose.yml
├── guess/
├── repository/
└── docs/
    ├── Dockerfile
    ├── docs-nginx.conf
    ├── docs-requirements.txt
    ├── mkdocs.yml
    ├── index.md
    ├── guia_do_usuario.md
    ├── api/
    ├── backend/
    ├── docker/
    ├── frontend/
    ├── github/
    ├── inicio/
    ├── nginx/
    ├── referencias/
    ├── testes/
    ├── assets/
    ├── stylesheets/
    ├── javascripts/
    └── docs/
        └── páginas sobre o próprio MkDocs
```

Cada arquivo possui uma responsabilidade:

| Arquivo | Responsabilidade |
|---|---|
| `docs/` | Contém as páginas Markdown e os recursos estáticos da documentação |
| `docs/mkdocs.yml` | Define tema, plugins, navegação e diretórios do MkDocs |
| `docs/docs-requirements.txt` | Lista dependências adicionais para construir o site |
| `docs/Dockerfile` | Constrói o site com MkDocs e prepara a imagem final NGINX |
| `docs/docs-nginx.conf` | Configura o NGINX que publica a documentação |
| `docker-compose.yml` | Define o serviço `docs`, a porta publicada e o healthcheck |
| `requirements.txt` | Dependências Python da aplicação, instaladas no estágio de build para permitir a importação dos módulos documentados |

## 4. Arquivo docs-nginx.conf

O arquivo `docs-nginx.conf` contém as diretivas responsáveis por configurar o servidor web que disponibiliza a documentação.

Sua configuração é:

```nginx
# ============================================================
# 1. CONFIGURAÇÃO DO SERVIDOR HTTP
# ============================================================

server {

    # --------------------------------------------------------
    # 1.1. PORTA DE ESCUTA
    # --------------------------------------------------------

    # O NGINX escuta na porta 80 dentro do container.
    # Essa porta será publicada no host pelo Docker Compose.
    listen 80;

    # --------------------------------------------------------
    # 1.2. NOME DO SERVIDOR
    # --------------------------------------------------------

    # Aceita requisições destinadas a qualquer hostname.
    # Em uma aplicação local, poderá ser acessado via localhost
    # ou pelo IP da máquina, dependendo da publicação de portas.
    server_name _;

    # --------------------------------------------------------
    # 1.3. DIRETÓRIO DA DOCUMENTAÇÃO
    # --------------------------------------------------------

    # Define o diretório onde o MkDocs gerou os arquivos estáticos.
    # O Dockerfile copia os arquivos para esse caminho.
    root /usr/share/nginx/html;

    # Define o arquivo padrão servido quando a URL aponta
    # para o diretório raiz ou para um diretório sem arquivo explícito.
    index index.html;

    # --------------------------------------------------------
    # 1.4. ROTEAMENTO DOS ARQUIVOS
    # --------------------------------------------------------

    # Configura o tratamento das requisições HTTP.
    location / {

        # Tenta localizar o recurso solicitado nesta ordem:
        #
        # 1. $uri
        #    Verifica se existe um arquivo com o caminho solicitado.
        #
        # 2. $uri/
        #    Verifica se existe um diretório correspondente.
        #
        # 3. =404
        #    Se o recurso não existir, retorna HTTP 404.
        #
        # Diferente de um frontend SPA, a documentação MkDocs
        # não deve redirecionar páginas inexistentes para index.html.
        try_files $uri $uri/ =404;
    }

    # --------------------------------------------------------
    # 1.5. LOGS
    # --------------------------------------------------------

    # Define o arquivo de log para requisições recebidas.
    access_log /var/log/nginx/access.log;

    # Define o arquivo de log para erros do servidor.
    error_log /var/log/nginx/error.log warn;
}
```

A seguir, cada diretiva será explicada individualmente.

## 5. Estrutura server

```nginx
server {
    ...
}
```

O bloco `server` define um contexto de configuração de um servidor virtual HTTP.

É dentro desse bloco que são declaradas as configurações relacionadas ao atendimento das requisições, incluindo:

- Porta de escuta.
- Nome do servidor.
- Diretório raiz.
- Arquivos padrão.
- Regras de roteamento.
- Logs de acesso e erros.

Um mesmo NGINX pode possuir vários blocos `server`, permitindo hospedar diferentes sites ou aplicações.

Neste projeto, a configuração utiliza um único bloco `server` para disponibilizar a documentação.

## 6. Diretiva listen

```nginx
listen 80;
```

A diretiva `listen` define o endereço e a porta em que o NGINX receberá conexões HTTP.

No projeto, foi configurada a porta `80`.

Essa é a porta padrão utilizada para comunicação HTTP.

É importante compreender que essa porta pertence ao ambiente interno do container.

A porta disponibilizada no computador host é definida separadamente no Docker Compose.

Por exemplo:

```yaml
ports:
  - "8081:80"
```

O mapeamento possui a seguinte estrutura:

```text
PORTA_HOST:PORTA_CONTAINER
```

Assim:

| Ambiente | Porta |
|---|---:|
| Computador host | 8081 |
| Container NGINX | 80 |

O usuário acessa:

```text
http://localhost:8081
```

O Docker encaminha a conexão para a porta 80 do container, onde o NGINX está aguardando as requisições.

## 7. Diretiva server_name

```nginx
server_name _;
```

A diretiva `server_name` define os nomes de domínio utilizados para identificar o servidor virtual.

O caractere `_` é utilizado frequentemente como um nome não convencional para um servidor padrão.

Ele não representa um curinga universal de DNS. Na configuração apresentada, serve como identificador de um bloco que pode atender requisições que não correspondam a outros nomes de servidor configurados.

Como o projeto utiliza apenas um bloco `server`, essa configuração é adequada para a hospedagem local da documentação.

Exemplos de endereços utilizados para acessar o serviço:

```text
http://localhost:8081
http://127.0.0.1:8081
http://192.168.1.100:8081
```

O último endereço depende do IP da máquina que executa o Docker e das permissões de rede e firewall.

## 8. Diretiva root

```nginx
root /usr/share/nginx/html;
```

A diretiva `root` define o diretório raiz utilizado pelo NGINX para localizar os arquivos solicitados pelos usuários.

No projeto, o caminho configurado é:

```text
/usr/share/nginx/html
```

Esse diretório é utilizado pela imagem oficial do NGINX como local padrão para disponibilização de conteúdo estático.

O Dockerfile copia os arquivos gerados pelo MkDocs para esse diretório.

Exemplo da estrutura resultante:

```text
/usr/share/nginx/html/
│
├── index.html
│
├── api/
│   └── index.html
│
├── backend/
│   └── index.html
│
├── assets/
│   ├── stylesheets/
│   └── javascripts/
│
└── ...
```

Quando o navegador solicita um recurso, o NGINX combina o valor de `root` com o caminho solicitado.

Por exemplo, para a requisição:

```http
GET /api/ HTTP/1.1
```

O NGINX procura o conteúdo correspondente em:

```text
/usr/share/nginx/html/api/
```

Assim, o diretório raiz conecta o endereço HTTP à estrutura de arquivos gerada pelo MkDocs.

## 9. Diretiva index

```nginx
index index.html;
```

A diretiva `index` define quais arquivos serão considerados páginas iniciais quando uma requisição aponta para um diretório.

Neste projeto, o arquivo padrão é:

```text
index.html
```

Por exemplo, quando o usuário acessa:

```text
http://localhost:8081/
```

O NGINX procura o arquivo:

```text
/usr/share/nginx/html/index.html
```

Quando acessa:

```text
http://localhost:8081/api/
```

O servidor procura:

```text
/usr/share/nginx/html/api/index.html
```

O MkDocs normalmente gera arquivos `index.html` para as páginas organizadas em diretórios.

Essa combinação permite acessar a documentação utilizando URLs amigáveis, sem precisar informar o nome físico do arquivo HTML.

## 10. Bloco location

```nginx
location / {
    ...
}
```

A diretiva `location` define como o NGINX deve tratar as requisições que correspondem a determinado caminho da URL.

O caractere `/` representa o prefixo raiz.

Dessa forma, o bloco:

```nginx
location / {
    ...
}
```

atende as requisições destinadas às páginas e aos recursos do site, desde que não exista uma regra mais específica aplicável.

Exemplos:

```text
/
 /api/
 /backend/
 /assets/stylesheets/main.css
 /assets/javascripts/bundle.js
```

Todas essas requisições podem ser processadas pelo bloco `location /`.

Dentro dele, o projeto utiliza a diretiva `try_files`.

## 11. Diretiva try_files

```nginx
try_files $uri $uri/ =404;
```

A diretiva `try_files` permite verificar a existência de arquivos e diretórios antes de decidir como responder a uma requisição.

Essa diretiva é importante para garantir que o NGINX entregue somente recursos que realmente existem no diretório da documentação.

A configuração possui três elementos:

### 11.1. Primeiro argumento: $uri

```nginx
$uri
```

A variável `$uri` representa o caminho URI atual da requisição, normalizado pelo NGINX.

O servidor verifica se existe um arquivo correspondente ao caminho solicitado.

Exemplo:

```http
GET /assets/stylesheets/main.css
```

O NGINX verifica:

```text
/usr/share/nginx/html/assets/stylesheets/main.css
```

Se o arquivo existir, ele será disponibilizado ao navegador.

### 11.2. Segundo argumento: $uri/

```nginx
$uri/
```

O segundo argumento verifica se existe um diretório correspondente ao caminho solicitado.

Exemplo:

```http
GET /api/
```

O NGINX verifica a existência de:

```text
/usr/share/nginx/html/api/
```

Se o diretório existir, o processamento poderá utilizar o arquivo definido pela diretiva `index`, nesse caso `index.html`.

### 11.3. Terceiro argumento: =404

```nginx
=404
```

O último argumento determina o comportamento caso nenhum dos recursos anteriores seja encontrado.

Nesse caso, o NGINX retorna o código HTTP:

```text
404 Not Found
```

Isso significa que a página ou o arquivo solicitado não existe no servidor.

### 11.4. Por que utilizar =404 em vez de /index.html?

Em aplicações React do tipo Single Page Application, é comum utilizar:

```nginx
try_files $uri $uri/ /index.html;
```

Isso acontece porque o React Router pode controlar rotas que não correspondem diretamente a arquivos físicos.

A documentação gerada pelo MkDocs funciona de maneira diferente.

Cada página é representada por um arquivo HTML estático.

Por isso, a configuração:

```nginx
try_files $uri $uri/ =404;
```

é mais adequada para esse servidor.

Ela evita que caminhos inexistentes retornem a página inicial da documentação como se fossem páginas válidas.

## 12. Logs do NGINX

O NGINX possui mecanismos de registro de eventos que permitem acompanhar as requisições recebidas e identificar problemas durante a execução.

No projeto, são configurados dois arquivos de log.

### 12.1. access_log

```nginx
access_log /var/log/nginx/access.log;
```

A diretiva `access_log` define o arquivo utilizado para armazenar registros das requisições HTTP recebidas pelo servidor.

Esses registros podem incluir informações como:

- Endereço IP do cliente.
- Data e horário da requisição.
- Método HTTP.
- Caminho solicitado.
- Código de resposta.
- Quantidade de dados enviados.

Exemplo ilustrativo:

```text
192.168.1.10 - - [29/Nov/2026:13:00:00 +0000] "GET / HTTP/1.1" 200
```

O código `200` indica que a requisição foi atendida com sucesso.

### 12.2. error_log

```nginx
error_log /var/log/nginx/error.log warn;
```

A diretiva `error_log` define onde serão registrados os erros e eventos relevantes do servidor.

O parâmetro `warn` determina o nível mínimo de severidade registrado.

Entre os níveis disponíveis estão:

| Nível | Significado |
|---|---|
| `debug` | Informações detalhadas para depuração |
| `info` | Informações gerais |
| `notice` | Eventos importantes |
| `warn` | Avisos |
| `error` | Erros |
| `crit` | Erros críticos |
| `alert` | Situações que exigem ação imediata |
| `emerg` | Situações emergenciais |

Com `warn`, o NGINX registra avisos e eventos de maior severidade.

Os logs são úteis para identificar:

- Arquivos inexistentes.
- Problemas de permissão.
- Falhas de configuração.
- Erros durante o processamento das requisições.
- Problemas relacionados ao servidor.

## 13. Integração com Docker

O arquivo `docs-nginx.conf` não é executado diretamente pelo Docker.

Ele é incorporado à imagem por meio do Dockerfile.

No projeto, o arquivo `Dockerfile.docs` possui a seguinte instrução:

```dockerfile
COPY docs-nginx.conf /etc/nginx/conf.d/default.conf
```

Essa instrução copia a configuração personalizada para o diretório:

```text
/etc/nginx/conf.d/default.conf
```

Esse é o diretório utilizado pela imagem oficial do NGINX para carregar configurações adicionais de servidores.

A estrutura dentro do container fica semelhante a:

```text
/
├── etc/
│   └── nginx/
│       └── conf.d/
│           └── default.conf
│
└── usr/
    └── share/
        └── nginx/
            └── html/
                ├── index.html
                ├── api/
                ├── backend/
                └── assets/
```

O Dockerfile também define:

```dockerfile
EXPOSE 80
```

Essa instrução documenta que o container utiliza a porta 80.

A publicação efetiva da porta no computador host acontece no Docker Compose.

### 13.1. Integração com Docker Compose

O serviço de documentação é definido no arquivo `docker-compose.yml`:

```yaml
docs:
  build:
    context: .
    dockerfile: Dockerfile.docs

  container_name: guessgame-docs

  ports:
    - "8081:80"

  restart: unless-stopped
```

O funcionamento de cada configuração é:

| Configuração | Responsabilidade |
|---|---|
| `build` | Define a construção da imagem |
| `context` | Define a raiz do projeto como contexto |
| `dockerfile` | Identifica o Dockerfile da documentação |
| `container_name` | Define o nome do container |
| `ports` | Publica a porta HTTP no host |
| `restart` | Define a política de reinicialização |

A comunicação entre o navegador e o container acontece da seguinte maneira:

```mermaid
sequenceDiagram
    participant U as Usuário
    participant D as Docker
    participant N as NGINX
    participant F as Arquivos MkDocs

    U->>D: GET http://localhost:8081/
    D->>N: Encaminha para a porta 80
    N->>F: Procura index.html
    F-->>N: Retorna o arquivo
    N-->>D: Resposta HTTP 200
    D-->>U: Página da documentação
```

### 13.2. Healthcheck do serviço docs

O serviço `docs` também possui um healthcheck no `docker-compose.yml`:

```yaml
healthcheck:
  test: ["CMD-SHELL", "wget -q -O /dev/null http://127.0.0.1/ || exit 1"]
  interval: 30s
  timeout: 5s
  retries: 3
  start_period: 10s
```

A verificação consulta a página raiz do NGINX dentro do próprio container. Ela confirma que o servidor está respondendo por HTTP, mas não valida individualmente todas as páginas ou recursos do MkDocs.

O serviço `docs` não declara `networks` nem `depends_on`; por isso, utiliza a rede padrão criada pelo Compose e pode iniciar independentemente do backend e do banco de dados.

## 14. Inicialização e validação

Depois de construir a imagem e iniciar o serviço, podemos verificar se o NGINX está funcionando corretamente.

### 14.1. Construir e iniciar

Na raiz do projeto:

```powershell
docker compose up -d --build docs
```

Esse comando constrói a imagem da documentação e inicia o container.

### 14.2. Verificar o container

```powershell
docker compose ps
```

O container esperado é:

```text
guessgame-docs
```

### 14.3. Verificar a configuração do NGINX

```powershell
docker compose exec docs nginx -t
```

O comando `nginx -t` verifica a sintaxe da configuração e tenta abrir os arquivos referenciados.

Uma saída bem-sucedida apresenta mensagens semelhantes a:

```text
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

### 14.4. Consultar a versão

```powershell
docker compose exec docs nginx -v
```

### 14.5. Consultar os logs

```powershell
docker compose logs -f docs
```

### 14.6. Testar o acesso HTTP

No PowerShell:

```powershell
Invoke-WebRequest http://localhost:8081/
```

Também é possível utilizar:

```powershell
curl.exe -I http://localhost:8081/
```

Uma resposta com código HTTP `200` indica que o servidor conseguiu atender à requisição.

### 14.7. Acessar pelo navegador

A documentação estará disponível em:

```text
http://localhost:8081
```

Caso o Docker esteja executando em outra máquina, poderá ser utilizado o endereço IP dessa máquina, desde que a porta esteja acessível pela rede.

## 15. Atualização da configuração

O arquivo `docs-nginx.conf` é copiado para a imagem durante a construção do Dockerfile.

Portanto, quando houver alterações na configuração, será necessário reconstruir o container para incorporar o novo arquivo.

Execute:

```powershell
docker compose up -d --build docs
```

Para verificar se a nova configuração está válida:

```powershell
docker compose exec docs nginx -t
```

Se a configuração já estiver dentro do container e for alterada por outro mecanismo, o NGINX pode recarregá-la utilizando:

```powershell
docker compose exec docs nginx -s reload
```

Entretanto, no fluxo padrão deste projeto, a configuração é incorporada durante o build, tornando a reconstrução do serviço o procedimento recomendado.

## 16. Diferença entre o NGINX do frontend e o NGINX da documentação

O projeto possui duas instâncias independentes do NGINX.

Embora ambas utilizem a mesma tecnologia, suas responsabilidades são diferentes.

| Característica | Frontend | Documentação |
|---|---|---|
| Serviço Docker | `frontend` | `docs` |
| Dockerfile | `frontend/Dockerfile` | `Dockerfile.docs` |
| Configuração | `frontend/default.conf` | `docs-nginx.conf` |
| Conteúdo | Build React | Build MkDocs |
| Porta interna | 80 | 80 |
| Porta publicada | 8080 | 8081 |
| Responsabilidade | Servir React e encaminhar API | Servir documentação estática |

O NGINX do frontend utiliza regras de proxy reverso para encaminhar determinadas requisições ao Flask.

Já o NGINX da documentação atua exclusivamente como servidor de arquivos estáticos.

Essa separação permite que cada aplicação tenha sua própria configuração e seu próprio ciclo de atualização.

## 17. Considerações finais

O arquivo `docs-nginx.conf` é responsável por definir como o servidor NGINX disponibiliza a documentação gerada pelo MkDocs.

Sua configuração utiliza um servidor HTTP na porta 80, define o diretório raiz dos arquivos, estabelece o documento padrão e determina como as requisições são tratadas.

A diretiva `try_files` garante que o servidor procure os arquivos e diretórios solicitados, retornando HTTP 404 quando um recurso não existe.

A integração com Docker acontece por meio do `Dockerfile.docs`, que copia a configuração para o diretório padrão do NGINX e incorpora os arquivos gerados pelo MkDocs.

Por fim, o Docker Compose publica a porta 80 do container na porta 8081 do computador host, permitindo que os usuários acessem a documentação por meio do navegador.

Dessa forma, o NGINX oferece uma solução leve e independente para hospedar a documentação técnica do Guess Game.