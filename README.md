# Guess Game — infraestrutura com Docker Compose

Projeto de conteinerizacao do jogo de adivinhacao original [fams/guess_game](https://github.com/fams/guess_game). O foco deste repositorio e a infraestrutura: Docker Compose, PostgreSQL, NGINX, proxy reverso e balanceamento entre replicas Flask. A implementacao original do jogo e a base da solucao; as alteracoes devem se concentrar na infraestrutura e na documentacao.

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

```bash
git clone <URL_DO_SEU_REPOSITORIO>
cd <PASTA_DO_REPOSITORIO>
cp .env.example .env
docker compose config
docker compose up --build -d --scale backend=3
```

No Windows PowerShell, copie o arquivo de ambiente com:

```powershell
Copy-Item .env.example .env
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
