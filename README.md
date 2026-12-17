# Guess Game — Kubernetes e Docker Compose

## Kubernetes: construção, uso e testes sequenciais

Este roteiro da Unidade II usa **k3d** na própria máquina ou, opcionalmente,
na OVA do curso. Linux/WSL não é obrigatório: também há comandos para Windows
PowerShell. O roteiro cria um cluster de laboratório e não requer Ingress
nem reconstrução das imagens. A seção Docker Compose abaixo é da Unidade I.

### Arquitetura Kubernetes do Guess Game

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

O fluxo do jogo passa pelo port-forward e pelos Services internos. O HPA usa
as métricas para ajustar o Deployment, e o PostgreSQL persiste dados no PVC.
O agendamento dos Pods entre server e agent varia; o server também pode
receber workloads. O chart não cria Ingress nem o container de documentação,
que é iniciado separadamente pelo Docker Compose.

### Requisitos da Unidade II

| Requisito | Solução neste projeto |
|---|---|
| Kubernetes com k3d | Cluster k3d/k3s, local ou na máquina do curso |
| Acesso ao frontend | Port-forward para o Service `frontend`, sem Ingress |
| Autoscaling do backend | HPA de CPU, entre 1 e 3 réplicas |
| Imagens sem reconstrução | Frontend e backend versionados no Docker Hub `igbarretoib` |
| Objetos em `/k8s` | Chart Helm e templates em `k8s/guessgame/` |
| Documentação e bônus Helm | README, guia do usuário, guias dos componentes e chart |

O PostgreSQL utiliza a imagem oficial `postgres:16-alpine`; as imagens do
frontend e do backend são as imagens da aplicação publicadas pelo aluno.
Como o enunciado menciona "as imagens" do aluno, confirme se a imagem oficial
do PostgreSQL é aceita ou disponibilize também essa imagem na conta do aluno
e ajuste o chart antes da entrega.
Os resultados observados no laboratório estão em
[Construção e testes do cluster](docs/kubernetes/construcao-testes.md).
Ainda é necessário reproduzir este roteiro em um clone limpo e registrar
os resultados para confirmar a entrega de ponta a ponta.

> **Segurança:** execute apenas em ambiente autorizado. Confira o contexto
> antes de cada operação. Os testes de carga e reinício podem interromper
> o jogo. O banco contém dados: não exclua PVC, volume ou cluster se quiser
> preservá-los. A senha do chart é demonstrativa, não para produção.

### 1. Preparar e obter o projeto

Instale e inicie Docker com containers Linux; instale Git, k3d, kubectl
compatível com o cluster e Helm 3 ou superior. Para os comandos Linux de
teste da API, instale também `curl` e Python 3. É preciso acesso ao Docker
Hub e às imagens públicas. Os detalhes de instalação estão nos guias de
[k3d](docs/kubernetes/k3d.md), [kubectl](docs/kubernetes/kubectl.md) e
[Helm](docs/kubernetes/helm.md).

No **Linux, WSL ou PowerShell**, confirme que o servidor Docker responde:

```text
docker version
git --version
k3d version
kubectl version --client
helm version
```

No WSL, Docker, k3d, kubectl e Helm devem estar disponíveis na distribuição
utilizada, e `docker version` deve mostrar também a seção Server. Habilite a
integração da distribuição no Docker Desktop, se necessário. A disponibilidade
do Docker no Windows não garante conexão no WSL. Não prossiga se uma
ferramenta ou o servidor Docker falhar.

Em qualquer dos dois ambientes, clone o repositório do projeto:

```text
git clone https://github.com/igbarretoIB/Kubernetes_guess_game.git
cd Kubernetes_guess_game
```

Se já estiver usando uma cópia local, entre na sua raiz em vez de clonar.
Todos os comandos a seguir partem dessa raiz. Antes de continuar, confira
que o diretório `k8s/guessgame` existe na cópia utilizada.

### 2. Criar e verificar o cluster

Estes comandos são iguais no Linux e no PowerShell:

```text
k3d cluster list
k3d cluster create guessgame --servers 1 --agents 1
kubectl config current-context
kubectl get nodes -o wide
kubectl get --raw=/readyz
```

