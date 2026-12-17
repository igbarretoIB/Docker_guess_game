# Arquitetura da aplicação

## Arquitetura Kubernetes do Guess Game

O diagrama a seguir representa a instalação da Unidade II com k3d e o chart
Helm. A documentação MkDocs é servida separadamente pelo Docker Compose.

```mermaid
flowchart TB
    USER["Usuário no navegador"]
    OP["Operador: Helm e kubectl"]
    PF["kubectl port-forward<br/>localhost:8080"]
    DOCS["Documentação MkDocs<br/>Docker Compose: localhost:8081"]

    subgraph CLUSTER["Cluster k3d / k3s: server e agent"]
        API["API e controladores Kubernetes"]
        DNS["CoreDNS"]
        METRICS["Metrics Server"]
        STORAGE["Provisionador local-path"]

        subgraph NS["Namespace guessgame"]
            FS["Service frontend<br/>ClusterIP :80"]
            FD["Deployment frontend"]
            FP["Pod frontend<br/>React + NGINX"]
            CM["ConfigMap NGINX"]
            BS["Service backend<br/>ClusterIP :5000"]
            BD["Deployment backend"]
            BP["Pods backend<br/>Flask: 1 a 3 réplicas"]
            HPA["HPA backend<br/>CPU alvo 50%"]
            DS["Service database<br/>ClusterIP :5432"]
            DD["Deployment database"]
            DP["Pod PostgreSQL"]
            SECRET["Secret do banco"]
            PVC["PVC: 1 Gi"]
        end
        PV["Volume persistente local"]
    end

    USER --> PF --> FS
    USER --> DOCS
    OP -->|"instala e consulta"| API
    API -.-> FD
    API -.-> BD
    API -.-> DD
    FD -->|"gerencia"| FP
    FS -->|"seleciona"| FP
    CM -.->|"configura"| FP
    FP -->|"/create, /guess/, /health"| BS
    BS -->|"seleciona"| BP
    BD -->|"gerencia"| BP
    METRICS -->|"métricas de CPU"| HPA
    HPA -->|"ajusta réplicas"| BD
    BP -->|"SQL"| DS
    DS -->|"seleciona"| DP
    DD -->|"gerencia"| DP
    SECRET -.->|"credenciais"| BP
    SECRET -.->|"credenciais"| DP
    DP -->|"monta"| PVC
    PVC -->|"vincula"| PV
    STORAGE -.->|"provisiona"| PV
    FP -.->|"resolve Services"| DNS
    BP -.->|"resolve Services"| DNS
```

- O navegador acessa o frontend via port-forward; os Services `ClusterIP`
  encaminham o tráfego dentro do cluster, sem exigir Ingress.
- O NGINX encaminha as rotas da API ao backend; o backend acessa o PostgreSQL.
- O HPA usa métricas do Metrics Server para ajustar o Deployment do backend.
- O PVC vincula o armazenamento do PostgreSQL a um volume provisionado pelo
  `local-path`, na configuração padrão do k3s usada no laboratório.
- Os Pods podem ser agendados no server ou no agent; o diagrama não indica
  uma distribuição fixa nem alta disponibilidade entre máquinas.
- O container MkDocs não faz parte do chart Kubernetes.

O [guia Kubernetes](../kubernetes/kubernetes.md) explica os componentes e a
instalação; [Construção e testes](../kubernetes/construcao-testes.md) registra
os comandos e as evidências observadas.

## Arquitetura Docker Compose — Unidade I

As seções numeradas a seguir descrevem exclusivamente a alternativa Docker
Compose da Unidade I, não os objetos Kubernetes do diagrama acima.

## 1. Visão geral

Nessa alternativa, o Guess Game é executado por Docker Compose. A infraestrutura separa a interface React, o proxy reverso NGINX, a API Flask, o PostgreSQL e a documentação MkDocs.

A solução implementa os seguintes serviços:

| Serviço | Responsabilidade | Imagem |
|---|---|---|
| `database` | Persistência das partidas | Imagem oficial PostgreSQL, configurada por `POSTGRES_IMAGE` |
| `backend` | API Flask e regras do jogo | `guessgame-backend`, com tag configurável |
| `frontend` | Arquivos estáticos React e proxy reverso | `guessgame-frontend`, com tag configurável |
| `docs` | Hospedagem do site MkDocs | `guessgame-docs`, com tag configurável |

## 2. Arquitetura implementada

```mermaid
flowchart TB
    U[Usuário / navegador]
    U -->|http://localhost:8080| N[NGINX do frontend]
    U -->|http://localhost:8081| D[NGINX da documentação]
    N --> R[Arquivos estáticos React]
    N -->|/create, /guess/, /health| LB[Upstream flask_backend]
    subgraph NET[guessgame-network]
      LB --> B1[Backend Flask - réplica 1]
      LB --> B2[Backend Flask - réplica 2]
      LB --> BN[Backend Flask - réplica N]
      B1 --> PG[(PostgreSQL)]
      B2 --> PG
      BN --> PG
      PG --- V[(Volume postgres_data)]
    end
    subgraph DOCNET[Rede default do Compose]
      D --> SITE[Site estático MkDocs]
    end
```

O diagrama representa a topologia quando o serviço backend é iniciado com mais de uma réplica. A quantidade é definida no comando de execução, por exemplo `--scale backend=3`.

