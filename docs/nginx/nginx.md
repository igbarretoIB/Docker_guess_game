# NGINX — Guia Completo de Instalação, Configuração e Administração

**Tecnologia:** NGINX  
**Versão utilizada:** 1.30.8  
**Ambiente inicial:** Windows PowerShell 5.1  
**Aplicação:** Servidor Web, Reverse Proxy, Load Balancer e Roteador de Aplicações

---

# 1. Introdução ao NGINX

## 1.1. O que é NGINX?

NGINX (pronuncia-se *Engine X*) é um software de infraestrutura utilizado para disponibilizar aplicações e conteúdos pela rede.

Originalmente desenvolvido como servidor HTTP, tornou-se uma das principais soluções para gerenciamento de tráfego de aplicações web.

O NGINX pode atuar em diferentes funções:

- **Web Server:** disponibilizar páginas HTML, CSS, JavaScript, imagens e outros arquivos estáticos.
- **Reverse Proxy:** receber requisições dos clientes e encaminhá-las para aplicações internas.
- **Load Balancer:** distribuir requisições entre múltiplas instâncias de uma aplicação.
- **Application Router:** direcionar requisições para diferentes aplicações de acordo com domínio, caminho ou outras condições.
- **SSL/TLS Termination:** gerenciar certificados e conexões HTTPS.
- **Content Cache:** armazenar temporariamente respostas para reduzir o processamento das aplicações.
- **Security Gateway:** aplicar controles de acesso, limites de requisições e regras de segurança.

O NGINX trabalha com uma arquitetura orientada a eventos, permitindo atender muitas conexões utilizando relativamente poucos processos.

## 1.2. Como funciona?

Uma aplicação web tradicional pode ser acessada diretamente pelo cliente:

```text
Cliente
   |
   | HTTP Request
   v
Aplicação Web
   |
   | HTTP Response
   v
Cliente
```

Entretanto, em arquiteturas mais organizadas, o cliente não precisa acessar diretamente a aplicação.

O NGINX fica na frente dos serviços:

```text
                 INTERNET
                     |
                     |
                  CLIENTE
                     |
                     | HTTP / HTTPS
                     v
              +-------------+
              |    NGINX    |
              | Reverse     |
              | Proxy       |
              +-------------+
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Airflow      Dash      MkDocs
       :8080        :8050      :8008
```

Nesse modelo:

1. O cliente solicita uma página.
2. O NGINX recebe a requisição.
3. Analisa o domínio, a porta e o caminho solicitado.
4. Identifica qual aplicação deve receber a requisição.
5. Encaminha a solicitação ao serviço correspondente.
6. Recebe a resposta da aplicação.
7. Entrega a resposta ao cliente.

O cliente normalmente conhece apenas o endereço do NGINX, não os endereços internos das aplicações.

## 1.3. NGINX versus servidor de aplicação

É importante entender que NGINX e servidores de aplicação possuem responsabilidades diferentes.

| Tecnologia | Responsabilidade |
|---|---|
| NGINX | Recepção e roteamento de requisições HTTP |
| Gunicorn | Servir aplicações Python WSGI |
| Uvicorn | Servir aplicações Python ASGI |
| Flask | Framework para aplicações web |
| FastAPI | Framework para APIs |
| Dash | Construção de dashboards interativos |
| Apache Airflow | Orquestração de workflows |
| MkDocs/Zensical | Construção de documentação estática |
| Docker | Empacotamento e execução de aplicações |

O NGINX não substitui o Airflow, o Dash ou o Flask.

Ele trabalha na camada de infraestrutura, controlando como os usuários chegam até essas aplicações.

---

# 2. Arquitetura interna do NGINX

## 2.1. Master Process

O Master Process é o processo principal do NGINX.

Suas responsabilidades são:

- Ler o arquivo de configuração.
- Validar as diretivas.
- Iniciar os processos workers.
- Controlar os workers.
- Receber sinais administrativos.
- Recarregar configurações.

O Master Process não é responsável pelo processamento normal das requisições HTTP.

## 2.2. Worker Process

Os Workers são os processos responsáveis por atender às conexões dos clientes.

Suas responsabilidades incluem:

- Receber conexões.
- Processar requisições HTTP.
- Entregar arquivos estáticos.
- Encaminhar requisições para aplicações.
- Retornar respostas aos clientes.

Representação:

```text
                 NGINX
                   |
             MASTER PROCESS
                   |
          Gerenciamento interno
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
    WORKER 1    WORKER 2    WORKER 3
       |           |           |
       +-----------+-----------+
                   |
             Requisições HTTP
```

Em Linux, é comum configurar um worker por núcleo de CPU:

```nginx
worker_processes auto;
```

No Windows, existem limitações importantes: a documentação oficial classifica a versão Windows como beta e informa que, embora vários workers possam ser iniciados, apenas um efetivamente executa o trabalho.

Portanto, não devemos interpretar a quantidade de processos Windows como uma medida de paralelismo equivalente à de uma instalação Linux.

## 2.3. Como identificar os processos no Windows?

Execute:

```powershell
tasklist /fi "imagename eq nginx.exe"
```

Para visualizar a relação entre processos:

```powershell
Get-CimInstance Win32_Process -Filter "Name = 'nginx.exe'" |
Select-Object ProcessId, ParentProcessId, ExecutablePath, CommandLine |
Format-Table -AutoSize
```

Exemplo:

```text
ProcessId    ParentProcessId
---------    ---------------
7128         34420
34240        7128
```

A interpretação é:

- PID 7128: Master Process.
- PID 34240: Worker Process.
- ParentProcessId: identifica o processo pai.

---

# 3. Instalação e estrutura de diretórios

## 3.1. Estrutura utilizada

A instalação atual está localizada em:

```text
C:\Users\Pichau\Documents\nginx\nginx-1.30.8\nginx-1.30.8
```

Uma estrutura típica do NGINX é:

```text
nginx-1.30.8/
│
├── conf/
│   ├── nginx.conf
│   ├── mime.types
│   └── ...
│
├── contrib/
│
├── docs/
│
├── html/
│   ├── index.html
│   └── ...
│
├── logs/
│   ├── access.log
│   └── error.log
│
├── temp/
│
└── nginx.exe
```

### Principais diretórios

| Diretório | Responsabilidade |
|---|---|
| `conf/` | Arquivos de configuração |
| `html/` | Conteúdo estático padrão |
| `logs/` | Logs de acesso e erros |
| `temp/` | Arquivos temporários |
| `nginx.exe` | Executável principal |

O arquivo mais importante é:

```text
conf/nginx.conf
```

É nele que definimos como o servidor deve trabalhar.

## 3.2. Entrar no diretório de instalação

Abra o PowerShell:

```powershell
cd C:\Users\Pichau\Documents\nginx\nginx-1.30.8\nginx-1.30.8
```

Confira o conteúdo:

```powershell
Get-ChildItem
```

Ou:

```powershell
ls
```

**Atenção:** no PowerShell, comandos localizados no diretório atual precisam ser chamados explicitamente com `.\`.

Por exemplo:

```powershell
.\nginx.exe
```

Não confunda:

```powershell
nginx-1.30.8>tasklist
```

com:

```powershell
tasklist
```

O primeiro exemplo contém um texto de prompt que não faz parte do comando.

---

# 4. Iniciando e administrando o NGINX

## 4.1. Testar a configuração antes de iniciar

Sempre que possível, valide o arquivo de configuração antes de iniciar ou recarregar o servidor.

Comando:

```powershell
.\nginx.exe -t
```

Resultado esperado:

```text
nginx: the configuration file .../conf/nginx.conf syntax is ok