Crie o cluster **somente se `guessgame` não existir**. Se já existir, não o
apague nem o reutilize sem confirmar propriedade e configuração. A criação
altera normalmente o contexto padrão do kubeconfig. Confirme
`k3d-guessgame`, dois nós `Ready` e resposta `ok` da API antes de continuar.
No cluster de teste `guessgame-lab`, os nós observados foram
`k3d-guessgame-lab-server-0` e `k3d-guessgame-lab-agent-0`.
O servidor fornece o plano de controle e pode também receber Pods; o agente
executa workloads. Ambos são containers no mesmo host, não alta disponibilidade.

### 3. Instalar e conferir os componentes

**Linux/WSL:**

```bash
helm lint ./k8s/guessgame
helm upgrade --install guessgame ./k8s/guessgame --namespace guessgame --create-namespace --wait --timeout 10m
```

**PowerShell:**

```powershell
helm lint .\k8s\guessgame
helm upgrade --install guessgame .\k8s\guessgame --namespace guessgame --create-namespace --wait --timeout 10m
```

O Helm renderiza o chart e instala os objetos; ele não constrói imagens.
O backend usa `igbarretoib/guessgame-backend:k8s-1.0.1`, o frontend
`igbarretoib/guessgame-frontend:k8s-1.0.0` e o banco `postgres:16-alpine`.
O arquivo `k8s/guessgame/values.yaml` define imagens, recursos e HPA; os
templates em `k8s/guessgame/templates/` descrevem os objetos. O chart usa
nomes fixos: não instale outra release dele no mesmo namespace.

O chart cria três Deployments e Services, um ConfigMap do NGINX, um Secret
didático, um PVC para PostgreSQL e o HPA do backend. O k3s normalmente
inclui CoreDNS, Metrics Server e provisionador `local-path`. Confira:

```text
helm -n guessgame list
kubectl -n kube-system rollout status deployment/coredns --timeout=5m
kubectl -n kube-system rollout status deployment/metrics-server --timeout=5m
kubectl -n kube-system rollout status deployment/local-path-provisioner --timeout=5m
kubectl -n guessgame get deployments,replicasets,pods,services,pvc,hpa -o wide
kubectl -n guessgame get configmap guessgame-frontend-nginx
kubectl -n guessgame get secret guessgame-database
kubectl -n guessgame get endpointslice
kubectl -n guessgame top pods
```

Critérios: release `deployed`; três Deployments disponíveis; Pods `Running`
e prontos; PVC `Bound`; Services com endpoints; HPA com métricas de CPU.
As métricas podem demorar alguns minutos. Não imprima conteúdo do Secret.
No teste local, `helm lint` retornou `0 chart(s) failed`, os três Deployments
ficaram `1/1` e o PVC `Bound` com `1Gi`.

#### 3.1. Testar execução em cada nó

Confira `kubectl get nodes` antes do teste. Os exemplos usam os nomes do
cluster `guessgame` criado na etapa 2; se o cluster tiver outro nome, ajuste
os hostnames. Os blocos criam dois Pods de teste, esperam que estejam
prontos, mostram logs e nós, e removem apenas os Pods que criaram.

**Linux/WSL:**

```bash
(
set -euo pipefail
server=k3d-guessgame-server-0
agent=k3d-guessgame-agent-0
for name in teste-no-server teste-no-agent; do
  existing=$(kubectl -n guessgame get pod "$name" --ignore-not-found -o name)
  if [ -n "$existing" ]; then echo "Pod $name já existe." >&2; exit 1; fi
done
created=''
cleanup() {
  for name in $created; do
    kubectl -n guessgame delete pod "$name" --wait=true --timeout=90s
  done
}
trap cleanup EXIT
for role in server agent; do
  if [ "$role" = server ]; then node=$server; else node=$agent; fi
  name=teste-no-$role
  cat <<EOF | kubectl -n guessgame create -f -
apiVersion: v1
kind: Pod
metadata:
  name: $name
  labels:
    app: teste-nos-k3d
spec:
  restartPolicy: Never
  nodeSelector:
    kubernetes.io/hostname: $node
  containers:
    - name: probe
      image: busybox:1.36
      command: ["sh", "-c", "echo teste-no-ok; sleep 180"]
EOF
  created="$created $name"
done
for name in $created; do
  kubectl -n guessgame wait --for=condition=Ready "pod/$name" --timeout=120s
  kubectl -n guessgame logs "$name"
done
kubectl -n guessgame get pods -l app=teste-nos-k3d -o wide
)
```

