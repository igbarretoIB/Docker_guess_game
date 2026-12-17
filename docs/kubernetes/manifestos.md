# Manifestos Kubernetes: conceitos e exemplos do Guess Game

Este documento explica o que são manifestos Kubernetes, como são
estruturados e como os arquivos do Guess Game definem frontend, backend,
banco de dados e escalabilidade. Para instalar e testar o sistema, consulte o
[guia Kubernetes passo a passo](kubernetes.md).

!!! note "Como ler os exemplos"
    Os trechos marcados como **simplificados** omitem campos para destacar um
    conceito; não substituem o chart. Saídas identificadas como
    **ilustrativas** não são registro de execução. Os arquivos reais estão em
    `k8s/guessgame` na raiz do repositório.

## 1. O que é um manifesto Kubernetes?

Um **manifesto** é uma descrição de um ou mais objetos da API Kubernetes,
normalmente escrita em YAML, embora JSON também seja aceito. Ele informa,
por exemplo, qual imagem executar, quais portas expor, como obter
configurações e quanto armazenamento solicitar.

O manifesto descreve principalmente o **estado desejado**. Depois que o
objeto chega à API Kubernetes, os controladores observam seu estado e tentam
conciliá-lo com a configuração solicitada. Esse processo é chamado de
**reconciliação**.

Exemplo: um Deployment que solicita uma réplica do frontend expressa o desejo
de manter uma instância. Se o Pod desaparecer, os controladores tentam criar
outro. Isso não garante sucesso imediato: a nova instância pode, por exemplo,
ficar aguardando recursos ou a disponibilidade da imagem.

**Manifesto não é imagem Docker.** A imagem contém a aplicação; o manifesto
descreve como o Kubernetes deve utilizá-la. Também não é a mesma coisa que
um container: o container é uma instância da imagem em execução.

### Fluxo do projeto

```mermaid
flowchart LR
    V["values.yaml"] --> H["Helm"]
    T["templates/*.yaml"] --> H
    H --> M["Manifestos renderizados"]
    M --> API["API Kubernetes"]
    API --> C["Controladores"]
    C --> O["Pods, Services, PVC e HPA"]
```

No Guess Game, os arquivos em `templates/` contêm expressões Helm, como
`{{ .Values.images.backend }}`. O Helm combina os templates com
`values.yaml` e gera manifestos Kubernetes comuns. **Não execute
`kubectl apply` diretamente sobre os templates não renderizados**: eles não
são YAML Kubernetes pronto para a API.

O Helm também registra um **release**, permitindo consultar e atualizar a
instalação. Para manter a gestão consistente, utilize o Helm para instalar
ou atualizar este projeto, em vez de aplicar manualmente sobre o mesmo release
os YAMLs de exemplo deste documento.

## 2. Organização dos arquivos do Guess Game

```text
k8s/
└── guessgame/
    ├── Chart.yaml
    ├── values.yaml
    └── templates/
        ├── backend.yaml
        ├── database.yaml
        └── frontend.yaml
```

| Arquivo | Finalidade | Objetos produzidos |
|---|---|---|
| `Chart.yaml` | Metadados do pacote Helm | Não é, por si só, um objeto Kubernetes |
| `values.yaml` | Valores usados na renderização | Não é aplicado diretamente à API |
| `templates/backend.yaml` | Define API, rede interna e escala | Service, Deployment e HPA |
| `templates/database.yaml` | Define banco, acesso e armazenamento | Secret, PVC, Service e Deployment |
| `templates/frontend.yaml` | Define configuração NGINX e interface | ConfigMap, Service e Deployment |

O namespace `guessgame` é criado pelo Helm quando o comando de instalação
usa `--create-namespace`; não há um manifesto `Namespace` próprio no chart.
O Metrics Server, CoreDNS e a StorageClass padrão pertencem ao ambiente k3s,
não são criados pelos templates da aplicação.

O separador YAML `---` permite escrever vários documentos no mesmo arquivo.
Por isso, por exemplo, `backend.yaml` contém três objetos distintos. Cada um
é processado como um recurso da API, mesmo estando no mesmo arquivo-fonte.

## 3. Estrutura básica de um objeto