nginx: configuration file .../conf/nginx.conf test is successful
```

O que acontece?

1. O NGINX localiza o arquivo de configuração.
2. Interpreta as diretivas.
3. Verifica a sintaxe.
4. Verifica se consegue abrir os arquivos referenciados.
5. Informa se a configuração pode ser utilizada.

**Importante:** o parâmetro `-t` não inicia o servidor. Ele apenas valida a configuração.

## 4.2. Iniciar o NGINX

Comando:

```powershell
.\nginx.exe
```

No Windows, o executável inicia o servidor em segundo plano.

Também é possível utilizar:

```powershell
start nginx
```

Entretanto, no PowerShell, prefira:

```powershell
.\nginx.exe
```

Evite executar o comando repetidamente, pois isso pode iniciar instâncias adicionais.

## 4.3. Verificar se o NGINX está executando

```powershell
tasklist /fi "imagename eq nginx.exe"
```

Resultado esperado:

```text
Nome da imagem     PID
=================  =====
nginx.exe          7128
nginx.exe          34240
```

Em uma instalação Windows normal, geralmente aparecerão o Master e o Worker.

## 4.4. Verificar a porta de comunicação

O NGINX utiliza a porta 80 por padrão para HTTP.

Execute:

```powershell
netstat -ano | findstr ":80"
```

Resultado esperado:

```text
TCP    0.0.0.0:80    0.0.0.0:0    LISTENING    34240
```

Interpretação:

| Campo | Significado |
|---|---|
| TCP | Protocolo de transporte |
| 0.0.0.0:80 | Porta 80 em todas as interfaces IPv4 |
| 0.0.0.0:0 | Destino ainda não conectado |
| LISTENING | Processo aguardando conexões |
| 34240 | PID associado ao socket |

O estado `LISTENING` significa que existe um processo aguardando conexões naquela porta.

## 4.5. Testar o servidor pelo navegador

Acesse:

```text
http://localhost
```

Ou:

```text
http://127.0.0.1
```

O resultado esperado é a página padrão:

```text
Welcome to nginx!
```

Isso demonstra que:

- O processo está ativo.
- A porta HTTP está disponível.
- O servidor consegue responder a requisições.
- A configuração básica está funcionando.

## 4.6. Testar pelo PowerShell

Utilize:

```powershell
Invoke-WebRequest http://localhost
```

Para visualizar somente o código HTTP:

```powershell
(Invoke-WebRequest http://localhost).StatusCode
```

Resultado esperado:

```text
200
```

O status HTTP 200 significa que a requisição foi processada com sucesso.

Outra alternativa:

```powershell
curl.exe -I http://localhost
```

Resultado esperado:

```text
HTTP/1.1 200 OK
Server: nginx/1.30.8
Content-Type: text/html
```

O `-I` solicita apenas os cabeçalhos HTTP.

## 4.7. Recarregar a configuração

Imagine que você alterou o arquivo `nginx.conf`.

O NGINX não aplica automaticamente as alterações.

Primeiro, valide:

```powershell
.\nginx.exe -t
```

Depois, recarregue:

```powershell
.\nginx.exe -s reload
```

O que acontece?

1. O Master Process recebe a solicitação de reload.
2. O NGINX verifica a nova configuração.
3. Se estiver correta, inicia os novos workers com a configuração atualizada.
4. Os workers antigos deixam de receber novas conexões.
5. As conexões existentes são finalizadas de forma gradual.

Esse procedimento é conhecido como **graceful reload**.

Se a configuração estiver incorreta, o NGINX mantém a configuração anterior em funcionamento.

## 4.8. Encerrar o servidor

Existem duas formas principais.

### Encerramento imediato

```powershell
.\nginx.exe -s stop
```

O NGINX realiza um encerramento rápido.

### Encerramento gradual

```powershell
.\nginx.exe -s quit
```

O NGINX deixa de aceitar novas conexões e permite que as requisições em andamento terminem.

A diferença é importante:

| Comando | Comportamento |
|---|---|
| `-s stop` | Encerramento rápido |
| `-s quit` | Encerramento gradual |
| `-s reload` | Recarregamento da configuração |
| `-s reopen` | Reabertura dos arquivos de log |

## 4.9. Encerrar processos manualmente

Caso seja necessário limpar processos travados:

```powershell
Stop-Process -Name nginx -Force
```

Verifique:

```powershell
tasklist /fi "imagename eq nginx.exe"
```

O resultado esperado, quando todos foram encerrados, é:

```text
INFORMAÇÕES: nenhuma tarefa em execução correspondente aos critérios especificados.
```

**Atenção:** esse comando força o encerramento de todas as instâncias `nginx.exe` do usuário, não apenas de uma instância específica. Utilize somente quando necessário.

## 4.10. Principais parâmetros do executável

| Comando | Função |
|---|---|
| `.\nginx.exe` | Inicia o servidor |
| `.\nginx.exe -t` | Testa a configuração |
| `.\nginx.exe -T` | Testa e imprime a configuração |
| `.\nginx.exe -v` | Exibe a versão |
| `.\nginx.exe -V` | Exibe versão e parâmetros de compilação |
| `.\nginx.exe -h` | Exibe ajuda |
| `.\nginx.exe -s start` | Não é um sinal válido |
| `.\nginx.exe -s stop` | Encerra rapidamente |
| `.\nginx.exe -s quit` | Encerra gradualmente |
| `.\nginx.exe -s reload` | Recarrega configuração |
| `.\nginx.exe -s reopen` | Reabre logs |

O parâmetro `-s` trabalha com sinais administrativos. `start` não é um sinal válido.

---

# 5. Entendendo o arquivo nginx.conf

## 5.1. O que é nginx.conf?

O `nginx.conf` é o arquivo central de configuração do servidor.

É nele que definimos:

- Portas.
- Domínios.
- Diretórios.
- Aplicações.
- Regras de roteamento.
- Balanceamento de carga.
- Logs.
- Segurança.
- Compressão.
- Cache.
- Configurações de proxy.

Localização da instalação atual:

```text
C:/Users/Pichau/Documents/nginx/nginx-1.30.8/nginx-1.30.8/conf/nginx.conf
```

Para abrir pelo PowerShell:

```powershell
notepad .\conf\nginx.conf
```

## 5.2. Estrutura hierárquica

O NGINX organiza as configurações em contextos.

```text
main
│
├── events
│
└── http
    │
    ├── upstream
    │
    ├── server
    │   │
    │   ├── location
    │   ├── location
    │   └── location
    │
    └── server
        │
        ├── location
        └── location
```

### Contexto main

É o contexto principal.

Nele configuramos parâmetros globais:

```nginx
worker_processes  1;
```

### Contexto events

Configura parâmetros relacionados ao processamento de conexões.

```nginx
events {
    worker_connections 1024;
}
```

### Contexto http

Concentra as configurações HTTP:

```nginx
http {
    include mime.types;
    default_type application/octet-stream;
}
```

### Contexto server

Representa um servidor virtual.

```nginx
server {
    listen 80;
    server_name localhost;
}
```

### Contexto location

Define regras para caminhos específicos.

```nginx
location / {
    root html;
    index index.html;
}
```

## 5.3. Entendendo as principais diretivas

| Diretiva | Responsabilidade |
|---|---|
| `worker_processes` | Define quantidade de workers |
| `worker_connections` | Define limite de conexões por worker |
| `listen` | Define porta e endereço de escuta |
| `server_name` | Define domínio associado ao servidor |
| `location` | Define regras de seleção de caminhos |
| `root` | Define diretório de arquivos |
| `index` | Define arquivos iniciais |
| `proxy_pass` | Encaminha requisições para outra aplicação |
| `upstream` | Define grupo de servidores |
| `access_log` | Define log de acesso |
| `error_log` | Define log de erros |
| `return` | Retorna resposta ou redirecionamento |
| `try_files` | Verifica a existência de arquivos |
| `include` | Importa outro arquivo de configuração |

## 5.4. Regras de sintaxe

Toda diretiva simples termina com ponto e vírgula:

```nginx
listen 80;
server_name localhost;
```

Os blocos utilizam chaves:

```nginx
server {
    listen 80;

    location / {
        root html;
    }
}
```

Comentários começam com `#`:

```nginx
# Configuração do servidor HTTP
listen 80;
```

Um erro comum é esquecer o ponto e vírgula.

Exemplo incorreto:

```nginx
listen 80
server_name localhost;
```

Exemplo correto:

```nginx
listen 80;
server_name localhost;
```

---

# 6. Principais funcionalidades do NGINX

O NGINX possui diferentes funcionalidades que podem ser utilizadas individualmente ou em conjunto.

| Funcionalidade | Objetivo |
|---|---|
| Static Web Server | Entregar arquivos estáticos |
| Reverse Proxy | Encaminhar requisições |
| Load Balancer | Distribuir tráfego |
| Virtual Hosting | Hospedar múltiplos domínios |
| URL Routing | Direcionar caminhos |
| HTTPS/TLS | Proteger comunicação |
| Compression | Reduzir tamanho das respostas |
| Caching | Armazenar respostas |
| Access Control | Controlar acesso |
| Rate Limiting | Limitar frequência de requisições |
| Logging | Registrar operações |
| Redirects | Redirecionar URLs |

A seguir, vamos implementar cada uma dessas funcionalidades.

---

# 7. NGINX como servidor de sites estáticos

## 7.1. O que é um site estático?

Um site estático é composto por arquivos que podem ser entregues diretamente ao navegador.

Exemplos:

- HTML.
- CSS.
- JavaScript.
- Imagens.
- Fontes.
- Documentação gerada por MkDocs ou Zensical.

O NGINX não precisa executar Python para disponibilizar esses arquivos.

Ele simplesmente lê os arquivos do disco e entrega seus conteúdos ao cliente.

## 7.2. Criando o primeiro site

Vamos criar uma estrutura independente da instalação:

```text
C:/
└── nginx-sites/
    │
    └── meu-site/
        ├── index.html
        ├── css/
        │   └── style.css
        └── images/
            └── logo.png
```

Crie os diretórios:

```powershell
New-Item -ItemType Directory -Force C:\nginx-sites\meu-site\css
New-Item -ItemType Directory -Force C:\nginx-sites\meu-site\images
```

Crie o arquivo HTML:

```powershell
@'
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Meu primeiro site NGINX</title>
    <link rel="stylesheet" href="/css/style.css">
</head>
<body>
    <h1>Servidor NGINX funcionando!</h1>
    <p>Meu primeiro site estático.</p>
</body>
</html>
'@ | Set-Content -Encoding UTF8 C:\nginx-sites\meu-site\index.html
```

Crie o CSS:

```powershell
@'
body {
    font-family: Arial, sans-serif;
    background: #111827;
    color: white;
    padding: 50px;
}

h1 {
    color: #38bdf8;
}
'@ | Set-Content -Encoding UTF8 C:\nginx-sites\meu-site\css\style.css
```

## 7.3. Configurando o servidor estático

Abra:

```powershell
notepad .\conf\nginx.conf
```

Dentro do contexto `http`, configure:

```nginx
server {
    listen 80;
    server_name localhost;

    root C:/nginx-sites/meu-site;
    index index.html;

    location / {
        try_files $uri $uri/ =404;
    }
}
```

Atenção: o bloco `server` deve ficar dentro de `http`.

## 7.4. Entendendo as diretivas

```nginx
listen 80;
```

O servidor recebe conexões HTTP na porta 80.

```nginx
server_name localhost;
```

Associa esse servidor ao domínio local.

```nginx
root C:/nginx-sites/meu-site;
```

Define onde os arquivos estão armazenados.

```nginx
index index.html;
```

Define qual arquivo será apresentado quando o usuário acessar o diretório.

```nginx
try_files $uri $uri/ =404;
```

Verifica:

1. Se o arquivo solicitado existe.
2. Se existe um diretório correspondente.
3. Se nenhum deles existir, retorna HTTP 404.

## 7.5. Testando

Valide:

```powershell
.\nginx.exe -t
```

Recarregue:

```powershell
.\nginx.exe -s reload
```

Acesse:

```text
http://localhost
```

Resultado esperado:

```text
Servidor NGINX funcionando!

Meu primeiro site estático.
```

Teste também:

```text
http://localhost/css/style.css
```

O navegador deverá apresentar o conteúdo do CSS.

## 7.6. Como funciona a entrega de arquivos?

Imagine uma solicitação:

```text
GET /css/style.css HTTP/1.1
```

O NGINX combina o caminho solicitado com a diretiva `root`:

```text
C:/nginx-sites/meu-site
+
/css/style.css
```

Resultado:

```text
C:/nginx-sites/meu-site/css/style.css
```

Se o arquivo existir, ele será entregue.

Se não existir, a configuração apresentada retornará HTTP 404.

## 7.7. Diferença entre root e alias

As diretivas `root` e `alias` são utilizadas para mapear URLs para diretórios.

Exemplo com root:

```nginx
location /images/ {
    root C:/nginx-sites;
}
```

Solicitação:

```text
/images/logo.png
```

Arquivo procurado:

```text
C:/nginx-sites/images/logo.png
```

Exemplo com alias:

```nginx
location /images/ {
    alias C:/nginx-sites/meu-site/images/;
}
```

Solicitação:

```text
/images/logo.png
```

Arquivo procurado:

```text
C:/nginx-sites/meu-site/images/logo.png
```

A diferença principal é que `root` acrescenta o URI ao caminho-base, enquanto `alias` substitui o prefixo correspondente ao `location`.

## 7.8. Aplicações SPA

Aplicações construídas com React, Vue ou Angular podem utilizar roteamento no navegador.

Nesse caso, uma rota como:

```text
/dashboard
```

pode não corresponder a um arquivo físico.

Uma configuração comum é:

```nginx
location / {
    try_files $uri $uri/ /index.html;
}
```

Assim, quando o arquivo solicitado não existir, o NGINX entrega o `index.html`, deixando a aplicação JavaScript resolver a rota.

**Importante:** essa configuração deve ser utilizada para aplicações SPA. Não é necessário utilizá-la em todo site estático.

---

# 8. NGINX como Reverse Proxy

## 8.1. O que é Reverse Proxy?

Reverse Proxy é uma arquitetura em que um servidor intermediário recebe requisições dos clientes e encaminha essas requisições para aplicações internas.

O cliente não acessa diretamente a aplicação.

Arquitetura:

```text
               CLIENTE
                   |
                   | HTTP
                   v
             +-----------+
             |   NGINX   |
             |  :80      |
             +-----------+
                   |
                   | Proxy HTTP
                   v
             +-----------+
             | Aplicação |
             |  :8080    |
             +-----------+
```

Exemplo:

- NGINX: porta 80.
- Aplicação Python: porta 8080.

O usuário acessa:

```text
http://localhost
```

O NGINX encaminha a requisição para:

```text
http://127.0.0.1:8080
```

## 8.2. Criando uma aplicação de teste

Vamos utilizar um servidor HTTP simples do Python.

Abra outro PowerShell:

```powershell
New-Item -ItemType Directory -Force C:\nginx-sites\backend
```

Crie um arquivo:

```powershell
@'
<!DOCTYPE html>
<html>
<head>
    <title>Backend Python</title>
</head>
<body>
    <h1>Resposta da aplicação Python</h1>
    <p>Esta página foi entregue pelo backend.</p>
</body>
</html>
'@ | Set-Content -Encoding UTF8 C:\nginx-sites\backend\index.html
```

Entre na pasta:

```powershell
cd C:\nginx-sites\backend
```

Inicie o servidor:

```powershell
python -m http.server 8080
```

Agora temos:

```text
Python HTTP Server: http://localhost:8080
```

Teste diretamente no navegador.

## 8.3. Configurando o Reverse Proxy

No `nginx.conf`, configure:

```nginx
server {
    listen 80;
    server_name localhost;

    location / {
        proxy_pass http://127.0.0.1:8080;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## 8.4. Entendendo as diretivas

### proxy_pass

```nginx
proxy_pass http://127.0.0.1:8080;
```

Encaminha a requisição para o backend.

### Host

```nginx
proxy_set_header Host $host;
```

Encaminha o domínio original solicitado pelo cliente.

### X-Real-IP

```nginx
proxy_set_header X-Real-IP $remote_addr;
```

Encaminha o endereço IP do cliente.

### X-Forwarded-For

```nginx
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
```

Mantém a cadeia de IPs encaminhados pelos proxies.

### X-Forwarded-Proto

```nginx
proxy_set_header X-Forwarded-Proto $scheme;
```

Informa se o cliente utilizou HTTP ou HTTPS na conexão com o NGINX.

Esses cabeçalhos são importantes para aplicações que precisam identificar o endereço original do cliente ou construir URLs corretamente.

## 8.5. Testando o Reverse Proxy

Valide:

```powershell
.\nginx.exe -t
```

Recarregue:

```powershell
.\nginx.exe -s reload
```

Acesse:

```text
http://localhost
```

O navegador deverá apresentar:

```text
Resposta da aplicação Python

Esta página foi entregue pelo backend.
```

Observe a diferença:

| Acesso | Resultado |
|---|---|
| `localhost:8080` | Acesso direto ao Python |
| `localhost:80` | Acesso através do NGINX |

O NGINX está intermediando a comunicação.

---

# 9. NGINX como roteador de aplicações

## 9.1. O que é Application Routing?

É a utilização do NGINX para encaminhar requisições para diferentes aplicações com base em regras.

Uma única instância pode atender diversas aplicações.

Exemplo:

```text
                  CLIENTE
                     |
                     v
              +-------------+
              |    NGINX    |
              |    :80      |
              +-------------+
                     |
        +------------+------------+
        |            |            |
        v            v            v
     /airflow      /dash        /docs
        |            |            |
        v            v            v
     Airflow        Dash       MkDocs
      :8080         :8050       :8008
```

O cliente utiliza um único ponto de entrada.

## 9.2. Roteamento por caminho

Uma configuração de exemplo:

```nginx
server {
    listen 80;
    server_name localhost;

    location /airflow/ {
        proxy_pass http://127.0.0.1:8080/;
    }

    location /dash/ {
        proxy_pass http://127.0.0.1:8050/;
    }

    location /docs/ {
        proxy_pass http://127.0.0.1:8008/;
    }
}
```

Os endereços serão:

```text
http://localhost/airflow/
http://localhost/dash/
http://localhost/docs/
```

Cada caminho aponta para uma aplicação diferente.

**Atenção:** as portas são exemplos. Substitua pelos endereços e portas reais das suas aplicações.

## 9.3. Como o NGINX escolhe o destino?

Quando recebe:

```text
GET /airflow/
```

O NGINX verifica os blocos `location`.

Encontra:

```nginx
location /airflow/
```

E encaminha a requisição para:

```text
http://127.0.0.1:8080/
```

Nesse exemplo, a barra final de `proxy_pass` faz com que o prefixo `/airflow/` seja substituído pelo caminho `/`.

## 9.4. A importância da barra final

Considere duas configurações diferentes.

Primeira:

```nginx
location /airflow/ {
    proxy_pass http://127.0.0.1:8080/;
}
```

Segunda:

```nginx
location /airflow/ {
    proxy_pass http://127.0.0.1:8080;
}
```

Para uma requisição:

```text
/airflow/admin
```

Os caminhos encaminhados serão diferentes:

| Configuração | Caminho encaminhado |
|---|---|
| `proxy_pass ...:8080/` | `/admin` |
| `proxy_pass ...:8080` | `/airflow/admin` |

Esse comportamento é muito importante ao publicar aplicações em subcaminhos.

## 9.5. Roteamento por domínio

Outra possibilidade é utilizar subdomínios.

Exemplo:

```text
airflow.exemplo.local
dash.exemplo.local
docs.exemplo.local
```

Configuração:

```nginx
server {
    listen 80;
    server_name airflow.exemplo.local;

    location / {
        proxy_pass http://127.0.0.1:8080;
    }
}

server {
    listen 80;
    server_name dash.exemplo.local;

    location / {
        proxy_pass http://127.0.0.1:8050;
    }
}

server {
    listen 80;
    server_name docs.exemplo.local;

    location / {
        proxy_pass http://127.0.0.1:8008;
    }
}
```

Cada bloco `server` representa um servidor virtual.

Para testar localmente, é necessário configurar os nomes no arquivo `hosts` do Windows ou utilizar um DNS que resolva esses domínios.

Arquivo:

```text
C:\Windows\System32\drivers\etc\hosts
```

Exemplo:

```text
127.0.0.1 airflow.exemplo.local
127.0.0.1 dash.exemplo.local
127.0.0.1 docs.exemplo.local
```

Execute o editor como administrador para alterar esse arquivo.

## 9.6. Roteamento para Airflow, Dash e Zensical

Uma arquitetura possível para o ambiente de desenvolvimento:

```text
                       NGINX
                         |
                         | Porta 80
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       Airflow          Dash          Zensical
       :8080            :8050          :8008
          |              |              |
          v              v              v
       Scheduler       Gunicorn       Static HTML
       Webserver       /Dash App      /Docs
```

Observações importantes:

**Airflow**

- Configure o endereço externo e o tratamento de proxy conforme a versão do Airflow.
- O backend deve confiar apenas nos proxies apropriados.
- Pode ser necessário configurar `base_url`, `ProxyFix` e os cabeçalhos encaminhados.
- Se utilizar autenticação, preserve o fluxo de autenticação e cookies.

**Dash**

- Aplicações Dash publicadas em subcaminhos podem precisar de `requests_pathname_prefix` e `routes_pathname_prefix`.
- Verifique também o suporte a WebSocket se a aplicação utilizar recursos que dependam dele.

**MkDocs/Zensical**

- São ferramentas que geram sites estáticos.
- O NGINX pode entregar diretamente os arquivos gerados.
- Para isso, normalmente não é necessário manter um servidor Python ativo.

Essa última alternativa é especialmente interessante: gerar a documentação uma vez e deixar o NGINX servir o resultado.

---

# 10. NGINX como Load Balancer

## 10.1. O que é Load Balancing?

Load Balancing é a distribuição de requisições entre múltiplas instâncias de uma aplicação.

Em vez de concentrar todo o tráfego em um único servidor, o NGINX distribui as solicitações entre diferentes backends.

Arquitetura:

```text
                    CLIENTES
                        |
                        v
                 +-------------+
                 |    NGINX    |
                 | LoadBalancer|
                 +-------------+
                        |
                 Grupo upstream
                        |
            +-----------+-----------+
            |           |           |
            v           v           v
         SERVER 1    SERVER 2    SERVER 3
          :9001       :9002       :9003
            |           |           |
            v           v           v
          APP 1       APP 2       APP 3
```

Benefícios:

- Distribuição de carga.
- Melhor aproveitamento de recursos.
- Maior capacidade de atendimento.
- Possibilidade de manutenção individual de instâncias.
- Tolerância a falhas dentro de determinados limites.

## 10.2. Conceito de upstream

No NGINX, utilizamos o bloco `upstream` para declarar um grupo de servidores.

Exemplo:

```nginx
upstream backend_apps {
    server 127.0.0.1:9001;
    server 127.0.0.1:9002;
    server 127.0.0.1:9003;
}
```

Esse grupo representa três instâncias de uma mesma aplicação.

Depois, podemos encaminhar as requisições:

```nginx
server {
    listen 80;

    location / {
        proxy_pass http://backend_apps;
    }
}
```

O NGINX selecionará uma das instâncias disponíveis de acordo com o algoritmo configurado.

## 10.3. Algoritmo Round Robin

É o método padrão.

As requisições são distribuídas sequencialmente entre os servidores.

Configuração:

```nginx
upstream backend_apps {
    server 127.0.0.1:9001;
    server 127.0.0.1:9002;
    server 127.0.0.1:9003;
}
```

Comportamento ilustrativo:

```text
Requisição 1 → SERVER 1
Requisição 2 → SERVER 2
Requisição 3 → SERVER 3
Requisição 4 → SERVER 1
Requisição 5 → SERVER 2
Requisição 6 → SERVER 3
```

É uma boa opção quando as instâncias possuem capacidades semelhantes.

## 10.4. Algoritmo Least Connections

Distribui a próxima requisição para o servidor com menos conexões ativas.

Configuração:

```nginx
upstream backend_apps {
    least_conn;

    server 127.0.0.1:9001;
    server 127.0.0.1:9002;
    server 127.0.0.1:9003;
}
```

Exemplo:

```text
SERVER 1 → 10 conexões
SERVER 2 → 4 conexões
SERVER 3 → 7 conexões
```

A próxima conexão será direcionada preferencialmente ao SERVER 2.

É interessante quando as requisições possuem tempos de processamento diferentes.

## 10.5. Algoritmo IP Hash

Utiliza o endereço IP do cliente para selecionar o servidor.

Configuração:

```nginx
upstream backend_apps {
    ip_hash;

    server 127.0.0.1:9001;
    server 127.0.0.1:9002;
    server 127.0.0.1:9003;
}
```

O objetivo é fazer com que um cliente seja direcionado preferencialmente para a mesma instância.

Isso pode ser útil em aplicações que mantêm estado local de sessão.

Entretanto, IP Hash não substitui uma arquitetura adequada de sessões compartilhadas. Clientes atrás do mesmo NAT podem compartilhar o endereço IP e gerar concentração de tráfego.

## 10.6. Pesos diferentes

É possível atribuir pesos aos servidores.

```nginx
upstream backend_apps {
    server 127.0.0.1:9001 weight=3;
    server 127.0.0.1:9002 weight=2;
    server 127.0.0.1:9003 weight=1;
}
```

Em um ciclo de distribuição proporcional, o servidor 9001 recebe aproximadamente três vezes o peso do servidor 9003.

Isso permite considerar diferenças de capacidade entre máquinas.

## 10.7. Configurações de disponibilidade

O NGINX permite configurar parâmetros como:

```nginx
upstream backend_apps {
    server 127.0.0.1:9001 max_fails=3 fail_timeout=10s;
    server 127.0.0.1:9002 max_fails=3 fail_timeout=10s;
}
```

Significado:

- `max_fails`: número de tentativas malsucedidas considerado para a indisponibilidade.
- `fail_timeout`: janela de tempo para contabilizar falhas e período em que o servidor pode ser considerado indisponível.

Na edição open source, esse mecanismo é baseado em falhas observadas durante o tráfego (passive health checks).

Health checks ativos, que verificam continuamente a disponibilidade mesmo sem requisições de clientes, são um recurso associado ao NGINX Plus.

## 10.8. Criando um Load Balancer na prática

Vamos executar três backends locais para visualizar o funcionamento.

Crie três diretórios:

```powershell
New-Item -ItemType Directory -Force C:\nginx-sites\server1
New-Item -ItemType Directory -Force C:\nginx-sites\server2
New-Item -ItemType Directory -Force C:\nginx-sites\server3
```

Crie páginas diferentes:

```powershell
"Resposta do SERVER 1" | Set-Content C:\nginx-sites\server1\index.html
"Resposta do SERVER 2" | Set-Content C:\nginx-sites\server2\index.html
"Resposta do SERVER 3" | Set-Content C:\nginx-sites\server3\index.html
```

Abra três terminais PowerShell independentes.

No primeiro:

```powershell
cd C:\nginx-sites\server1
python -m http.server 9001
```

No segundo:

```powershell
cd C:\nginx-sites\server2
python -m http.server 9002
```

No terceiro:

```powershell
cd C:\nginx-sites\server3
python -m http.server 9003
```

Agora temos:

| Backend | Porta |
|---|---:|
| SERVER 1 | 9001 |
| SERVER 2 | 9002 |
| SERVER 3 | 9003 |

Teste individualmente:

```powershell
Invoke-WebRequest http://localhost:9001
Invoke-WebRequest http://localhost:9002
Invoke-WebRequest http://localhost:9003
```

Cada servidor deverá retornar um conteúdo diferente.

## 10.9. Configurando o Load Balancer

No arquivo `nginx.conf`:

```nginx
worker_processes 1;

events {
    worker_connections 1024;
}

http {
    upstream backend_apps {
        server 127.0.0.1:9001;
        server 127.0.0.1:9002;
        server 127.0.0.1:9003;
    }

    server {
        listen 80;
        server_name localhost;

        location / {
            proxy_pass http://backend_apps;

            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}
```

Valide:

```powershell
.\nginx.exe -t
```

Recarregue:

```powershell
.\nginx.exe -s reload
```

Acesse:

```text
http://localhost
```

Atualize a página diversas vezes.

O conteúdo deverá alternar entre:

```text
Resposta do SERVER 1
```

```text
Resposta do SERVER 2
```

```text
Resposta do SERVER 3
```

O comportamento esperado é a distribuição Round Robin.

**Observação:** o teste com o servidor HTTP simples do Python é apenas uma demonstração. Em produção, utilize servidores de aplicação apropriados, monitore a saúde dos backends e considere sessões compartilhadas.

## 10.10. Testando a indisponibilidade de um backend

Encerre o servidor da porta 9002 com `Ctrl + C`.

Teste diretamente:

```powershell
Invoke-WebRequest http://localhost:9002
```

A conexão deverá falhar.

Depois continue acessando o NGINX.

Com a configuração apropriada de falhas e novas tentativas, ele poderá encaminhar requisições para os backends restantes.

Um exemplo:

```nginx
location / {
    proxy_pass http://backend_apps;

    proxy_next_upstream error timeout http_502 http_503 http_504;
}
```

Essa diretiva permite tentar outro servidor em determinadas situações.

**Importante:** o comportamento depende do tipo de falha, da política de retry, do método HTTP e de a resposta já ter sido enviada ao cliente. Não é garantia de repetição segura para toda operação.

---

# 11. NGINX como servidor HTTPS

## 11.1. O que é HTTPS?

HTTPS é HTTP protegido por TLS.

O NGINX pode receber conexões HTTPS, realizar a negociação TLS e encaminhar as requisições para aplicações internas por HTTP.

Arquitetura:

```text
CLIENTE
   |
   | HTTPS
   v
NGINX
   |
   | TLS Termination
   |
   | HTTP interno
   v
APLICAÇÃO
```

Essa arquitetura é conhecida como TLS Termination.

## 11.2. Configuração básica

Exemplo de configuração:

```nginx
server {
    listen 443 ssl;
    server_name exemplo.local;

    ssl_certificate C:/nginx/certs/server.crt;
    ssl_certificate_key C:/nginx/certs/server.key;

    location / {
        proxy_pass http://127.0.0.1:8080;
    }
}
```

Os arquivos de certificado e chave privada precisam existir e ser válidos.

Para um ambiente real, utilize certificados emitidos por uma autoridade confiável.

## 11.3. Redirecionar HTTP para HTTPS

```nginx
server {
    listen 80;
    server_name exemplo.local;

    return 301 https://$host$request_uri;
}
```

O código HTTP 301 indica redirecionamento permanente.

---

# 12. Compressão de conteúdo

O NGINX pode comprimir respostas utilizando Gzip.

Isso reduz a quantidade de dados transferidos pela rede.

Configuração dentro de `http`:

```nginx
gzip on;
gzip_comp_level 5;
gzip_min_length 1024;
gzip_vary on;

gzip_types
    text/plain
    text/css
    application/javascript
    application/json
    application/xml
    image/svg+xml;
```

Significado:

| Diretiva | Função |
|---|---|
| `gzip on` | Habilita compressão |
| `gzip_comp_level` | Define nível de compressão |
| `gzip_min_length` | Define tamanho mínimo |
| `gzip_vary` | Adiciona cabeçalho Vary |
| `gzip_types` | Define tipos MIME comprimidos |

Teste:

```powershell
curl.exe -I -H "Accept-Encoding: gzip" http://localhost
```

Procure:

```text
Content-Encoding: gzip
```

Nem todo tipo de arquivo precisa ser comprimido. JPEG, PNG e ZIP, por exemplo, já possuem compressão própria.

---

# 13. Cache de conteúdo

## 13.1. O que é cache?

Cache é o armazenamento temporário de respostas para evitar processamento repetido.

Imagine uma API que recebe centenas de requisições idênticas.

Sem cache:

```text
Cliente → NGINX → API
Cliente → NGINX → API
Cliente → NGINX → API
Cliente → NGINX → API
```

Com cache:

```text
Cliente → NGINX → API
                 |
                 v
               CACHE
                 |
                 v
       Respostas reutilizadas
```

## 13.2. Configurando cache de proxy

Dentro de `http`:

```nginx
proxy_cache_path C:/nginx-cache
    levels=1:2
    keys_zone=my_cache:10m
    max_size=1g
    inactive=60m;
```

No contexto `server`:

```nginx
location /api/ {
    proxy_cache my_cache;

    proxy_cache_valid 200 10m;
    proxy_cache_valid 404 1m;

    proxy_pass http://127.0.0.1:8080;
}
```

A primeira diretiva cria a zona de cache.

A segunda define como as respostas serão armazenadas e reutilizadas.

**Atenção:** cache de respostas dinâmicas exige análise cuidadosa. Não armazene indiscriminadamente respostas personalizadas, autenticadas ou sensíveis.

---

# 14. Segurança e controle de acesso

## 14.1. Restringir acesso por endereço IP

```nginx
location /admin/ {
    allow 127.0.0.1;
    deny all;

    proxy_pass http://127.0.0.1:8080;
}
```

Nesse exemplo, somente conexões locais poderão acessar `/admin/`.

Em produção, considere que o NGINX pode estar atrás de outros proxies. A identificação correta do IP original depende de uma configuração confiável de proxies.

## 14.2. Limitar quantidade de requisições

Dentro de `http`:

```nginx
limit_req_zone $binary_remote_addr
    zone=api_limit:10m
    rate=5r/s;
```

No contexto `location`:

```nginx
location /api/ {
    limit_req zone=api_limit burst=10 nodelay;

    proxy_pass http://127.0.0.1:8080;
}
```

Significado:

- `rate=5r/s`: taxa média de cinco requisições por segundo por chave.
- `burst=10`: permite uma quantidade limitada de requisições excedentes.
- `nodelay`: permite processar imediatamente as requisições dentro da tolerância configurada.

Isso ajuda a controlar picos de tráfego.

## 14.3. Adicionar cabeçalhos de segurança

Exemplo:

```nginx
add_header X-Content-Type-Options "nosniff" always;
add_header X-Frame-Options "SAMEORIGIN" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
```

Esses cabeçalhos ajudam a estabelecer políticas de segurança no navegador.

Não substituem autenticação, autorização, proteção contra vulnerabilidades da aplicação ou uma política CSP bem planejada.

---

# 15. Logs e monitoramento

## 15.1. Access Log

O Access Log registra requisições recebidas.

Exemplo:

```text
127.0.0.1 - - [26/Nov/2026:22:10:00 -0300]
"GET / HTTP/1.1" 200 615
```

Informações:

- IP do cliente.
- Data e horário.
- Método HTTP.
- Caminho solicitado.
- Versão HTTP.
- Código de resposta.
- Tamanho da resposta.

O Access Log é útil para analisar tráfego, acessos e erros.

## 15.2. Error Log

O Error Log registra problemas operacionais.

Exemplos:

- Arquivos inexistentes.
- Falha de conexão com backend.
- Problemas de permissão.
- Erros de configuração.
- Falhas de comunicação.

Localização padrão:

```text
logs/error.log
```

## 15.3. Configurar logs

Dentro de `http`:

```nginx
log_format main
    '$remote_addr - $remote_user [$time_local] '
    '"$request" $status $body_bytes_sent '
    '"$http_referer" "$http_user_agent"';

access_log logs/access.log main;
error_log logs/error.log warn;
```

Níveis do Error Log:

- `debug`
- `info`
- `notice`
- `warn`
- `error`
- `crit`
- `alert`
- `emerg`

Quanto mais detalhado o nível, maior pode ser o volume de logs.

## 15.4. Acompanhar os logs no Windows

Access Log:

```powershell
Get-Content .\logs\access.log -Wait
```

Error Log:

```powershell
Get-Content .\logs\error.log -Wait
```

Para visualizar as últimas 30 linhas:

```powershell
Get-Content .\logs\error.log -Tail 30
```

Esses comandos são muito úteis durante a configuração de aplicações.

---

# 16. Virtual Hosts

## 16.1. O que são Virtual Hosts?

Virtual Hosts permitem hospedar vários sites utilizando uma única instalação do NGINX.

A seleção pode ser feita pelo domínio solicitado.

Exemplo:

```text
site1.exemplo.local
site2.exemplo.local
site3.exemplo.local
```

Configuração:

```nginx
server {
    listen 80;
    server_name site1.exemplo.local;

    root C:/nginx-sites/site1;
    index index.html;
}

server {
    listen 80;
    server_name site2.exemplo.local;

    root C:/nginx-sites/site2;
    index index.html;
}

server {
    listen 80;
    server_name site3.exemplo.local;

    root C:/nginx-sites/site3;
    index index.html;
}
```

Cada domínio entrega arquivos de um diretório diferente.

O NGINX utiliza o cabeçalho `Host` da requisição HTTP para selecionar o servidor virtual apropriado.

---

# 17. Diretivas de redirecionamento

É possível redirecionar usuários de uma URL para outra.

## 17.1. Redirecionamento permanente

```nginx
location /antigo/ {
    return 301 /novo/;
}
```

## 17.2. Redirecionamento temporário

```nginx
location /temporario/ {
    return 302 /destino/;
}
```

## 17.3. Retornar uma resposta diretamente

```nginx
location /health {
    default_type text/plain;
    return 200 "NGINX is healthy";
}
```

Acessando:

```text
http://localhost/health
```

O navegador deverá apresentar:

```text
NGINX is healthy
```

Esse exemplo é um endpoint simples de verificação do próprio NGINX. Ele não verifica automaticamente a saúde dos backends.

---

# 18. Configuração de uma arquitetura completa

Agora vamos combinar as funcionalidades apresentadas.

Objetivo:

- Entregar um site estático.
- Encaminhar requisições para aplicações.
- Disponibilizar uma API.
- Balancear requisições entre duas instâncias.
- Registrar acessos e erros.
- Comprimir respostas.

## 18.1. Arquitetura proposta

```text
                      CLIENTE
                         |
                         v
                   +-----------+
                   |   NGINX   |
                   |    :80    |
                   +-----------+
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
       /site/          /api/        /backend/
          |              |              |
          v              v              v
      HTML/CSS         API          UPSTREAM
                                      |
                                +-----+-----+
                                |           |
                                v           v
                             SERVER 1   SERVER 2
                              :9001       :9002
```

## 18.2. Configuração completa de exemplo

O seguinte arquivo deve substituir o conteúdo de `nginx.conf` para este laboratório.

Antes de substituir, faça uma cópia do arquivo original.

```nginx
worker_processes 1;

error_log logs/error.log warn;

events {
    worker_connections 1024;
}

http {
    include mime.types;
    default_type application/octet-stream;

    log_format main
        '$remote_addr - $remote_user [$time_local] '
        '"$request" $status $body_bytes_sent '
        '"$http_referer" "$http_user_agent"';

    access_log logs/access.log main;

    sendfile on;

    keepalive_timeout 65;

    gzip on;
    gzip_min_length 1024;
    gzip_types text/plain text/css application/json application/javascript;

    upstream backend_apps {
        least_conn;

        server 127.0.0.1:9001;
        server 127.0.0.1:9002;
    }

    server {
        listen 80;
        server_name localhost;

        location / {
            root C:/nginx-sites/meu-site;
            index index.html;
            try_files $uri $uri/ =404;
        }

        location /api/ {
            proxy_pass http://127.0.0.1:8080/;

            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        location /backend/ {
            proxy_pass http://backend_apps/;

            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        location /health {
            default_type text/plain;
            return 200 "NGINX is healthy";
        }
    }
}
```

**Observação:** as aplicações nas portas 8080, 9001 e 9002 precisam estar iniciadas para que as rotas correspondentes funcionem.

## 18.3. Aplicando a configuração

Execute:

```powershell
.\nginx.exe -t
```

Se a configuração estiver válida:

```powershell
.\nginx.exe -s reload
```

Teste:

```text
http://localhost/
http://localhost/health
http://localhost/api/
http://localhost/backend/
```

O que esperar:

| URL | Comportamento |
|---|---|
| `/` | Entrega o site estático |
| `/health` | Retorna mensagem de saúde |
| `/api/` | Encaminha para a API |
| `/backend/` | Encaminha para o grupo de servidores |

---

# 19. NGINX com Docker Compose

## 19.1. Por que utilizar NGINX em um container?

Embora seja possível utilizar o NGINX diretamente no Windows, em ambientes de desenvolvimento e produção baseados em Docker é interessante executá-lo como um container Linux.

Benefícios:

- Ambiente reproduzível.
- Isolamento.
- Gerenciamento de dependências.
- Integração com redes Docker.
- Facilidade de implantação.
- Maior proximidade com ambientes Linux de produção.

A arquitetura pode ser:

```text
                 HOST WINDOWS
                      |
                      |
                  PORTA 80
                      |
                      v
               +-------------+
               |    NGINX    |
               |  CONTAINER  |
               +-------------+
                      |
                 REDE DOCKER
                      |
        +-------------+-------------+
        |             |             |
        v             v             v
     Airflow         Dash         MkDocs
     Container      Container     Container
```

## 19.2. Estrutura de projeto

Exemplo:

```text
meu-projeto/
│
├── docker-compose.yml
│
├── nginx/
│   ├── nginx.conf
│   └── conf.d/
│       └── default.conf
│
├── docs/
│
└── app/
```

## 19.3. Configuração do NGINX

Arquivo:

```text
nginx/conf.d/default.conf
```

Exemplo:

```nginx
server {
    listen 80;

    server_name localhost;

    location /airflow/ {
        proxy_pass http://airflow-webserver:8080/;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /dash/ {
        proxy_pass http://dash:8050/;

        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Os nomes `airflow-webserver` e `dash` são nomes de serviços Docker que precisam existir na mesma rede.

## 19.4. Exemplo de Docker Compose

```yaml
services:

  nginx:
    image: nginx:stable
    container_name: nginx-proxy

    ports:
      - "80:80"

    volumes:
      - ./nginx/conf.d:/etc/nginx/conf.d:ro

    depends_on:
      - dash

    networks:
      - app-network

  dash:
    build: ./app

    expose:
      - "8050"

    networks:
      - app-network

networks:
  app-network:
    driver: bridge
```

Esse é um exemplo de estrutura, não um Compose completo de Airflow.

Para adicionar Airflow, seus serviços precisam estar na mesma rede Docker e o nome do serviço webserver precisa corresponder ao endereço utilizado no `proxy_pass`.

## 19.5. Iniciar os containers

```powershell
docker compose up -d
```

Visualizar os serviços:

```powershell
docker compose ps
```

Visualizar logs:

```powershell
docker compose logs -f nginx
```

Testar a configuração:

```powershell
docker compose exec nginx nginx -t
```

Recarregar o NGINX:

```powershell
docker compose exec nginx nginx -s reload
```

Encerrar:

```powershell
docker compose down
```

## 19.6. Diferença entre NGINX no Windows e no Docker

| Característica | Windows nativo | Docker Linux |
|---|---|---|
| Executável | `nginx.exe` | `nginx` |
| Inicialização | `.\nginx.exe` | `docker compose up -d` |
| Configuração | `conf/nginx.conf` | `/etc/nginx/nginx.conf` |
| Logs | `logs/` | `/var/log/nginx/` |
| Encerramento | `nginx -s quit` | `docker compose down` |
| Rede | Portas do Windows | Rede Docker |
| Workers | Limitações Windows | Comportamento Linux |
| Serviço | Aplicação de console | Container gerenciado |

---

# 20. Problemas comuns e troubleshooting

## 20.1. Porta 80 já está em uso

Sintoma:

```text
bind() to 0.0.0.0:80 failed
```

Identifique o processo:

```powershell
netstat -ano | findstr ":80"
```

Consulte o PID:

```powershell
Get-Process -Id 1234
```

Substitua `1234` pelo PID encontrado.

O problema pode ser outro servidor web ou uma instância anterior do NGINX.

## 20.2. Erro 404 Not Found

Significa que o recurso solicitado não foi encontrado.

Verifique:

- Diretiva `root`.
- Diretiva `alias`.
- Caminho solicitado.
- Existência do arquivo.
- Regras de `location`.
- Permissões de leitura.

Consulte:

```powershell
Get-Content .\logs\error.log -Tail 30
```

## 20.3. Erro 502 Bad Gateway

Significa que o NGINX não conseguiu obter uma resposta válida do backend.

Causas comuns:

- Aplicação não iniciada.
- Porta incorreta.
- Serviço indisponível.
- Endereço incorreto.
- Problema de rede.
- Backend encerrado.

Teste diretamente o backend:

```powershell
Invoke-WebRequest http://127.0.0.1:8080
```

Se não funcionar diretamente, o problema provavelmente está no backend ou na comunicação com ele.

## 20.4. Erro 504 Gateway Timeout

O NGINX não recebeu uma resposta dentro do tempo esperado.

Causas:

- Backend lento.
- Aplicação bloqueada.
- Consulta demorada.
- Timeout insuficiente.
- Problema de rede.

Uma configuração possível:

```nginx
location /api/ {
    proxy_connect_timeout 10s;
    proxy_send_timeout 60s;
    proxy_read_timeout 60s;

    proxy_pass http://127.0.0.1:8080;
}
```

Não aumente os timeouts indiscriminadamente. Investigue primeiro a causa da demora.

## 20.5. Erro de sintaxe

Execute:

```powershell
.\nginx.exe -t
```

Leia a mensagem de erro.

Ela geralmente informa:

- Arquivo.
- Linha.
- Diretiva problemática.

Depois de corrigir, teste novamente.

## 20.6. NGINX não inicia

Verifique:

```powershell
tasklist /fi "imagename eq nginx.exe"
```

Depois:

```powershell
Get-Content .\logs\error.log -Tail 50
```

Também verifique se a porta está disponível.

Se não existir Error Log, consulte o Windows Event Viewer, pois alguns erros de inicialização podem ser registrados nele.

---

# 21. Boas práticas

1. Teste a configuração antes de cada reload.
2. Faça backup do `nginx.conf` antes de alterações importantes.
3. Evite iniciar múltiplas instâncias acidentalmente.
4. Utilize nomes de serviços Docker em vez de IPs fixos na rede Docker.
5. Não exponha diretamente portas internas sem necessidade.
6. Utilize HTTPS em ambientes acessíveis pela rede.
7. Configure logs de acesso e erro.
8. Monitore os backends.
9. Utilize cache apenas quando o conteúdo permitir.
10. Configure corretamente os cabeçalhos de proxy.
11. Evite armazenar dados sensíveis em cache.
12. Utilize autenticação para rotas administrativas.
13. Mantenha o NGINX atualizado.
14. Utilize uma instalação Linux para ambientes de produção que necessitem de maior escalabilidade.

---

# 22. Resumo dos principais comandos

## Administração

| Ação | Windows PowerShell |
|---|---|
| Iniciar | `.\nginx.exe` |
| Testar configuração | `.\nginx.exe -t` |
| Exibir configuração | `.\nginx.exe -T` |
| Recarregar | `.\nginx.exe -s reload` |
| Encerrar rapidamente | `.\nginx.exe -s stop` |
| Encerrar gradualmente | `.\nginx.exe -s quit` |
| Reabrir logs | `.\nginx.exe -s reopen` |
| Versão | `.\nginx.exe -v` |
| Informações de compilação | `.\nginx.exe -V` |

## Monitoramento

| Ação | Comando |
|---|---|
| Ver processos | `tasklist /fi "imagename eq nginx.exe"` |
| Ver processos detalhados | `Get-CimInstance Win32_Process -Filter "Name = 'nginx.exe'"` |
| Ver portas | `netstat -ano` |
| Verificar porta 80 | `netstat -ano \| findstr ":80"` |
| Consultar processo | `Get-Process -Id PID` |
| Acompanhar Access Log | `Get-Content .\logs\access.log -Wait` |
| Acompanhar Error Log | `Get-Content .\logs\error.log -Wait` |
| Consultar últimas linhas | `Get-Content .\logs\error.log -Tail 30` |
| Testar HTTP | `Invoke-WebRequest http://localhost` |

## Docker

| Ação | Comando |
|---|---|
| Iniciar | `docker compose up -d` |
| Ver containers | `docker compose ps` |
| Ver logs | `docker compose logs -f nginx` |
| Testar configuração | `docker compose exec nginx nginx -t` |
| Reload | `docker compose exec nginx nginx -s reload` |
| Encerrar | `docker compose down` |

---

# 23. Glossário

| Termo | Definição |
|---|---|
| Web Server | Servidor que disponibiliza conteúdo pela web |
| Reverse Proxy | Intermediário entre cliente e aplicação |
| Forward Proxy | Intermediário que representa o cliente ao acessar outros servidores |
| Load Balancer | Distribuidor de tráfego entre servidores |
| Upstream | Grupo de servidores de destino |
| Backend | Aplicação ou servidor que processa requisições |
| Frontend | Interface apresentada ao usuário |
| Worker | Processo responsável pelo atendimento das requisições |
| Master | Processo responsável pelo gerenciamento dos workers |
| Virtual Host | Configuração de um servidor virtual |
| Location | Regra de seleção de caminhos |
| URI | Identificador do recurso solicitado |
| TLS | Protocolo criptográfico de proteção da comunicação |
| SSL Termination | Encerramento da conexão TLS no proxy |
| Cache | Armazenamento temporário de respostas |
| Gzip | Algoritmo de compressão |
| HTTP 200 | Requisição processada com sucesso |
| HTTP 301 | Redirecionamento permanente |
| HTTP 404 | Recurso não encontrado |
| HTTP 502 | Resposta inválida ou falha no gateway |
| HTTP 504 | Timeout no gateway |
| Health Check | Verificação da disponibilidade de um serviço |
| Round Robin | Distribuição sequencial de requisições |
| Least Connections | Distribuição conforme conexões ativas |
| IP Hash | Seleção de servidor baseada no IP do cliente |

---

# 24. Referências oficiais

A documentação oficial do NGINX é a principal referência para consultar diretivas, recursos, módulos e comportamento operacional.

- [NGINX — Site oficial](https://nginx.org/)
- [NGINX — Beginner's Guide](https://nginx.org/en/docs/beginners_guide.html)
- [NGINX — Windows](https://nginx.org/en/docs/windows.html)
- [NGINX — Command-line Parameters](https://nginx.org/en/docs/switches.html)
- [NGINX — HTTP Load Balancing](https://nginx.org/en/docs/http/load_balancing.html)
- [NGINX — Reverse Proxy](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)
- [NGINX — Core Module](https://nginx.org/en/docs/ngx_core_module.html)
- [NGINX — HTTP Server Module](https://nginx.org/en/docs/http/ngx_http_core_module.html)
- [NGINX — SSL Module](https://nginx.org/en/docs/http/ngx_http_ssl_module.html)
- [NGINX — Gzip Module](https://nginx.org/en/docs/http/ngx_http_gzip_module.html)
- [NGINX — Proxy Cache](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache)

---

# 25. Conclusão

O NGINX é uma peça importante na arquitetura de aplicações modernas.

Sua utilização vai muito além de servir páginas HTML.

Ele pode atuar como:

1. Servidor de sites estáticos.
2. Reverse Proxy para aplicações.
3. Load Balancer entre instâncias.
4. Roteador de diferentes aplicações.
5. Terminador de conexões HTTPS.
6. Camada de cache e compressão.
7. Camada de controle de acesso e segurança.

Uma arquitetura interessante para aplicações de dados e inteligência artificial é utilizar o NGINX como ponto central de entrada, encaminhando requisições para serviços independentes executados em containers Docker.

Exemplo:

```text
                       CLIENTES
                           |
                           v
                    +-------------+
                    |    NGINX    |
                    | ReverseProxy|
                    +-------------+
                           |
                     REDE DOCKER
                           |
          +----------------+----------------+
          |                |                |
          v                v                v
       AIRFLOW            DASH           ZENSICAL
       Webserver         Dashboard      Documentação
          |                |                |
          v                v                v
       Scheduler         Python         HTML / CSS
       Workers           Backend       JavaScript
```

Essa arquitetura permite centralizar o acesso, separar responsabilidades e facilitar a evolução da infraestrutura.

**Recomendação:** utilize o NGINX nativo no Windows para aprender, testar diretivas e compreender seu funcionamento. Para consolidar a arquitetura das suas aplicações, prefira executá-lo em um container Linux integrado ao Docker Compose.