**PowerShell:**

```powershell
$names = @('teste-no-server', 'teste-no-agent')
$nodes = @('k3d-guessgame-server-0', 'k3d-guessgame-agent-0')
foreach ($name in $names) {
    $existing = kubectl -n guessgame get pod $name --ignore-not-found -o name
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao consultar o Pod' }
    if ($existing) { throw "Pod $name já existe." }
}
$created = @()
try {
    for ($i = 0; $i -lt 2; $i++) {
        $name = $names[$i]
        $node = $nodes[$i]
        $manifest = @"
apiVersion: v1
kind: Pod
metadata:
  name: $name
  labels:
    app: teste-nos-k3d
spec:
  restartPolicy: Never
  nodeSelector:
    kubernetes.io/hostname: $node
  containers:
    - name: probe
      image: busybox:1.36
      command: ["sh", "-c", "echo teste-no-ok; sleep 180"]
"@
        $manifest | kubectl -n guessgame create -f -
        if ($LASTEXITCODE -ne 0) { throw "Falha ao criar $name" }
        $created += $name
    }
    foreach ($name in $created) {
        kubectl -n guessgame wait --for=condition=Ready "pod/$name" --timeout=120s
        if ($LASTEXITCODE -ne 0) { throw "Pod $name não ficou pronto" }
        kubectl -n guessgame logs $name
        if ($LASTEXITCODE -ne 0) { throw "Falha ao consultar logs de $name" }
    }
    kubectl -n guessgame get pods -l app=teste-nos-k3d -o wide
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao consultar Pods' }
}
finally {
    foreach ($name in $created) {
        kubectl -n guessgame delete pod $name --wait=true --timeout=90s
    }
}
```

O resultado esperado é `teste-no-ok` em cada Pod, `1/1 Running` e a coluna
`NODE` com o nó escolhido. Após a limpeza, confira
`kubectl -n guessgame get pods -l app=teste-nos-k3d`. Em interrupção abrupta,
verifique se algum Pod criado pelo teste permaneceu.

### 4. Testar rede e banco

Comandos comuns aos dois sistemas:

```text
kubectl -n guessgame exec deployment/guessgame-database -- pg_isready -U guessuser -d guessgame
kubectl -n guessgame get endpointslice -l kubernetes.io/service-name=backend
kubectl -n guessgame get endpointslice -l kubernetes.io/service-name=database
```

O banco deve responder `accepting connections` e os EndpointSlices devem ter
endereços. Em **Linux/WSL**, teste também DNS e comunicação de dentro do
backend (o comando utiliza Python dentro da imagem, não no host):

```bash
kubectl -n guessgame exec deployment/guessgame-backend -- python -c 'import socket,urllib.request; print("DNS backend:",socket.gethostbyname("backend")); print("DNS database:",socket.gethostbyname("database")); print("HTTP frontend:",urllib.request.urlopen("http://frontend/health",timeout=5).read().decode()); socket.create_connection(("database",5432),timeout=5).close(); print("TCP database: ok")'
```

**PowerShell:** a codificação evita problemas de aspas ao passar o comando
Python para `kubectl` no Windows.

```powershell
$code = 'import socket,urllib.request; print("DNS backend:",socket.gethostbyname("backend")); print("DNS database:",socket.gethostbyname("database")); print("HTTP frontend:",urllib.request.urlopen("http://frontend/health",timeout=5).read().decode()); socket.create_connection(("database",5432),timeout=5).close(); print("TCP database: ok")'
$encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($code))
kubectl -n guessgame exec deployment/guessgame-backend -- python -c "exec(__import__('base64').b64decode('$encoded'))"
```