Um objeto Kubernetes típico contém:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: backend
spec:
  selector:
    app: guessgame-backend
  ports:
    - port: 5000
      targetPort: 5000
```

Esse exemplo corresponde ao Service do backend do Guess Game.

| Campo | Função |
|---|---|
| `apiVersion` | Seleciona o grupo e a versão da API que interpretam o objeto |
| `kind` | Define o tipo do recurso, por exemplo `Service` |
| `metadata` | Identifica o objeto e contém dados como nome, namespace, labels e annotations |
| `spec` | Descreve o estado desejado específico do tipo de objeto |
| `status` | Apresenta estado observado, normalmente preenchido pelos controladores |

Nem todo tipo tem uma estrutura `spec` igual: `ConfigMap` usa, por exemplo,
`data`, e `Secret` pode usar `data` ou `stringData`. A lista de campos válidos
depende do `kind` e da versão da API.

### 3.1. `apiVersion`

`v1` identifica recursos do grupo principal, como `Service`, `ConfigMap`,
`Secret` e `PersistentVolumeClaim`. `apps/v1` identifica o grupo `apps`,
utilizado por `Deployment`; `autoscaling/v2` identifica a API do HPA usado no
projeto.

É possível consultar os tipos conhecidos pelo cluster:

```bash
kubectl api-resources
kubectl explain deployment
kubectl explain deployment.spec.template
kubectl explain horizontalpodautoscaler.spec
```

Os comandos `kubectl` consultam o cluster selecionado no kubeconfig. Antes
de executá-los, confirme o contexto com `kubectl config current-context`.

### 3.2. `metadata`

`metadata.name` identifica um objeto dentro do seu escopo. Recursos como
Deployments e Services pertencem a um namespace; nomes iguais podem existir
em namespaces diferentes. Já objetos como nós e StorageClasses são de escopo
do cluster.

**Labels** são pares chave/valor úteis para selecionar e organizar objetos.
**Annotations** também armazenam metadados, mas não são utilizadas como
seletores de labels. No Guess Game, a label `app: guessgame-backend` permite
associar o Service aos Pods do backend.

```bash
kubectl -n guessgame get pods --show-labels
kubectl -n guessgame get pods -l app=guessgame-backend
```

### 3.3. `spec` e `status`

`spec` descreve o que se espera do objeto: imagem, quantidade de réplicas ou
portas, conforme o tipo. `status` descreve o que o Kubernetes observou, como
réplicas disponíveis e condições. Geralmente não se escreve `status` no
manifesto: o cluster o atualiza.

```bash
kubectl -n guessgame describe deployment guessgame-backend
kubectl -n guessgame get deployment guessgame-backend -o yaml
```

O YAML obtido da API contém campos preenchidos pelo servidor, incluindo
`status` e metadados gerados. Não o confunda com uma cópia idêntica do
template original.

## 4. Como ler YAML

YAML usa **indentação com espaços** para representar estrutura. Não use
tabulações para indentar. Um par `chave: valor` define um campo; `-` inicia
um elemento de lista:

```yaml
ports:
  - port: 5000
    targetPort: 5000
```

Nesse exemplo, `ports` é uma lista com um elemento. `port` e `targetPort`
fazem parte do mesmo item. Alterar a indentação pode alterar o significado ou
tornar o documento inválido.

O símbolo `|` inicia um texto de várias linhas, usado no ConfigMap do NGINX.
Valores que precisam ser strings podem ser colocados entre aspas:

```yaml
data:
  exemplo.conf: |
    primeira linha
    segunda linha
```

Esse trecho é **ilustrativo** e não cria nenhum recurso por si só. YAML
válido ainda pode ser rejeitado pela API se campos, tipos ou versões não
forem válidos para o objeto Kubernetes.

## 5. Helm: templates e valores

O `values.yaml` do projeto contém, entre outros, os seguintes valores:

```yaml
images:
  backend: igbarretoib/guessgame-backend:k8s-1.0.1
  frontend: igbarretoib/guessgame-frontend:k8s-1.0.0
  database: postgres:16-alpine

database:
  name: guessgame
  user: guessuser
  password: guesspassword
  storage: 1Gi

backend:
  minReplicas: 1
  maxReplicas: 3
  targetCPUUtilizationPercentage: 50
  resources:
    requests:
      cpu: 100m
      memory: 128Mi
    limits:
      cpu: 500m
      memory: 512Mi