### 2.1. Frontend e NGINX

O frontend é compilado no estágio Node do `frontend/Dockerfile`. Os arquivos de produção são copiados para a imagem NGINX. O arquivo `frontend/default.conf` faz o NGINX servir os arquivos React e encaminhar os caminhos `/create`, `/guess/` e `/health` para o upstream `flask_backend`.

O navegador utiliza uma única origem, `http://localhost:8080`; não precisa conhecer os endereços internos das réplicas Flask.

### 2.2. Balanceamento entre réplicas Flask

O serviço `backend` não declara `container_name`, pois o nome fixo impediria o Compose de criar várias instâncias do mesmo serviço. O Docker Compose registra as réplicas no DNS interno sob o nome `backend`.

O upstream NGINX utiliza:

- `resolver 127.0.0.11`: resolvedor DNS interno do Docker;
- `zone`: área compartilhada para manter o estado do upstream;
- `server backend:5000 resolve`: resolução dinâmica do nome do serviço;
- `least_conn`: direciona novas conexões ao peer com menos conexões ativas.

A diretiva `resolve` no bloco `upstream` requer NGINX 1.27.3 ou superior. O projeto utiliza `nginx:1.28-alpine` no estágio final do frontend.

Todas as réplicas Flask conectam-se ao mesmo PostgreSQL. Isso é essencial porque a criação de uma partida e os palpites seguintes podem ser atendidos por containers diferentes.

### 2.3. Banco de dados e persistência

O serviço `database` executa PostgreSQL. O volume nomeado `postgres_data` é montado em `/var/lib/postgresql/data`, mantendo os arquivos do banco fora do ciclo de vida dos containers.

O backend acessa o banco pelo hostname `database` e pela porta interna padrão 5432. Não é necessário publicar a porta do PostgreSQL no host para a comunicação entre os serviços.

### 2.4. Redes Docker

Os serviços `database`, `backend` e `frontend` estão conectados explicitamente à rede bridge `guessgame-network`. Eles se comunicam usando os nomes dos serviços, por exemplo `database:5432` e `backend:5000`.

O serviço `docs` não declara a rede personalizada e, portanto, participa da rede default criada pelo Docker Compose. Ele não precisa acessar a API nem o banco de dados: serve somente os arquivos estáticos do MkDocs.

A separação das redes não impede o acesso do navegador à documentação, pois a porta do container é publicada no host.

### 2.5. Documentação

O serviço `docs` usa `docs/Dockerfile` para gerar o site com MkDocs e copiá-lo para uma imagem NGINX. A porta 80 do container é publicada na porta 8081 do host. O endereço é `http://localhost:8081`.

## 3. Portas publicadas

| Serviço | Host | Container | URL |
|---|---:|---:|---|
| `frontend` | 8080 | 80 | `http://localhost:8080` |
| `docs` | 8081 | 80 | `http://localhost:8081` |

O backend e o PostgreSQL não publicam portas no host; são acessados pela rede interna do Compose.

## 4. Inicialização e escala

Para iniciar a infraestrutura com três réplicas Flask:

```bash
cp .env.example .env
docker compose config
docker compose up --build -d --scale backend=3
```

No PowerShell, use `Copy-Item .env.example .env` no lugar do comando `cp` caso necessário.

Para conferir as réplicas e o estado dos serviços:

```bash
docker compose ps
docker compose ps backend
```

## 5. Reinicialização e saúde

Os serviços utilizam `restart: unless-stopped`. Essa política reinicia um container quando seu processo principal termina, exceto quando ele foi parado manualmente.

Os healthchecks verificam a disponibilidade do PostgreSQL, da API e dos servidores NGINX. As condições `service_healthy` controlam a ordem de inicialização.

Um container marcado como `unhealthy` não é reiniciado automaticamente apenas por essa condição: a política `restart` observa o encerramento do processo, não o resultado do healthcheck. Se um serviço permanecer `unhealthy`, consulte `docker compose logs` e reinicie ou corrija o serviço. Recuperação automática baseada em healthcheck exigiria um supervisor externo ou outra plataforma de orquestração.

## 6. Atualização das imagens

As tags das imagens próprias são configuradas no `.env` por `BACKEND_TAG`, `FRONTEND_TAG` e `DOCS_TAG`. Para atualizar um componente, altere sua tag, reconstrua a imagem e recrie o serviço correspondente. A imagem do PostgreSQL é configurada por `POSTGRES_IMAGE`; atualizações de versão principal do banco exigem planejamento, backup e eventual migração dos dados.

Exemplo para reconstruir e atualizar o backend mantendo três réplicas:

```bash
docker compose build backend
docker compose up -d --no-deps --scale backend=3 backend
```

## 7. Arquitetura desejada e limitações

O balanceamento de carga entre múltiplas instâncias Flask, a persistência em volume e as imagens versionadas fazem parte da configuração implementada. A escala é horizontal dentro de um único host Docker; não representa alta disponibilidade multi-host.

A política `unless-stopped` cobre encerramentos de processos, mas não substitui um mecanismo de recuperação de containers que permanecem ativos e `unhealthy`. O projeto documenta essa limitação para não atribuir ao Docker Compose um comportamento que ele não oferece sozinho.