No WSL e no PowerShell, foram observados DNS para ambos os Services,
`{"status":"ok"}` no HTTP e `TCP database: ok`. O teste de rede não
substitui uma partida completa.

### 5. Acessar o frontend e jogar

Confira se a porta local `8080` está livre. O frontend do Docker Compose
também usa essa porta por padrão; não execute os dois acessos na mesma porta.
Se preferir, use `8082:80` no comando abaixo e substitua `8080` por `8082`
nos endereços e comandos dos testes seguintes.

Em um terminal, no Linux/WSL ou PowerShell, mantenha aberto:

```text
kubectl -n guessgame port-forward --address 127.0.0.1 service/frontend 8080:80
```

Abra `http://localhost:8080` no navegador da máquina onde o port-forward
executa. Se a OVA estiver em outra máquina, abra o navegador nela ou use um
túnel SSH. Na interface, crie uma partida, anote o identificador e envie um
palpite. Verifique se a resposta corresponde à senha criada.

Em **outro terminal**, confira a API pela porta do frontend. Mantenha esse
terminal aberto para guardar o identificador usado no teste de persistência.

**Linux/WSL:**

```bash
curl -fsS http://127.0.0.1:8080/health
RESPONSE=$(curl -fsS -X POST http://127.0.0.1:8080/create -H 'Content-Type: application/json' -d '{"password":"1234"}')
GAME_ID=$(printf '%s' "$RESPONSE" | python3 -c 'import json,sys; print(json.load(sys.stdin)["game_id"])')
printf 'Partida: %s\n' "$GAME_ID"
curl -fsS -X POST "http://127.0.0.1:8080/guess/$GAME_ID" -H 'Content-Type: application/json' -d '{"guess":"1234"}'
```

**PowerShell:**

```powershell
Invoke-RestMethod http://127.0.0.1:8080/health
$response = Invoke-RestMethod http://127.0.0.1:8080/create -Method Post -ContentType 'application/json' -Body '{"password":"1234"}'
$GAME_ID = $response.game_id
Write-Host "Partida: $GAME_ID"
Invoke-RestMethod "http://127.0.0.1:8080/guess/$GAME_ID" -Method Post -ContentType 'application/json' -Body '{"guess":"1234"}'
```

O health deve retornar `status: ok`, o identificador não deve estar vazio e o
palpite deve retornar `result: Correct`. A senha é apenas dado de teste.
No Windows, uma execução anterior retornou HTTP 200, uma partida criada e
`Correct`; o teste de API também foi repetido no WSL.

### 6. Testar a reconciliação do controlador

Este teste cria um Deployment **temporário**, não apaga Pods do jogo e é
igual no Linux e PowerShell. Antes de começar, confira que o nome está livre:

```text
kubectl -n guessgame get deployment teste-reconciliacao --ignore-not-found
kubectl -n guessgame get pods -l app=teste-reconciliacao
```

Se algum recurso aparecer, **pare** e escolha outro nome consistente em
todos os comandos; nunca apague recursos alheios. Se não existir, execute:

```text
kubectl -n guessgame create deployment teste-reconciliacao --image=busybox:1.36 --replicas=1 -- sh -c "sleep 300"
kubectl -n guessgame rollout status deployment/teste-reconciliacao --timeout=120s
kubectl -n guessgame get pods -l app=teste-reconciliacao -o wide
kubectl -n guessgame delete pod -l app=teste-reconciliacao --wait=true --timeout=90s
kubectl -n guessgame rollout status deployment/teste-reconciliacao --timeout=120s
kubectl -n guessgame get pods -l app=teste-reconciliacao -o wide
kubectl -n guessgame get replicaset -l app=teste-reconciliacao
kubectl -n guessgame delete deployment teste-reconciliacao --wait=true --timeout=90s
```

Anote os nomes antes e depois: o novo Pod deve ser diferente e ficar pronto.
Se uma etapa falhar, investigue os eventos e remova apenas o Deployment de
teste que você criou. O ReplicaSet deve substituir o Pod; não é necessário
reiniciar a aplicação. O teste não comprova todos os controladores internos.

### 7. Testar autoscaling do backend