frontend:
  replicas: 1
```

O template do backend contém, por exemplo:

```yaml
image: {{ .Values.images.backend | quote }}
```

Na renderização, `.Values.images.backend` obtém a imagem de `values.yaml` e
`quote` a escreve como string. O resultado é equivalente a:

```yaml
image: "igbarretoib/guessgame-backend:k8s-1.0.1"
```

A expressão `toYaml .Values.backend.resources | nindent 12`, usada no
template, converte o mapa de recursos para YAML e o indenta para encaixá-lo
no campo do container.

Para validar e inspecionar sem alterar o cluster, na raiz do projeto:

```bash
helm lint ./k8s/guessgame
helm template guessgame ./k8s/guessgame --namespace guessgame
```

No PowerShell:

```powershell
helm lint .\k8s\guessgame
helm template guessgame .\k8s\guessgame --namespace guessgame
```

O comando `helm template` imprime os objetos renderizados, mas não os
instala. O namespace indicado é parte do contexto de renderização; os
templates deste projeto não precisam declarar `metadata.namespace` em cada
objeto. Na instalação, `helm upgrade --install ... --namespace guessgame
--create-namespace` cria o namespace se necessário e instala os objetos nele.

!!! warning "A saída pode conter credenciais"
    A renderização inclui o Secret do banco, com a senha demonstrativa do
    chart. `helm template`, `helm get manifest` e, dependendo dos valores,
    `helm get values` podem expor credenciais. Não compartilhe nem registre
    essas saídas se valores reais forem utilizados.

## 6. Manifestos do backend

O arquivo `templates/backend.yaml` define um Service, um Deployment e um HPA.
Eles têm funções diferentes: descoberta de rede, execução da aplicação e
ajuste de escala.

### 6.1. Service do backend

```yaml
apiVersion: v1
kind: Service
metadata:
  name: backend
spec:
  selector:
    app: guessgame-backend
  ports:
    - port: 5000
      targetPort: 5000
```

| Campo | Significado |
|---|---|
| `name: backend` | Nome estável usado pelo frontend para encontrar a API |
| `selector` | Seleciona Pods com a label `app: guessgame-backend` |
| `port: 5000` | Porta exposta pelo Service dentro do cluster |
| `targetPort: 5000` | Porta de destino nos Pods selecionados |

Como o tipo não foi declarado, o padrão é `ClusterIP`: o Service é interno.
O endereço `backend:5000` é resolvido pelo DNS do cluster no namespace
`guessgame`. Os IPs dos Pods podem mudar; o nome do Service permanece.

```bash
kubectl -n guessgame get service backend
kubectl -n guessgame get endpointslice -l kubernetes.io/service-name=backend
```

Se não houver endpoints prontos, verifique as labels dos Pods, seu estado de
readiness e os eventos. O Service não inicia o backend por conta própria.

### 6.2. Deployment do backend

O template completo inclui variáveis, sondas e recursos. Este é um trecho
**simplificado e renderizado**:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: guessgame-backend
spec:
  selector:
    matchLabels:
      app: guessgame-backend
  template:
    metadata:
      labels:
        app: guessgame-backend
    spec:
      containers:
        - name: backend
          image: "igbarretoib/guessgame-backend:k8s-1.0.1"
          ports:
            - containerPort: 5000
          resources:
            requests:
              cpu: 100m
              memory: 128Mi
            limits:
              cpu: 500m
              memory: 512Mi
```

- `selector.matchLabels` identifica os Pods gerenciados pelo Deployment.
- `template.metadata.labels` atribui labels aos Pods criados. Elas devem
  corresponder ao seletor do Deployment e, para receber tráfego, ao seletor
  do Service.
- `template.spec.containers` descreve os containers de cada Pod.
- `image` aponta para a imagem publicada pelo aluno no Docker Hub.
- `containerPort` documenta a porta do container; não publica a porta no host.
- `requests` informa requisitos usados, entre outros fins, pelo scheduler.
- `limits` define limites de recursos para o container.

`100m` corresponde a 0,1 CPU e `500m` a 0,5 CPU; `Mi` é uma unidade binária
de memória. Limitar CPU pode causar *throttling*; ultrapassar a memória
permitida pode causar encerramento por falta de memória. Esses valores não
garantem desempenho fixo.

