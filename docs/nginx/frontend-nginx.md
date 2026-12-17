# NGINX do Frontend

!!! note "Configuração descrita: Docker Compose"
    Esta página explica `frontend/default.conf`, usado pela versão Compose.
    No Kubernetes, o chart monta `default.conf` do ConfigMap
    `guessgame-frontend-nginx` sobre o arquivo da imagem. Nesse ambiente,
    o proxy usa `backend:5000` como Service Kubernetes; a configuração do
    Compose com DNS `127.0.0.11`, `upstream flask_backend` e `least_conn`
    **não** é a configuração ativa do chart. O frontend é acessado por
    port-forward. Veja a [arquitetura Kubernetes](../inicio/arquitetura.md#arquitetura-kubernetes-do-guess-game)
    e os [manifestos](../kubernetes/manifestos.md).

## 1. Introdução

O NGINX é utilizado no serviço `frontend` da aplicação Guess Game como servidor web e proxy reverso (*reverse proxy*).

Sua função é intermediar a comunicação entre o navegador do usuário e os serviços internos da aplicação, principalmente o frontend React e o backend Flask.

Na arquitetura Docker, o NGINX recebe as requisições HTTP pela porta `80` dentro do container e disponibiliza a aplicação para acesso externo por meio da porta `8080` da máquina host.

Além de servir os arquivos estáticos gerados pelo build do React, o NGINX encaminha determinadas requisições da API para o backend Flask.

### 1.1. Responsabilidades do NGINX

As principais responsabilidades são:

- **Servidor web:** disponibilizar os arquivos HTML, CSS, JavaScript e demais recursos gerados pelo build do React.
- **Proxy reverso:** encaminhar as chamadas destinadas à API para o backend Flask.
- **Roteamento:** direcionar cada requisição conforme o caminho solicitado.
- **Integração com Docker:** utilizar a rede interna e o DNS do Docker para localizar o serviço backend.
- **Fallback do React:** entregar o arquivo `index.html` quando o caminho solicitado não corresponder a um arquivo ou diretório existente.

## 2. Arquitetura de comunicação

A comunicação entre o navegador, o NGINX e o backend acontece da seguinte maneira:

1. O usuário acessa a aplicação pelo navegador utilizando `http://localhost:8080`.
2. O Docker direciona a requisição para a porta `80` do container frontend.
3. O NGINX recebe a requisição.
4. Se a solicitação for referente a um arquivo do frontend, o NGINX entrega o recurso estático correspondente.
5. Se a solicitação corresponder a uma das regras da API, o NGINX encaminha a requisição para o backend Flask.
6. O Flask processa a solicitação e retorna uma resposta.
7. O NGINX entrega a resposta ao navegador.

### 2.1. Fluxo de comunicação

```mermaid
flowchart TD
    A["Navegador do usuário"] -->|"HTTP :8080"| B["Docker: porta publicada"]
    B --> C["Container Frontend"]
    C --> D["NGINX :80"]

    D -->|"Arquivos estáticos e rotas React"| E["React"]
    D -->|"POST /create"| F["Proxy reverso"]
    D -->|"Rotas /guess/"| F
    D -->|"GET /health"| F

    F -->|"backend:5000"| G["Container Backend"]
    G --> H["Flask"]
    H --> I["Repositórios / Banco de dados"]

    E --> A
    I --> H
    H --> G
    G --> D
    D --> A
```

O ponto importante é que o navegador não precisa acessar diretamente o endereço interno `backend:5000`. Esse endereço é utilizado pelo NGINX dentro da rede Docker.

## 3. Localização do arquivo de configuração

No projeto, a configuração do NGINX está localizada em:

```text
frontend/
├── Dockerfile
├── default.conf
├── package.json
├── package-lock.json
├── public/
└── src/
```

O arquivo `default.conf` define como o NGINX deve receber, interpretar e encaminhar as requisições HTTP.

Durante a construção da imagem Docker do frontend, essa configuração é copiada para o diretório:

```text
/etc/nginx/conf.d/default.conf
```

Essa é a localização utilizada pela imagem oficial do NGINX para carregar configurações de servidores.

A cópia é realizada pelo Dockerfile:

```dockerfile
COPY default.conf /etc/nginx/conf.d/default.conf
```

Assim, quando o container é iniciado, o NGINX utiliza as regras configuradas pelo projeto.

## 4. Configuração real do NGINX

O arquivo `frontend/default.conf` contém a configuração utilizada pela
implantação Docker Compose; no Kubernetes, o ConfigMap do chart fornece outra
configuração ao mesmo caminho dentro do container.

A configuração completa é:

```nginx
# DNS interno disponibilizado pelo Docker Engine.
resolver 127.0.0.11 valid=10s ipv6=off;

# Grupo de servidores Flask.
upstream flask_backend {
    # Zona compartilhada para atualizar dinamicamente os endereços resolvidos.
    zone flask_backend 64k;

    # Escolhe o servidor com menos conexões ativas.
    least_conn;

    # O DNS do Docker pode retornar os IPs das réplicas do serviço backend.
    server backend:5000 resolve;
}

# Log específico para observar o destino escolhido pelo upstream.
log_format backend_log
    '$remote_addr "$request" '
    'status=$status '
    'upstream=$upstream_addr '
    'upstream_status=$upstream_status';

server {
    listen 80;
    server_name localhost;

    access_log /var/log/nginx/backend_access.log backend_log;

    root /usr/share/nginx/html;
    index index.html;

    # Criação de partidas.
    location = /create {
        proxy_pass http://flask_backend;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Envio de palpites.
    location /guess/ {
        proxy_pass http://flask_backend;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Healthcheck da API.
    location = /health {
        proxy_pass http://flask_backend;
        proxy_set_header Host $host;
    }

    # Arquivos e rotas da aplicação React.
    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

A configuração possui quatro partes principais:

1. Resolução DNS do serviço backend.
2. Definição do grupo de servidores `upstream`.
3. Definição do servidor HTTP e das rotas encaminhadas ao Flask.
4. Disponibilização dos arquivos estáticos e fallback do React.

## 5. Resolução DNS do Docker

### 5.1. Diretiva resolver

No início do arquivo existe a seguinte configuração:

```nginx
resolver 127.0.0.11 valid=10s ipv6=off;
```

Essa diretiva configura o servidor DNS utilizado pelo NGINX para resolver nomes de serviços da rede Docker.

O endereço `127.0.0.11` corresponde ao DNS interno disponibilizado pelo Docker para containers conectados a redes Docker apropriadas.

Isso permite que o NGINX encontre o backend utilizando o nome do serviço definido no `docker-compose.yml`, sem precisar conhecer seu endereço IP interno.

Os parâmetros são:

| Parâmetro | Função |
|---|---|
| `resolver` | Define o servidor DNS utilizado pelo NGINX. |
| `127.0.0.11` | Endereço do DNS interno do Docker. |
| `valid=10s` | Define o período de validade dos resultados DNS armazenados em cache pelo NGINX. |
| `ipv6=off` | Desabilita consultas de resolução IPv6 nesse resolvedor. |
| `;` | Finaliza a diretiva. |

### 5.2. Por que utilizar DNS no Docker?

Os containers podem receber endereços IP diferentes quando são recriados.

Por exemplo:

```text
Primeira execução:

backend → 172.20.0.3

Após recriação:

backend → 172.20.0.5
```

Se o NGINX dependesse de um endereço IP fixo, poderia deixar de encontrar o backend depois de uma recriação.

Ao utilizar o nome `backend`, o NGINX pode resolver novamente o endereço do serviço por meio do DNS do Docker.

Isso torna a comunicação entre os containers mais flexível.

## 6. Definição do upstream

### 6.1. O que é upstream?

A diretiva `upstream` permite definir um grupo de servidores que receberão as requisições encaminhadas pelo proxy reverso.

No projeto, esse grupo é chamado `flask_backend`:

```nginx
upstream flask_backend {
    zone flask_backend 64k;
    least_conn;
    server backend:5000 resolve;
}
```

O grupo declara o serviço `backend`, na porta `5000`. Quando o Compose executa mais de uma réplica, o DNS interno do Docker pode retornar os endereços IP das instâncias associadas ao serviço. O NGINX atualiza esses endereços por meio da resolução dinâmica habilitada por `resolve`.

### 6.2. Entendendo cada diretiva

| Diretiva | Descrição |
|---|---|
| `upstream flask_backend` | Cria um grupo de servidores identificado pelo nome `flask_backend`. |
| `zone flask_backend 64k` | Cria uma área de memória compartilhada de 64 KB para as informações do grupo. |
| `least_conn` | Seleciona o servidor com menos conexões ativas; em caso de empate, o NGINX aplica o método de seleção ponderado do grupo. |
| `server backend:5000 resolve` | Define o serviço `backend`, na porta `5000`, e habilita a resolução dinâmica dos endereços retornados pelo DNS. |

O nome `flask_backend` funciona como um identificador interno da configuração do NGINX. Ele não é o nome do container nem o endereço acessado pelo navegador.

### 6.3. Algoritmo `least_conn`

A diretiva `least_conn` orienta o NGINX a encaminhar novas requisições ao servidor que possui o menor número de conexões ativas. Isso é útil quando as requisições podem ter durações diferentes.

Quando duas ou mais instâncias apresentam a mesma quantidade de conexões ativas, o NGINX utiliza o método de seleção ponderado do grupo para desempatar.

A configuração não fixa três endereços IP. O número de instâncias é definido pelo Docker Compose, por exemplo:

```powershell
docker compose up -d --scale backend=3
```

O nome DNS `backend` é resolvido dinamicamente, permitindo que o NGINX reconheça os endereços das réplicas.

### 6.4. Log de balanceamento

O arquivo `frontend/default.conf` declara um formato de log que inclui `$upstream_addr` e `$upstream_status`. O arquivo utilizado é:

```text
/var/log/nginx/backend_access.log
```

Para observar os endereços escolhidos:

```powershell
docker compose exec frontend sh -c "grep 'upstream=' /var/log/nginx/backend_access.log | tail -n 40"
```

Mais de um endereço IP no campo `upstream` demonstra que as requisições foram encaminhadas a instâncias diferentes.

### 6.5. O que significa zone?

A diretiva:

```nginx
zone flask_backend 64k;
```

define uma área de memória compartilhada associada ao grupo `upstream`.

Essa área permite que os processos do NGINX compartilhem informações sobre os servidores definidos no grupo.

Ela é especialmente importante nessa configuração porque o servidor utiliza a opção `resolve`, que permite atualizar a resolução DNS do destino sem depender de um endereço IP fixo.

### 6.6. O que significa resolve?

A configuração:

```nginx
server backend:5000 resolve;
```

indica que o NGINX deve resolver o nome `backend` por meio do DNS configurado.

Nesse caso:

- `backend` é o nome do serviço no Docker Compose.
- `5000` é a porta interna utilizada pelo Flask.
- `resolve` habilita a resolução dinâmica do endereço do servidor.

O resultado é uma comunicação entre os containers baseada no nome do serviço, em vez de depender de um IP fixo.

### 6.7. Como o upstream é utilizado?

Depois de declarado, o grupo pode ser utilizado pelas diretivas `proxy_pass`:

```nginx
proxy_pass http://flask_backend;
```

O NGINX interpreta `flask_backend` como o grupo de servidores declarado anteriormente e encaminha a requisição para o backend.

## 7. Configuração do servidor HTTP

O bloco `server` reúne as diretivas responsáveis pelo comportamento do servidor HTTP:

```nginx
server {
    listen 80;
    server_name localhost;

    root /usr/share/nginx/html;
    index index.html;

    # Demais regras de localização...
}
```

### 7.1. Diretiva listen

```nginx
listen 80;
```

Define a porta em que o NGINX recebe as requisições dentro do container.

No projeto, o NGINX utiliza a porta `80`.

### 7.2. Diretiva server_name

```nginx
server_name localhost;
```

Define o nome do servidor virtual utilizado nessa configuração.

### 7.3. Diretiva root

```nginx
root /usr/share/nginx/html;
```

Define o diretório raiz utilizado pelo NGINX para localizar os arquivos estáticos.

No projeto, esse diretório recebe os arquivos gerados pelo build do React.

### 7.4. Diretiva index

```nginx
index index.html;
```

Define `index.html` como arquivo padrão quando uma requisição corresponde a um diretório.

### 7.5. Portas utilizadas

É importante diferenciar a porta interna do container da porta publicada pelo Docker Compose:

| Componente | Porta |
|---|---:|
| Navegador / máquina host | 8080 |
| NGINX dentro do container frontend | 80 |
| Flask dentro do container backend | 5000 |

O usuário acessa a aplicação pela porta `8080`, mas o NGINX recebe a requisição na porta `80`.

## 8. Encaminhamento das rotas da API

O NGINX utiliza a diretiva `location` para identificar o caminho solicitado pelo navegador e determinar como a requisição será processada.

No projeto, existem três regras específicas para encaminhar requisições ao backend Flask:

| Configuração | Tipo de correspondência | Destino |
|---|---|---|
| `location = /create` | Exata | Backend Flask |
| `location /guess/` | Prefixo | Backend Flask |
| `location = /health` | Exata | Backend Flask |

A diferença entre correspondência exata e correspondência por prefixo é importante para compreender o comportamento da configuração.

### 8.1. location = /create

A configuração real é:

```nginx
location = /create {
    proxy_pass http://flask_backend;

    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
}
```

O sinal `=` indica que o NGINX deve utilizar essa regra somente quando o caminho solicitado for exatamente `/create`.

Por exemplo:

```text
/create       → corresponde à regra
/create/      → não corresponde à regra exata
/create/test  → não corresponde à regra exata
```

Quando a requisição corresponde à regra, o NGINX encaminha a chamada ao grupo `flask_backend`.

Essa rota é utilizada para a criação de partidas.

### 8.2. location /guess/

A configuração real é:

```nginx
location /guess/ {
    proxy_pass http://flask_backend;

    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
}
```

Diferentemente da regra anterior, essa configuração não utiliza o sinal `=`.

Isso significa que o NGINX utiliza correspondência por prefixo.

Caminhos iniciados por `/guess/` são encaminhados ao backend.

Exemplos:

```text
/guess/123       → corresponde à regra
/guess/abc       → corresponde à regra
/guess/123/test  → corresponde à regra
/create          → não corresponde à regra
```

Essa configuração permite encaminhar as chamadas relacionadas às tentativas de adivinhação para o Flask.

### 8.3. location = /health

A configuração real é:

```nginx
location = /health {
    proxy_pass http://flask_backend;
}
```

Essa regra encaminha a requisição `/health` diretamente ao backend Flask.

O sinal `=` indica correspondência exata.

Diferentemente dos blocos `/create` e `/guess/`, essa regra não declara explicitamente os cabeçalhos adicionais `Host`, `X-Real-IP` e `X-Forwarded-For`.

### 8.4. Entendendo proxy_pass

A diretiva `proxy_pass` informa ao NGINX para qual servidor a requisição deve ser encaminhada.

No projeto, é utilizada da seguinte maneira:

```nginx
proxy_pass http://flask_backend;
```

Entendendo os elementos:

- `proxy_pass`: ativa o encaminhamento da requisição.
- `http://`: indica que a comunicação com o backend utiliza HTTP.
- `flask_backend`: identifica o grupo de servidores declarado no bloco `upstream`.

Como o `proxy_pass` foi declarado sem uma URI adicional, o NGINX encaminha o caminho original da requisição ao servidor de destino.

Por exemplo:

```text
Requisição recebida:

http://localhost:8080/guess/123

Destino interno:

http://backend:5000/guess/123
```

O navegador acessa o NGINX, enquanto o NGINX realiza a comunicação interna com o Flask.

### 8.5. Entendendo os cabeçalhos HTTP

Nas regras `/create` e `/guess/`, são utilizados três cabeçalhos adicionais:

```nginx
proxy_set_header Host $host;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
```

Esses cabeçalhos permitem encaminhar informações da requisição original ao backend.

| Cabeçalho | Função |
|---|---|
| `Host` | Encaminha o valor do host solicitado pelo cliente. |
| `X-Real-IP` | Encaminha o endereço IP do cliente que realizou a conexão com o NGINX. |
| `X-Forwarded-For` | Encaminha a cadeia de endereços IP associada ao encaminhamento da requisição. |

As variáveis utilizadas são:

| Variável | Significado |
|---|---|
| `$host` | Nome do host da requisição. |
| `$remote_addr` | Endereço IP do cliente conectado ao NGINX. |
| `$proxy_add_x_forwarded_for` | Valor do cabeçalho `X-Forwarded-For` acrescido do endereço do cliente conectado. |

Essas informações podem ser úteis para identificação da origem das requisições e registro de informações no backend.

**Observação:** esses cabeçalhos são declarados explicitamente nas regras `/create` e `/guess/`. A regra `/health` não contém essas declarações.

## 9. Exemplos de chamadas da API

### 9.1. Criar uma partida

Considere uma solicitação para criar uma partida:

```http
POST http://localhost:8080/create
Content-Type: application/json
```

Com um corpo JSON:

```json
{
    "password": "testpassword"
}
```

O fluxo é:

1. O navegador envia a requisição para `localhost:8080/create`.
2. O Docker direciona a requisição para o NGINX na porta `80`.
3. O NGINX identifica o caminho `/create`.
4. A regra `location = /create` é selecionada.
5. O NGINX encaminha a chamada para `flask_backend`.
6. O upstream direciona a requisição para `backend:5000`.
7. O Flask recebe e processa a solicitação.
8. A resposta retorna pelo NGINX até o navegador.

### 9.2. Enviar uma tentativa de adivinhação

Uma chamada relacionada a uma tentativa de adivinhação utiliza o caminho `/guess/`.

Exemplo de endereço:

```text
http://localhost:8080/guess/123
```

O NGINX identifica que o caminho começa com `/guess/` e seleciona:

```nginx
location /guess/ {
    proxy_pass http://flask_backend;

    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
}
```

A requisição é encaminhada ao backend Flask, preservando o caminho original.

O método HTTP, os parâmetros e o corpo da chamada devem respeitar o contrato definido pelo endpoint Flask.

### 9.3. Verificar a saúde do backend

A configuração também encaminha a rota `/health`:

```text
http://localhost:8080/health
```

O NGINX seleciona:

```nginx
location = /health {
    proxy_pass http://flask_backend;
}
```

A requisição é enviada ao backend, que fica responsável por processar a verificação e devolver a resposta.

## 10. Tratamento das rotas do React

Além de encaminhar as chamadas da API, o NGINX precisa disponibilizar corretamente o frontend React.

O processo de build do React gera arquivos estáticos que podem ser servidos diretamente pelo NGINX.

Esses arquivos incluem:

- `index.html`;
- Arquivos JavaScript;
- Folhas de estilo CSS;
- Imagens;
- Outros recursos estáticos utilizados pela aplicação.

No projeto, a configuração responsável por esse comportamento é:

```nginx
location / {
    try_files $uri $uri/ /index.html;
}
```

### 10.1. Entendendo location /

A regra:

```nginx
location / {
    try_files $uri $uri/ /index.html;
}
```

funciona como uma regra de fallback para as requisições que não foram atendidas pelas regras mais específicas.

O NGINX verifica os caminhos na ordem definida pelo `try_files`.

### 10.2. Entendendo try_files

A diretiva `try_files` verifica se os arquivos ou diretórios solicitados existem.

No projeto, são utilizados três parâmetros:

| Parâmetro | Função |
|---|---|
| `$uri` | Verifica se existe um arquivo correspondente ao caminho solicitado. |
| `$uri/` | Verifica se existe um diretório correspondente ao caminho solicitado. |
| `/index.html` | Caso os caminhos anteriores não sejam encontrados, utiliza o arquivo principal do React. |

Por exemplo, quando o usuário acessa:

```text
http://localhost:8080/
```

O NGINX procura o conteúdo correspondente à raiz do site e utiliza o `index.html`.

Quando o usuário acessa uma rota interna do React, como:

```text
http://localhost:8080/alguma-rota
```

Se não existir um arquivo ou diretório correspondente, o NGINX entrega o `index.html`.

A partir daí, o React pode interpretar a rota e apresentar a tela correspondente.

### 10.3. Por que o fallback é importante?

Aplicações React que utilizam roteamento no frontend precisam permitir que o navegador acesse diretamente rotas internas.

Sem o fallback, uma atualização da página em uma rota interna poderia fazer o NGINX procurar um arquivo físico com aquele caminho e retornar um erro `404`.

Com a configuração:

```nginx
try_files $uri $uri/ /index.html;
```

o NGINX entrega o documento principal da aplicação, permitindo que o React processe a navegação.

### 10.4. Diferença entre rotas da API e rotas React

É importante entender que o NGINX possui regras específicas para a API e uma regra geral para o frontend.

| Caminho solicitado | Regra utilizada | Comportamento |
|---|---|---|
| `/create` | `location = /create` | Encaminha ao Flask. |
| `/guess/123` | `location /guess/` | Encaminha ao Flask. |
| `/health` | `location = /health` | Encaminha ao Flask. |
| `/` | `location /` | Disponibiliza o frontend React. |
| `/outra-rota` | `location /` | Procura arquivo/diretório e, se não encontrar, entrega `index.html`. |

As regras específicas da API têm precedência sobre a regra geral de prefixo `/`, evitando que essas chamadas sejam tratadas como páginas do React.

## 11. Integração com o Dockerfile

O Dockerfile do frontend é responsável por construir a aplicação React e preparar o ambiente NGINX que irá disponibilizá-la.

O projeto utiliza uma construção em múltiplos estágios (*multi-stage build*).

De maneira simplificada, o processo acontece em duas etapas:

1. Uma imagem baseada em Node.js instala as dependências e executa o build do React.
2. Uma imagem baseada em NGINX recebe os arquivos gerados e a configuração `default.conf`.

A imagem final utiliza:

```dockerfile
FROM nginx:1.28-alpine
```

Os arquivos gerados pelo React são copiados para:

```text
/usr/share/nginx/html
```

A configuração personalizada é copiada por:

```dockerfile
COPY default.conf /etc/nginx/conf.d/default.conf
```

Essa instrução faz com que a imagem final utilize as regras definidas pelo projeto.

O comando de inicialização do NGINX é:

```dockerfile
CMD ["nginx", "-g", "daemon off;"]
```

O parâmetro `daemon off;` mantém o NGINX em primeiro plano, permitindo que seu processo principal permaneça associado ao container.

## 12. Integração com o Docker Compose

O serviço frontend é definido no `docker-compose.yml`.

A configuração utiliza o diretório `frontend` como contexto de build e o arquivo `Dockerfile` localizado nesse diretório.

O trecho relevante é:

```yaml
frontend:
  build:
    context: ./frontend
    dockerfile: Dockerfile
    args:
      REACT_APP_BACKEND_URL: ""

  container_name: guessgame-frontend
  restart: unless-stopped

  ports:
    - "8080:80"

  depends_on:
    backend:
      condition: service_healthy
```

### 12.1. Publicação das portas

O mapeamento:

```yaml
ports:
  - "8080:80"
```

estabelece a relação entre a porta do computador host e a porta interna do container.

```text
8080:80
  │   │
  │   └── Porta interna do container
  └────── Porta publicada na máquina host
```

Portanto, o usuário acessa a aplicação pela porta `8080`, enquanto o NGINX recebe as requisições pela porta `80`.

### 12.2. Comunicação com o backend

O serviço backend é definido no Docker Compose com o nome:

```yaml
backend:
```

Esse nome é utilizado na configuração do NGINX:

```nginx
server backend:5000 resolve;
```

A comunicação acontece pela rede Docker, utilizando o DNS interno para localizar o serviço.

O NGINX não precisa utilizar o endereço IP do container backend.

### 12.3. Dependência de inicialização

O Compose também estabelece uma dependência:

```yaml
depends_on:
  backend:
    condition: service_healthy
```

Isso configura o frontend para aguardar o backend apresentar estado `healthy` antes de iniciar.

Essa dependência ajuda a organizar a inicialização dos serviços, mas não substitui a resolução DNS nem o tratamento de eventuais falhas de comunicação durante a execução.

## 13. Validação e diagnóstico

Após modificar a configuração do NGINX, é importante verificar se o arquivo está sintaticamente correto e se o serviço está funcionando.

### 13.1. Validar a configuração

Execute:

```powershell
docker compose exec frontend nginx -t
```

Esse comando solicita ao NGINX que valide os arquivos de configuração carregados.

Uma configuração válida apresenta mensagens semelhantes a:

```text
syntax is ok
test is successful
```

### 13.2. Consultar os logs

Para acompanhar os logs do serviço frontend:

```powershell
docker compose logs -f frontend
```

Esse comando permite observar mensagens de inicialização e erros registrados pelo container.

### 13.3. Reconstruir o frontend

Quando o arquivo `default.conf` for alterado, reconstrua e inicialize o serviço:

```powershell
docker compose up -d --build frontend
```

Isso permite incorporar a nova configuração à imagem do frontend.

### 13.4. Testar o acesso

Com os containers em execução, acesse:

```text
http://localhost:8080
```

Também é possível testar a rota de saúde:

```text
http://localhost:8080/health
```

Para testar `/create`, deve ser utilizada a chamada HTTP com o método e o corpo esperados pelo endpoint Flask, e não apenas uma navegação comum pelo navegador.

Para acompanhar as respostas HTTP, também podem ser utilizadas ferramentas como `curl`, Postman ou Insomnia.

### 13.5. Problemas comuns

| Problema | Possível causa | Verificação |
|---|---|---|
| Erro `502 Bad Gateway` | NGINX não conseguiu se comunicar com o backend. | Verificar se o backend está em execução e saudável. |
| Erro de resolução do host `backend` | Problema de DNS ou de conectividade na rede Docker. | Conferir a rede e a configuração `resolver`. |
| Erro `404` em uma rota React | Fallback não configurado corretamente ou arquivo `index.html` ausente. | Conferir `root`, `index` e `try_files`. |
| Erro ao acessar `/create` | Problema no endpoint, método HTTP, corpo da requisição ou comunicação com Flask. | Conferir os logs do frontend e backend. |
| Configuração inválida | Erro de sintaxe no `default.conf`. | Executar `nginx -t`. |

## 14. Diferença entre o NGINX do frontend e o NGINX da documentação

O projeto utiliza NGINX em dois contextos distintos.

| Característica | NGINX do frontend | NGINX da documentação |
|---|---|---|
| Finalidade | Servir React e encaminhar chamadas à API | Servir documentação MkDocs |
| Conteúdo | Arquivos estáticos do React | Arquivos HTML gerados pelo MkDocs |
| Proxy para Flask | Sim | Não |
| Porta interna | 80 | 80 |
| Porta publicada | 8080 | 8081 |
| Configuração | `frontend/default.conf` | `docs/docs-nginx.conf` |

Embora utilizem a mesma tecnologia, os dois servidores possuem finalidades diferentes e são executados em containers independentes.

## 15. Considerações finais

O NGINX desempenha um papel importante na arquitetura do Guess Game porque centraliza o acesso externo à aplicação.

No frontend, ele possui duas responsabilidades principais:

1. Disponibilizar os arquivos estáticos gerados pelo React.
2. Encaminhar as requisições destinadas à API para o backend Flask.

A configuração utiliza o DNS interno do Docker para localizar o serviço backend, um grupo `upstream` para organizar o destino das chamadas e regras `location` para separar as requisições da API das requisições do frontend.

As regras específicas para `/create`, `/guess/` e `/health` garantem o encaminhamento das chamadas ao Flask, enquanto a diretiva `try_files` permite que o React controle suas próprias rotas.

Essa organização separa as responsabilidades dos serviços e permite que o navegador acesse a aplicação por um único endereço, sem precisar conhecer os endereços internos dos containers.