Este teste consome CPU. Confirme que é um laboratório autorizado. Primeiro:

```text
kubectl -n guessgame get hpa guessgame-backend
kubectl -n guessgame top pods
kubectl -n guessgame get pod teste-hpa --ignore-not-found
```

Aguarde o HPA indicar uma réplica e métricas disponíveis. Se `teste-hpa` já
existir, pare; não o apague se não for seu. Crie um gerador temporário:

```text
kubectl -n guessgame run teste-hpa --image=busybox:1.36 --restart=Never -- sh -c "for i in 1 2 3 4 5 6 7 8; do while true; do wget -q -O /dev/null http://backend:5000/health; done & done; sleep 240"
kubectl -n guessgame wait --for=condition=Ready pod/teste-hpa --timeout=120s
kubectl -n guessgame get hpa guessgame-backend -w
```

Observe a CPU e o número de réplicas por até quatro minutos; interrompa a
observação com `Ctrl+C` assim que o backend escalar ou o prazo terminar. O
processo de carga termina automaticamente após 240 segundos.
**Mesmo em caso de falha**, encerre a carga removendo somente o Pod criado:

```text
kubectl -n guessgame delete pod teste-hpa --wait=true --timeout=90s
kubectl -n guessgame get pods -l app=guessgame-backend -o wide
kubectl -n guessgame describe hpa guessgame-backend
```

O esperado é aumentar de 1 até no máximo 3 réplicas e manter Pods prontos.
Se não escalar, não declare sucesso: investigue métricas e eventos. A volta
para uma réplica pode levar vários minutos. Na execução registrada, o backend
escalou de 1 para 3; a redução não foi comprovada na última consulta documentada.

### 8. Testar persistência após reinícios

**Este teste interrompe temporariamente o banco e o backend.** Execute
somente em laboratório autorizado, mantendo o port-forward e o terminal da
etapa 5. Não remova o PVC. Os comandos são iguais em Linux e PowerShell:

```text
kubectl -n guessgame rollout restart deployment/guessgame-database
kubectl -n guessgame rollout status deployment/guessgame-database --timeout=180s
kubectl -n guessgame rollout restart deployment/guessgame-backend
kubectl -n guessgame rollout status deployment/guessgame-backend --timeout=180s
kubectl -n guessgame get pvc guessgame-database
```

Repita o comando de palpite da etapa 5 no mesmo terminal, usando `$GAME_ID`.
Ele deve retornar `Correct` e o PVC deve continuar `Bound`. Não copie IDs de
uma execução anterior. Isso demonstra persistência após esses reinícios no
mesmo cluster; não é backup nem prova sobrevivência à exclusão do PVC.

### 9. Encerrar o acesso e consultar as evidências

Encerre o port-forward com `Ctrl+C`. O cluster e seus dados permanecem
ativos. Não execute `helm uninstall` ou exclusão de cluster sem backup: o
PVC e os dados podem ser removidos.

Para saídas reais, verificação de Pods nos dois nós e testes mais detalhados,
consulte [Construção e testes do cluster](docs/kubernetes/construcao-testes.md).
Conceitos e estrutura estão nos guias de
[Kubernetes](docs/kubernetes/kubernetes.md),
[manifestos](docs/kubernetes/manifestos.md) e [Helm](docs/kubernetes/helm.md).
As evidências locais não substituem a reprodução em um clone limpo.

---

# Unidade I — infraestrutura com Docker Compose