O chart não define `spec.replicas` para esse Deployment: o HPA ajusta a
escala desejada após a criação. O Deployment cria e gerencia ReplicaSets,
que mantêm os Pods necessários.

#### Variáveis de ambiente e Secret

O backend precisa saber que usa PostgreSQL e como localizá-lo. Trechos
presentes no template:

```yaml
- name: FLASK_DB_TYPE
  value: postgres
- name: FLASK_DB_HOST
  value: database
- name: FLASK_DB_NAME
  value: {{ .Values.database.name | quote }}
- name: FLASK_DB_USER
  valueFrom:
    secretKeyRef:
      name: guessgame-database
      key: username
- name: FLASK_DB_PASSWORD
  valueFrom:
    secretKeyRef:
      name: guessgame-database
      key: password
```

`FLASK_DB_HOST=database` aponta para o Service do PostgreSQL. O nome do banco
vem dos valores Helm; usuário e senha são lidos do Secret
`guessgame-database`. A sintaxe `{{ ... }}` só se torna um valor Kubernetes
após a renderização pelo Helm.

#### Sondas de disponibilidade

Trecho do template:

```yaml
startupProbe:
  httpGet:
    path: /health
    port: 5000
  failureThreshold: 30
  periodSeconds: 5
readinessProbe:
  httpGet:
    path: /health
    port: 5000
  periodSeconds: 5
livenessProbe:
  httpGet:
    path: /health
    port: 5000
  periodSeconds: 10
```

- **Startup:** protege a inicialização antes que as demais sondas atuem; se
  falhar repetidamente até o limite, o container é reiniciado.
- **Readiness:** indica se o Pod está pronto para tráfego normal do Service.
- **Liveness:** detecta falhas persistentes que levam ao reinício do container.

`/health` verifica a resposta HTTP da aplicação; **não testa uma consulta ao
PostgreSQL**. O kubelet executa as sondas segundo o manifesto e os padrões
Kubernetes aplicáveis aos campos omitidos.

### 6.3. HPA do backend

Trecho **renderizado** com os valores padrão:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: guessgame-backend
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: guessgame-backend
  minReplicas: 1
  maxReplicas: 3
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 50
```

`scaleTargetRef` identifica o Deployment controlado. O HPA tenta ajustar
réplicas entre 1 e 3 com base em CPU, cuja meta é 50% do request. Para um
request de `100m`, isso corresponde simplificadamente a uma média de `50m`
por Pod. A decisão real considera métricas disponíveis, arredondamento,
políticas de estabilização e outros detalhes do controlador.

O HPA precisa da API de métricas, normalmente fornecida pelo Metrics Server
no k3s. Ele pode apresentar `<unknown>` enquanto métricas não estiverem
disponíveis.

```bash
kubectl -n guessgame get hpa
kubectl -n guessgame describe hpa guessgame-backend
kubectl -n guessgame top pods
```

O procedimento de geração de carga e os resultados observados encontram-se
nas seções 8 e 12 do [guia Kubernetes](kubernetes.md).

## 7. Manifestos do banco de dados

O arquivo `templates/database.yaml` contém Secret, PVC, Service e Deployment.

### 7.1. Secret

Trecho **renderizado com as credenciais demonstrativas públicas** do projeto:

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: guessgame-database
type: Opaque
stringData:
  username: "guessuser"
  password: "guesspassword"
```

`Opaque` é um tipo genérico de Secret. `stringData` permite fornecer strings
na criação ou atualização; o servidor as processa para o campo `data` do
objeto. A representação em base64 **não é criptografia**.

As credenciais acima são apenas para laboratório, já estão públicas e não
devem ser reutilizadas em serviços reais. Secrets requerem controle de acesso
à API, políticas de armazenamento adequadas e gestão apropriada de
credenciais. Não coloque senhas reais no Git ou em saídas de comandos.

No template, as strings são obtidas de `database.user` e
`database.password` em `values.yaml`. O PostgreSQL as usa na inicialização e
o backend as usa para conectar. Alterar a senha no chart **não altera
automaticamente** uma senha já gravada no banco do volume existente.