Esta seção preserva a alternativa Docker Compose da Unidade I para o jogo
original [fams/guess_game](https://github.com/fams/guess_game). Para a entrega
Kubernetes da Unidade II, siga o roteiro anterior.

## 1. Arquitetura

| Servico | Funcao | Imagem / build |
|---|---|---|
| `database` | PostgreSQL e persistencia das partidas | `POSTGRES_IMAGE` (padrao `postgres:16-alpine`) |
| `backend` | API Flask; pode ter varias replicas | `guessgame-backend:BACKEND_TAG` |
| `frontend` | Arquivos React e NGINX como proxy reverso | `guessgame-frontend:FRONTEND_TAG` |
| `docs` | Site MkDocs servido por NGINX | `guessgame-docs:DOCS_TAG` |

Os servicos `database`, `backend` e `frontend` compartilham a rede bridge `guessgame-network`. O servico `docs` usa a rede default criada pelo Compose, pois nao precisa acessar a API nem o banco.

O navegador acessa a aplicacao em **http://localhost:8080** e a documentacao em **http://localhost:8081**. O NGINX do frontend encaminha `/create`, `/guess/` e `/health` para o servico `backend` pela rede Docker. O NGINX usa DNS interno do Docker e `least_conn` para distribuir requisicoes entre os enderecos associados ao servico.

## 2. Requisitos

- Docker Desktop com Docker Compose v2 (ou Docker Engine e plugin Compose).
- Git para clonar o repositorio.
- Portas 8080 e 8081 livres no host.

Nao e necessario instalar Python, Node.js, Flask, React ou PostgreSQL localmente para executar a versao conteinerizada.

## 3. Instalacao e primeira execucao

Se ainda não tiver uma cópia local, clone o repositório e entre na pasta:

```text
git clone https://github.com/igbarretoIB/Kubernetes_guess_game.git
cd Kubernetes_guess_game
```

Crie o arquivo de ambiente somente se ele ainda não existir. No Linux/WSL:

```bash
test -e .env || cp .env.example .env
```

No Windows PowerShell:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Em ambos os ambientes:

```text
docker compose config
docker compose up --build -d --scale backend=3
```

O comando `--scale backend=3` cria tres containers para o mesmo servico backend. Nao execute com `container_name` no servico backend: nomes fixos impedem a criacao de varias replicas.

Acompanhe a inicializacao:

```bash
docker compose ps
docker compose logs -f backend frontend database
```

Aguarde os servicos ficarem saudaveis. Acesse:

- Aplicacao: http://localhost:8080
- Documentacao: http://localhost:8081

## 4. Balanceamento de carga

O servico `backend` nao define `container_name`, permitindo que o Compose crie replicas. Todas as replicas recebem o mesmo conjunto de variaveis de ambiente e conectam-se ao mesmo PostgreSQL. Isso e necessario porque uma requisicao de criacao pode ser atendida por uma replica e a tentativa seguinte por outra.

O NGINX configura o upstream `flask_backend` com `server backend:5000 resolve`, uma zona compartilhada e o resolvedor DNS `127.0.0.11`. A diretiva `resolve` requer NGINX 1.27.3 ou superior; a imagem usada pelo frontend e `nginx:1.28-alpine`. `least_conn` seleciona o destino com menos conexoes ativas entre os servidores conhecidos pelo upstream.

Para alterar a quantidade de replicas sem recriar a infraestrutura inteira:

```bash
docker compose up -d --scale backend=5
docker compose ps backend
```

Para voltar a duas replicas:

```bash
docker compose up -d --scale backend=2
```

A escala e horizontal no mesmo host Docker; nao equivale a alta disponibilidade entre maquinas diferentes.

## 5. Persistencia

O volume nomeado `postgres_data` e montado em `/var/lib/postgresql/data`, diretorio de dados do PostgreSQL. Recriar os containers nao remove o volume.

```bash
docker volume ls
docker volume inspect <NOME_DO_VOLUME>
```

**Atencao:** `docker compose down -v` remove os volumes do projeto e apaga os dados persistidos. Para desligar preservando o banco, use `docker compose down` sem `-v`.

## 6. Reinicializacao e healthchecks

Os servicos usam `restart: unless-stopped`. Se o processo principal do container terminar, o Docker tenta reinicia-lo, exceto quando o operador o interrompeu explicitamente. O Compose tambem verifica a disponibilidade do PostgreSQL, da API e dos servidores NGINX. As dependencias `service_healthy` controlam a ordem inicial de subida.

Um healthcheck apenas altera o estado para `healthy` ou `unhealthy`; a politica `restart` nao reinicia um processo que continua ativo, mas cujo healthcheck falha. Para recuperar esse caso automaticamente seria necessario um supervisor/auto-healer externo ou uma estrategia de orquestracao com suporte a substituicao por healthcheck. Nesta entrega, a recuperacao de processos encerrados e automatica; containers persistentemente `unhealthy` devem ser investigados nos logs e reiniciados pelo operador.

```bash
docker compose ps
docker compose logs --tail=100 backend
docker compose restart backend
```

## 7. Atualizacao de componentes e versoes

As imagens construidas localmente recebem tags configuradas no `.env`. Altere somente a tag do componente que sera reconstruido e execute o build daquele servico. Exemplo para atualizar o backend para `1.1.0`:

```dotenv
BACKEND_TAG=1.1.0
```

```bash
docker compose build backend
docker compose up -d --no-deps --scale backend=3 backend
```

Frontend:

```dotenv
FRONTEND_TAG=1.1.0
```

```bash
docker compose build frontend
docker compose up -d --no-deps frontend
```

Documentacao:

```dotenv
DOCS_TAG=1.1.0
```

```bash
docker compose build docs
docker compose up -d --no-deps docs
```

PostgreSQL usa imagem oficial controlada por `POSTGRES_IMAGE`, por exemplo `postgres:16-alpine`. Para atualizar a versao, altere essa variavel no `.env`, consulte as notas oficiais de migracao do PostgreSQL e faca backup antes da mudanca. Atualizacoes de versao principal do PostgreSQL podem exigir migracao de dados; nao basta trocar a tag e presumir compatibilidade.

Para distribuicao em outra maquina ou em um registry, publique as imagens com tags versionadas e substitua `build` por `image` (ou mantenha ambos durante o desenvolvimento). Configure `BACKEND_IMAGE`, `FRONTEND_IMAGE` e `DOCS_IMAGE` com o endereco completo do registry e execute `docker compose pull` seguido de `docker compose up -d`. Nao use `latest` como unica identificacao de release.

## 8. Validacao funcional

Verifique a configuracao antes de subir:

```bash
docker compose config
```

Verifique os containers e suas replicas:

```bash
docker compose ps
docker compose ps backend
```

Verifique a API pelo NGINX (a resposta esperada e `status: ok`):

```bash
curl http://localhost:8080/health
```

Verifique a documentacao:

```bash
curl -I http://localhost:8081
```

Para validar a persistencia e o balanceamento de forma funcional, crie uma partida pela interface e envie palpites. As requisicoes podem chegar a replicas diferentes; como todas usam o mesmo PostgreSQL, o identificador criado deve continuar valido. A configuracao de balanceamento tambem pode ser inspecionada com `docker compose exec frontend nginx -T`.

O teste de reinicializacao deve ser feito em ambiente de desenvolvimento, encerrando o processo principal de apenas uma replica. No ambiente utilizado para validar este projeto, a replica foi identificada pelo PID do host e o processo foi encerrado por um container auxiliar com o namespace de processos do host:

```powershell
$backendId = (docker compose ps -q backend | Select-Object -First 1).Trim()
$hostPid = docker inspect $backendId --format '{{.State.Pid}}'
$backendImage = docker inspect $backendId --format '{{.Config.Image}}'

# Confirme que o PID corresponde ao processo do backend antes de encerrá-lo.
docker run --rm --pid=host --entrypoint sh $backendImage -c "cat /proc/$hostPid/comm"

# Simula a falha do processo principal da replica selecionada.
docker run --rm --pid=host --entrypoint sh $backendImage -c "kill -9 $hostPid"
Start-Sleep -Seconds 10

# O container deve voltar a running e o RestartCount deve aumentar.
docker inspect $backendId --format 'Status={{.State.Status}} | Restart={{.HostConfig.RestartPolicy.Name}} | RestartCount={{.RestartCount}}'
```

No teste realizado, a replica voltou a executar, ficou saudável e apresentou `RestartCount=1`. A parada manual por `docker stop` nao e um teste confiavel dessa politica, pois o Docker trata a acao como uma interrupcao solicitada pelo operador. Um healthcheck em estado `unhealthy`, por si so, tambem nao dispara a politica `restart` enquanto o processo principal continuar ativo.

### Resultados observados nesta entrega

| Verificacao | Evidencia | Resultado |
|---|---|---|
| Inicializacao dos servicos | PostgreSQL, backend, frontend e documentacao em estado saudavel | Aprovado |
| Escala do backend | Tres replicas executadas com `docker compose up -d --scale backend=3` | Aprovado |
| API pelo NGINX | 30 requisicoes `GET /health` respondidas sem falhas | Aprovado |
| Balanceamento | Logs do NGINX registraram requisicoes encaminhadas aos tres enderecos IP das replicas | Aprovado |
| Reinicializacao automatica | Replica voltou a `running` e saudavel; contador observado em `RestartCount=1` | Aprovado |
| Persistencia PostgreSQL | Consulta `COUNT(*)` retornou 8 partidas antes e depois de reiniciar o banco | Aprovado |

Os resultados acima correspondem aos testes executados no ambiente de desenvolvimento desta entrega. O teste de persistencia reiniciou somente o servico `database`; o volume `postgres_data` nao foi removido.

## 9. Encerramento

```bash
docker compose down
```

Esse comando remove containers e redes do projeto, preservando o volume do banco.

## 10. Arquivos principais

- `docker-compose.yml`: servicos, redes, volume, healthchecks, tags e dependencias.
- `backend/Dockerfile`: imagem da API Flask.
- `frontend/Dockerfile`: build React em Node e servidor NGINX.
- `frontend/default.conf`: arquivos estaticos, proxy reverso e upstream balanceado.
- `docs/Dockerfile`: build do MkDocs e servidor da documentacao.
- `.env.example`: exemplo de configuracao de portas, credenciais e tags.
- `.dockerignore`: reduz o contexto de build da raiz e exclui arquivos locais, credenciais e ambientes virtuais; mantem `.git` no contexto porque o build da documentacao utiliza o historico para as datas de revisao.
- `frontend/.dockerignore`: reduz o contexto de build do frontend, excluindo dependencias e artefatos locais.

## 11. Decisoes e limitacoes

- O PostgreSQL e compartilhado pelas replicas Flask para que o estado das partidas nao dependa de uma instancia especifica.
- O volume nomeado separa os dados persistentes do ciclo de vida dos containers.
- O NGINX serve o React e encaminha a API, expondo uma unica URL para o navegador.
- O Compose escala o backend no mesmo host; nao fornece por si so distribuicao multi-host.
- `restart: unless-stopped` recupera encerramentos de processo, mas nao reinicia containers apenas por estarem `unhealthy`.
- A troca da tag de imagem do PostgreSQL exige cuidado especial com compatibilidade e backup.
- As senhas padrao do `.env.example` sao apenas para ambiente local/academico; substitua-as em ambientes compartilhados.

# Documentação MkDocs

O site de documentação reúne o guia do usuário e as regras do jogo, a
arquitetura, frontend e backend, testes, Docker e Docker Compose. Também
apresenta guias de Kubernetes, manifestos, kubectl, k3d e Helm, além dos
comandos e evidências da construção e dos testes do Guess Game.

Para construir e iniciar **somente a documentação**, execute na raiz de um
clone Git, com o Docker em execução:

```bash
docker compose up -d --no-deps --build docs
docker compose ps docs
```

O build gera o site estático com MkDocs e o publica em um container NGINX.
O comando não inicia os serviços do jogo nem altera o cluster Kubernetes.
O build precisa de acesso às imagens e dependências e usa o histórico `.git`
para as datas de revisão. O arquivo `.env` é opcional para esse serviço:
sem sobrescrita de `DOCS_PORT`, a porta é **8081** no computador e **80**
no container. Se `DOCS_PORT` estiver definido, use a porta configurada.

Abra **http://localhost:8081** ou, se a porta foi alterada,
`http://localhost:<DOCS_PORT>`. Para verificar a resposta no Linux:

```bash
curl -I http://localhost:8081
```

No PowerShell:

```powershell
(Invoke-WebRequest http://localhost:8081 -UseBasicParsing).StatusCode
```

O esperado é HTTP `200`. Depois de alterar os arquivos de documentação,
execute novamente o comando de build acima para atualizar o site estático.
Para interromper somente esse container, sem remover dados do jogo:

```bash
docker compose stop docs
```