### 7.2. PersistentVolumeClaim

Trecho **renderizado**:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: guessgame-database
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 1Gi
```

O PVC solicita `1Gi` de armazenamento. `ReadWriteOnce` permite montagem de
leitura/escrita por um único nó, não necessariamente por um único Pod. Como
o chart não fixa `storageClassName`, o cluster precisa fornecer uma
StorageClass padrão adequada ou outra configuração de provisionamento.

O PV é o recurso de armazenamento associado ao PVC. No k3s típico deste
guia, `local-path` pode provisioná-lo dinamicamente. Seu conteúdo depende do
armazenamento local; um PVC não é backup nem garante sobrevivência à exclusão
do cluster.

```bash
kubectl -n guessgame get pvc
kubectl -n guessgame describe pvc guessgame-database
kubectl get pv
kubectl get storageclass
```

`Bound` significa que o pedido foi associado a um PV; `Pending` exige examinar
eventos, StorageClass e disponibilidade do provisionador.

### 7.3. Service do PostgreSQL

```yaml
apiVersion: v1
kind: Service
metadata:
  name: database
spec:
  selector:
    app: guessgame-database
  ports:
    - port: 5432
      targetPort: 5432
```

O nome `database` é o endereço usado por `FLASK_DB_HOST` no backend. O
Service encaminha conexões para Pods com a label correspondente, na porta
5432. Como o tipo não é declarado, utiliza `ClusterIP` por padrão: o banco
não é publicado diretamente no host por esse manifesto.

### 7.4. Deployment do PostgreSQL

O Deployment configura uma réplica e estratégia `Recreate`. Trecho
**simplificado**:

```yaml
spec:
  replicas: 1
  strategy:
    type: Recreate
  template:
    spec:
      containers:
        - name: postgres
          image: "postgres:16-alpine"
          env:
            - name: PGDATA
              value: /var/lib/postgresql/data/pgdata
          volumeMounts:
            - name: data
              mountPath: /var/lib/postgresql/data
      volumes:
        - name: data
          persistentVolumeClaim:
            claimName: guessgame-database
```

`volumeMounts` monta no container o volume identificado por `data`; `volumes`
associa esse nome ao PVC. `PGDATA` aponta para o diretório de dados no volume.
`Recreate` evita que o Deployment mantenha o Pod antigo e o novo ativos
simultaneamente durante a substituição.

O manifesto completo também injeta `POSTGRES_DB`, `POSTGRES_USER` e
`POSTGRES_PASSWORD`. Suas sondas executam `pg_isready` para avaliar a
disponibilidade do servidor PostgreSQL. Uma única réplica não fornece alta
disponibilidade do banco.

## 8. Manifestos do frontend

O arquivo `templates/frontend.yaml` define ConfigMap, Service e Deployment.

### 8.1. ConfigMap do NGINX

Trecho **simplificado** da configuração:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: guessgame-frontend-nginx
data:
  default.conf: |
    server {
      listen 80;
      root /usr/share/nginx/html;
      index index.html;
      location = /create {
        proxy_pass http://backend:5000;
        proxy_set_header Host $host;
      }
      location / {
        try_files $uri $uri/ /index.html;
      }
    }
```

O arquivo real inclui também as rotas `/guess/` e `/health`. `data` contém
um arquivo de configuração textual. O NGINX serve os arquivos React e
encaminha chamadas da API ao Service `backend`; o navegador usa a mesma
origem para interface e API.

O Deployment monta `default.conf` em `/etc/nginx/conf.d/default.conf` usando
`subPath`. Alterações no ConfigMap não são propagadas automaticamente para
esse arquivo montado. Após atualização planejada da configuração, é
necessário reiniciar o Deployment de forma controlada para os novos Pods
receberem o arquivo.

### 8.2. Service do frontend

```yaml
apiVersion: v1
kind: Service
metadata:
  name: frontend
spec:
  type: ClusterIP
  selector:
    app: guessgame-frontend
  ports:
    - port: 80
      targetPort: 80
```

O Service interno seleciona os Pods do frontend na porta 80. O projeto não
exige Ingress. Para abrir a interface no computador que executa `kubectl`:

```bash
kubectl -n guessgame port-forward service/frontend 8080:80
```

`8080` é a porta local e `80` é a porta do Service. Mantenha o comando em
execução e acesse `http://localhost:8080`. Para a OVA, veja os detalhes de
localidade e túnel SSH no [guia Kubernetes](kubernetes.md).

### 8.3. Deployment do frontend

Trecho **simplificado e renderizado**:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: guessgame-frontend
spec:
  replicas: 1
  selector:
    matchLabels:
      app: guessgame-frontend
  template:
    metadata:
      labels:
        app: guessgame-frontend
    spec:
      containers:
        - name: frontend
          image: "igbarretoib/guessgame-frontend:k8s-1.0.0"
          ports:
            - containerPort: 80
          volumeMounts:
            - name: nginx-config
              mountPath: /etc/nginx/conf.d/default.conf
              subPath: default.conf
      volumes:
        - name: nginx-config
          configMap:
            name: guessgame-frontend-nginx
```

`replicas: 1` vem de `frontend.replicas` em `values.yaml`. O volume
`nginx-config` obtém o conteúdo do ConfigMap; o `volumeMount` monta somente
a chave `default.conf` no caminho esperado pelo NGINX. O manifesto completo
inclui sondas HTTP de readiness e liveness na rota `/`.

## 9. Relacionamento entre os manifestos

```mermaid
flowchart LR
    BROWSER["Navegador"] --> PF["port-forward"]
    PF --> FS["Service frontend"]
    FS --> FP["Pod frontend + ConfigMap"]
    FP --> BS["Service backend"]
    BS --> BP["Pods backend + Secret"]
    HPA["HPA + Metrics Server"] --> BP
    BP --> DS["Service database"]
    DS --> DP["Pod PostgreSQL + Secret"]
    DP --> PVC["PVC / PV"]
```

Na criação de uma partida, o navegador envia a requisição ao frontend; o
NGINX encaminha para `backend:5000`; o Service seleciona um backend pronto;
e o backend acessa o banco por `database:5432`. Os arquivos do PostgreSQL
são armazenados no volume associado ao PVC. O HPA pode ajustar o número
de Pods backend, que continuam compartilhando o mesmo banco.

## 10. Validar, instalar e inspecionar

Execute a partir da raiz do repositório. `helm lint` e `helm template` não
instalam recursos; os comandos `kubectl` exigem cluster acessível e contexto
correto. A instalação só deve ser executada em um cluster autorizado.

```bash
kubectl config current-context
helm lint ./k8s/guessgame
helm template guessgame ./k8s/guessgame --namespace guessgame
helm upgrade --install guessgame ./k8s/guessgame \
  --namespace guessgame --create-namespace --wait --timeout 10m
kubectl -n guessgame get deployments,pods,services,pvc,hpa
```

No PowerShell, execute a instalação em uma linha, conforme o
[guia de instalação](kubernetes.md). A renderização pode revelar o Secret
demonstrativo; não registre saídas com credenciais reais.

Saída **ilustrativa**, que varia conforme o ambiente:

```text
NAME                                 READY   UP-TO-DATE   AVAILABLE
deployment.apps/guessgame-backend    1/1     1            1
deployment.apps/guessgame-database   1/1     1            1
deployment.apps/guessgame-frontend   1/1     1            1
```

Para investigar um recurso:

```bash
kubectl -n guessgame describe deployment guessgame-backend
kubectl -n guessgame get pods -o wide
kubectl -n guessgame describe pod NOME_DO_POD
kubectl -n guessgame get events --sort-by=.lastTimestamp
```

Substitua `NOME_DO_POD` pelo nome retornado em `get pods`. Erros de YAML ou
template aparecem em `helm lint`/renderização; erros de agendamento, imagem,
volume ou inicialização aparecem frequentemente nos eventos do Pod ou PVC.
Uma renderização válida, por si só, não prova que a aplicação funciona.

## 11. Referências

- [Objetos Kubernetes](https://kubernetes.io/docs/concepts/overview/working-with-objects/)
- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Services](https://kubernetes.io/docs/concepts/services-networking/service/)
- [ConfigMaps](https://kubernetes.io/docs/concepts/configuration/configmap/)
- [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)
- [Volumes persistentes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)
- [Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/)
- [Documentação de charts Helm](https://helm.sh/docs/topics/charts/)
