# Camada Repository — Persistência de Dados

## 1. Introdução

A camada `repository` é responsável por centralizar as operações de armazenamento e recuperação dos dados das partidas do Guess Game.

Ela funciona como uma intermediária entre a aplicação Flask e os mecanismos utilizados para persistir as informações. Dessa forma, as rotas da API não precisam conhecer os detalhes de implementação de cada banco de dados.

O projeto implementa quatro estratégias de persistência:

| Implementação | Tecnologia | Tipo de armazenamento |
|---|---|---|
| `PostgresRepository` | PostgreSQL | Banco relacional em servidor |
| `SQLiteRepository` | SQLite | Banco relacional em arquivo local |
| `DynamoDBRepository` | Amazon DynamoDB | Banco NoSQL gerenciado na AWS |
| `HashRepository` | Dicionário Python | Memória do processo |

As quatro implementações seguem o mesmo contrato definido pela classe abstrata `Repository`, permitindo que a aplicação utilize qualquer uma delas por meio dos mesmos métodos: `store()` e `retrieve()`.

Essa arquitetura reduz o acoplamento entre as regras de negócio e a tecnologia de armazenamento.

> **Importante:** embora as quatro implementações estejam presentes no código, o `docker-compose.yml` fornecido configura o backend para utilizar PostgreSQL. As outras estratégias podem ser selecionadas por configuração, respeitando suas dependências e requisitos de execução.

## 2. Organização dos arquivos

A camada está localizada no diretório `repository/`, na raiz do projeto:

```text
Kubernetes_guess_game/
│
├── guess/
│   ├── __init__.py
│   ├── game_routes.py
│   └── discover.py
│
├── repository/
│   ├── __init__.py
│   ├── entities.py
│   ├── hash.py
│   ├── sqlite.py
│   ├── postgres.py
│   └── dynamodb.py
│
├── backend/
│   └── Dockerfile
│
├── run.py
├── requirements.txt
└── docker-compose.yml
```

Cada arquivo possui uma responsabilidade específica:

| Arquivo | Responsabilidade |
|---|---|
| `__init__.py` | Identifica e documenta o pacote `repository` |
| `entities.py` | Define a interface abstrata `Repository` |
| `hash.py` | Implementa armazenamento temporário em memória |
| `sqlite.py` | Implementa persistência em banco SQLite |
| `postgres.py` | Implementa persistência em PostgreSQL |
| `dynamodb.py` | Implementa persistência no Amazon DynamoDB |

A separação permite manter cada integração independente, sem misturar os detalhes de acesso de um banco com os de outro.

## 3. Padrão de projeto Repository

O projeto utiliza o padrão de projeto Repository (*Repository Pattern*).

Esse padrão propõe separar a lógica responsável por acessar e armazenar dados das demais regras da aplicação.

No Guess Game, as rotas Flask precisam armazenar uma nova partida e recuperar uma partida existente. Em vez de executar comandos SQL ou chamadas específicas da AWS diretamente nas rotas, elas utilizam os métodos disponibilizados pelo repositório associado à aplicação.

O fluxo é:

```mermaid
flowchart TD
    A[Cliente HTTP] --> B[Rotas Flask]
    B --> C[app.db]
    C --> D{Implementação selecionada}
    D --> E[PostgresRepository]
    D --> F[SQLiteRepository]
    D --> G[DynamoDBRepository]
    D --> H[HashRepository]
    E --> I[(PostgreSQL)]
    F --> J[(Arquivo SQLite)]
    G --> K[(Amazon DynamoDB)]
    H --> L[Memória Python]
```

A aplicação utiliza `app.db` como ponto de acesso ao repositório. O objeto atribuído a essa propriedade depende da configuração utilizada na inicialização do Flask.

### 3.1. Vantagens dessa arquitetura

- **Desacoplamento:** as rotas não precisam conhecer a tecnologia de persistência.
- **Flexibilidade:** é possível selecionar outra implementação sem reescrever as chamadas `store()` e `retrieve()`.
- **Manutenção:** cada integração fica concentrada em seu próprio módulo.
- **Testabilidade:** é possível utilizar um repositório em memória durante os testes.
- **Organização:** a lógica de acesso aos dados fica separada das regras do jogo e do tratamento das requisições HTTP.

## 4. Interface abstrata: `entities.py`

O arquivo `entities.py` define a classe abstrata `Repository`, que estabelece o contrato que todas as implementações devem seguir.

Para isso, utiliza o módulo `abc` do Python, responsável por fornecer recursos para criação de classes abstratas.

O código importa o módulo:

```python
import abc
```

Em seguida, declara a classe:

```python
class Repository(abc.ABC):
```

A herança de `abc.ABC` permite definir métodos abstratos, que devem ser implementados pelas classes concretas.

### 4.1. Método `store()`

O método `store()` define a operação de armazenamento de uma partida.

```python
@abc.abstractmethod
def store(self, id, data):
    pass
```

Parâmetros:

| Parâmetro | Descrição |
|---|---|
| `self` | Referência à instância do repositório |
| `id` | Identificador da partida |
| `data` | Dicionário com os dados da partida |

O método é abstrato porque a interface não determina como os dados serão armazenados. Cada implementação define sua própria estratégia.

Por exemplo:

- PostgreSQL utiliza `INSERT`.
- SQLite utiliza `INSERT`.
- DynamoDB utiliza `put_item()`.
- Hash utiliza a atribuição em um dicionário Python.

### 4.2. Método `retrieve()`

O método `retrieve()` define a operação de recuperação de uma partida.

```python
@abc.abstractmethod
def retrieve(self, id):
    pass
```

Recebe o identificador da partida e retorna os dados associados a ele.

Cada implementação realiza essa consulta de maneira diferente:

- PostgreSQL executa uma consulta SQL `SELECT`.
- SQLite executa uma consulta SQL `SELECT`.
- DynamoDB utiliza `get_item()`.
- Hash consulta um dicionário Python.

### 4.3. Por que utilizar uma classe abstrata?

A classe abstrata impede que uma implementação concreta seja considerada válida sem fornecer os métodos exigidos pelo contrato.

Por exemplo, uma implementação personalizada poderia ser criada assim:

```python
from repository.entities import Repository


class CustomRepository(Repository):

    def store(self, id, data):
        # Implementação do armazenamento
        pass

    def retrieve(self, id):
        # Implementação da recuperação
        pass
```

Se uma classe herdar de `Repository` e não implementar todos os métodos abstratos, não poderá ser instanciada normalmente.

Isso ajuda a garantir que os diferentes mecanismos de persistência disponibilizem as operações esperadas pela aplicação.

## 5. Estrutura dos dados armazenados

As implementações trabalham com informações associadas a uma partida.

Na rota de criação, o arquivo `guess/game_routes.py` prepara um dicionário com a seguinte estrutura:

```python
data = {
    "password": encoded_password,
    "attempts": []
}
```

Os campos representam:

| Campo | Descrição |
|---|---|
| `password` | Senha da partida codificada em Base64 |
| `attempts` | Estrutura inicial destinada às tentativas da partida |

O identificador da partida é gerado separadamente e utilizado como chave para localizar o registro.

Um exemplo ilustrativo dos dados enviados ao repositório:

```python
game_id = "aB12cD34"

data = {
    "password": "dGVzdGU=",
    "attempts": []
}

app.db.store(game_id, data)
```

A representação efetivamente armazenada depende da implementação selecionada.

**Observação sobre segurança:** Base64 é uma codificação, não um mecanismo de criptografia ou hash de senha. Portanto, não deve ser considerado uma proteção adequada para armazenar senhas em aplicações reais.

## 6. HashRepository: armazenamento em memória

O arquivo `hash.py` implementa a classe `HashRepository`.

Essa implementação utiliza um dicionário nativo do Python para armazenar os dados das partidas.

É a estratégia mais simples do projeto e não depende de um banco de dados externo.

### 6.1. Importação e declaração

```python
from .entities import Repository


class HashRepository(Repository):
```

A classe herda de `Repository` e implementa os métodos obrigatórios.

### 6.2. Inicialização

```python
def __init__(self):
    self.data = {}
```

O construtor cria um dicionário vazio.

Esse dicionário será utilizado para associar os identificadores das partidas aos seus respectivos dados.

Exemplo:

```python
self.data = {
    "aB12cD34": {
        "password": "dGVzdGU=",
        "attempts": []
    }
}
```

### 6.3. Armazenamento: `store()`

```python
def store(self, id, data: dict):
    self.data[id] = data
```

O método recebe o identificador e o dicionário da partida.

A instrução:

```python
self.data[id] = data
```

cria uma nova entrada no dicionário ou substitui o conteúdo existente caso a chave já esteja cadastrada.

Exemplo:

```python
repository = HashRepository()

repository.store(
    "aB12cD34",
    {
        "password": "dGVzdGU=",
        "attempts": []
    }
)
```

### 6.4. Recuperação: `retrieve()`

```python
def retrieve(self, id: str):
    return self.data[id]
```

O método utiliza o identificador para localizar a partida no dicionário.

Exemplo:

```python
game = repository.retrieve("aB12cD34")

print(game)
```

Resultado:

```python
{
    "password": "dGVzdGU=",
    "attempts": []
}
```

Caso o identificador não exista, o acesso ao dicionário gera uma exceção `KeyError`.

### 6.5. Características do HashRepository

- Armazena os dados exclusivamente na memória do processo.
- Não necessita de servidor ou arquivo de banco de dados.
- Não realiza persistência permanente.
- Os dados são perdidos quando o processo é encerrado.
- É utilizado automaticamente quando a aplicação é iniciada com `TESTING=True`.

**Quando utilizar:** principalmente em testes automatizados e cenários de desenvolvimento nos quais a persistência permanente não é necessária.

## 7. SQLiteRepository: armazenamento em arquivo local

O arquivo `sqlite.py` implementa a classe `SQLiteRepository`, que utiliza a biblioteca `sqlite3` do próprio Python.

O SQLite é um banco de dados relacional que armazena suas informações em um arquivo local, sem exigir a execução de um servidor de banco de dados independente.

### 7.1. Importações

```python
import sqlite3

from .entities import Repository
```

O módulo `sqlite3` disponibiliza os recursos necessários para:

- Abrir conexões com o banco.
- Criar tabelas.
- Executar comandos SQL.
- Consultar registros.
- Confirmar transações.

### 7.2. Inicialização

```python
class SQLiteRepository(Repository):

    def __init__(self, db_path):
        self.db_path = db_path
        self._create_game_table()
```

O construtor recebe o caminho do arquivo que será utilizado pelo SQLite.

O caminho é armazenado no atributo `self.db_path`.

Em seguida, chama `_create_game_table()` para garantir que a tabela necessária exista.

### 7.3. Criação da tabela

```python
def _create_game_table(self):
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS game (
            game_id TEXT PRIMARY KEY,
            password TEXT,
            attempts INTEGER
        )
    ''')

    conn.commit()
    conn.close()
```

Entendendo as operações:

1. `sqlite3.connect(self.db_path)` abre uma conexão com o arquivo SQLite. Caso o arquivo não exista, ele poderá ser criado.
2. `conn.cursor()` cria um cursor para executar comandos SQL.
3. `CREATE TABLE IF NOT EXISTS` cria a tabela `game` caso ela ainda não exista.
4. `conn.commit()` confirma a transação.
5. `conn.close()` encerra a conexão.

A tabela possui três colunas:

| Coluna | Tipo | Finalidade |
|---|---|---|
| `game_id` | `TEXT PRIMARY KEY` | Identificador único da partida |
| `password` | `TEXT` | Senha codificada |
| `attempts` | `INTEGER` | Quantidade de tentativas |

### 7.4. Armazenamento: `store()`

```python
def store(self, game_id, data: dict):
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO game (game_id, password, attempts)
        VALUES (?, ?, ?)
    ''', (game_id, data["password"], 0))

    conn.commit()
    conn.close()
```

O método abre uma conexão, cria um cursor e executa uma instrução `INSERT`.

Os valores são fornecidos separadamente por meio dos parâmetros `?`:

```python
(game_id, data["password"], 0)
```

Essa técnica evita a concatenação direta dos dados recebidos na instrução SQL.

Observe também que o método inicializa `attempts` com o valor inteiro `0`, independentemente do conteúdo de `data["attempts"]`.

### 7.5. Recuperação: `retrieve()`

```python
def retrieve(self, game_id):
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()

    cursor.execute('''
        SELECT game_id, password, attempts
        FROM game
        WHERE game_id = ?
    ''', (game_id,))

    result = cursor.fetchone()
    conn.close()

    if result:
        game_id, password, attempts = result

        return {
            "password": password,
            "attempts": attempts
        }

    return None
```

O método executa uma consulta `SELECT` utilizando o identificador da partida.

A instrução:

```python
WHERE game_id = ?
```

filtra os registros pelo identificador informado.

O método `fetchone()` recupera o primeiro resultado encontrado.

Se a partida existir, os dados são organizados em um dicionário Python. Caso contrário, o método retorna `None`.

### 7.6. Características do SQLiteRepository

- Armazenamento persistente em arquivo local.
- Não depende de servidor de banco de dados externo.
- Utiliza SQL para operações de leitura e escrita.
- Cria automaticamente a tabela `game`.
- Abre e fecha uma conexão para cada operação de persistência.

**Atenção ao caminho do arquivo:** a aplicação define um caminho padrão em `guess/__init__.py`, dentro do diretório `db/database.db`, relativo à raiz do projeto. O diretório de destino precisa existir e permitir escrita. A configuração `DB_PATH` pode substituir esse caminho.

**Quando utilizar:** em aplicações pequenas, ambientes locais, protótipos e cenários nos quais um banco relacional em arquivo seja suficiente.

## 8. PostgresRepository: armazenamento em PostgreSQL

O arquivo `postgres.py` implementa a classe `PostgresRepository`, responsável pela integração com o PostgreSQL utilizando a biblioteca `psycopg2`.

Diferentemente do SQLite, o PostgreSQL é um sistema gerenciador de banco de dados que normalmente executa como um serviço independente.

No Compose, ele é disponibilizado pelo serviço `database`. No Kubernetes,
um Deployment executa o PostgreSQL, o Service `database` fornece o endereço
e um PVC armazena os dados. O volume Compose e o PVC são independentes.

### 8.1. Importações

```python
import psycopg2

from .entities import Repository
```

A biblioteca `psycopg2` permite que o Python estabeleça conexões com o PostgreSQL e execute instruções SQL.

A dependência utilizada no projeto é:

```text
psycopg2-binary==2.9.9
```

### 8.2. Inicialização e conexão

```python
class PostgresRepository(Repository):

    def __init__(self, db_string):
        self.db_string = db_string
        self.conn = psycopg2.connect(self.db_string)
        self._create_game_table()
```

O construtor recebe uma string com os parâmetros de conexão.

A instrução:

```python
self.conn = psycopg2.connect(self.db_string)
```

estabelece a conexão com o PostgreSQL.

Depois, o método `_create_game_table()` prepara a tabela necessária para armazenar as partidas.

A conexão é mantida no atributo `self.conn` e reutilizada pelos métodos de armazenamento e consulta.

### 8.3. Criação da tabela

```python
def _create_game_table(self):
    conn = self.conn
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS game (
            game_id TEXT PRIMARY KEY,
            password TEXT,
            attempts INTEGER
        )
    ''')

    conn.commit()
```

O funcionamento é semelhante ao SQLite:

- Obtém a conexão existente.
- Cria um cursor.
- Executa o comando SQL.
- Confirma a transação com `commit()`.

A tabela `game` contém os mesmos campos utilizados na implementação SQLite:

| Coluna | Tipo | Finalidade |
|---|---|---|
| `game_id` | `TEXT PRIMARY KEY` | Identificador único da partida |
| `password` | `TEXT` | Senha codificada |
| `attempts` | `INTEGER` | Quantidade de tentativas |

A cláusula `IF NOT EXISTS` evita tentar criar novamente uma tabela que já esteja presente.

### 8.4. Armazenamento: `store()`

```python
def store(self, game_id, data: dict):
    conn = self.conn
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO game (game_id, password, attempts)
        VALUES (%s, %s, %s)
    ''', (game_id, data["password"], 0))

    conn.commit()
```

O método insere um registro na tabela `game`.

Os parâmetros são informados por meio de `%s`, conforme a sintaxe utilizada pelo driver `psycopg2`.

Os valores enviados são:

```python
(game_id, data["password"], 0)
```

Assim como na implementação SQLite, a quantidade inicial de tentativas é definida como `0`.

A operação utiliza `INSERT`, portanto não atualiza automaticamente um registro existente. Caso o identificador já esteja cadastrado, poderá ocorrer uma violação da chave primária.

### 8.5. Recuperação: `retrieve()`

```python
def retrieve(self, game_id):
    conn = self.conn
    cursor = conn.cursor()

    cursor.execute('''
        SELECT game_id, password, attempts
        FROM game
        WHERE game_id = %s
    ''', (game_id,))

    result = cursor.fetchone()

    if result:
        game_id, password, attempts = result

        return {
            "password": password,
            "attempts": attempts
        }

    return None
```

O método consulta a tabela pelo identificador da partida.

Se encontrar um registro, organiza os valores em um dicionário Python.

Se não encontrar, retorna `None`.

### 8.6. Características do PostgresRepository

- Armazenamento persistente em banco relacional.
- Conexão com um serviço PostgreSQL independente.
- Utilização de SQL parametrizado.
- Criação automática da tabela `game`.
- Reutilização da conexão mantida na instância do repositório.

**Observação sobre o ciclo de vida da conexão:** o código mantém a conexão PostgreSQL aberta na instância e não apresenta, nessa implementação, um método próprio de encerramento. Em uma aplicação de produção, é importante planejar o fechamento das conexões e o gerenciamento de transações e cursores.

**Quando utilizar:** em aplicações que precisam de persistência relacional, consultas SQL, integridade dos dados e armazenamento compartilhado entre diferentes instâncias da aplicação.

## 9. DynamoDBRepository: armazenamento no Amazon DynamoDB

O arquivo `dynamodb.py` implementa a classe `DynamoDBRepository`, responsável por conectar a aplicação ao Amazon DynamoDB utilizando a biblioteca `boto3`.

O DynamoDB é um banco de dados NoSQL gerenciado pela AWS.

Diferentemente do PostgreSQL e do SQLite, ele não utiliza tabelas relacionais com colunas e comandos SQL convencionais. Os dados são armazenados como itens dentro de uma tabela.

### 9.1. Importações

```python
import boto3

from flask import current_app

from .entities import Repository
```

A biblioteca `boto3` é o SDK oficial da AWS para Python.

Ela permite interagir com serviços como:

- Amazon S3.
- Amazon DynamoDB.
- Amazon SageMaker.
- AWS Lambda.
- Amazon SQS.

No caso deste projeto, o `boto3` é utilizado para acessar o DynamoDB.

O objeto `current_app` é utilizado para registrar mensagens de log durante a recuperação dos dados.

### 9.2. Inicialização

```python
class DynamoDBRepository(Repository):

    def __init__(self, table_name, endpoint_url=None):
        self.table_name = table_name
        self.endpoint_url = endpoint_url

        self.dynamodb = boto3.resource(
            'dynamodb',
            endpoint_url=self.endpoint_url
        )

        self.table = self.dynamodb.Table(self.table_name)
```

O construtor recebe:

| Parâmetro | Descrição |
|---|---|
| `table_name` | Nome da tabela DynamoDB |
| `endpoint_url` | Endpoint opcional do serviço |

A instrução:

```python
boto3.resource('dynamodb')
```

cria um recurso para comunicação com o DynamoDB.

O parâmetro `endpoint_url` permite utilizar um endpoint alternativo, por exemplo, em uma instalação local do DynamoDB.

Em seguida:

```python
self.table = self.dynamodb.Table(self.table_name)
```

obtém uma referência à tabela que será utilizada nas operações.

A criação desse recurso não garante que a tabela exista. A existência e a disponibilidade da tabela são verificadas quando as operações de leitura ou escrita são realizadas.

### 9.3. Estrutura dos dados

Cada partida é armazenada como um item.

A estrutura utilizada pelo código é semelhante a:

```json
{
    "game_id": "aB12cD34",
    "data": {
        "password": "dGVzdGU=",
        "attempts": []
    }
}
```

Observe que os dados da partida ficam agrupados dentro do atributo `data`.

O identificador `game_id` é utilizado como chave de consulta do item.

### 9.4. Armazenamento: `store()`

```python
def store(self, id, data):

    response = self.table.put_item(
        Item={
            'game_id': id,
            'data': data
        }
    )

    return response
```

O método utiliza `put_item()` para armazenar um item na tabela.

O item contém:

- `game_id`: identificador da partida.
- `data`: dicionário com os dados da partida.

Exemplo:

```python
repository.store(
    "aB12cD34",
    {
        "password": "dGVzdGU=",
        "attempts": []
    }
)
```

O método retorna a resposta fornecida pelo `boto3`.

Um detalhe importante é que `put_item()` substitui o item existente quando já há um registro com a mesma chave primária, salvo utilização de condições específicas, que não estão configuradas neste código.

### 9.5. Recuperação: `retrieve()`

```python
def retrieve(self, id):

    current_app.logger.debug(f"Buscando item {id}")

    response = self.table.get_item(
        Key={'game_id': id}
    )

    if 'Item' not in response:
        raise KeyError(f"Item {id} not found")

    return response.get('Item').get("data")
```

O método realiza as seguintes operações:

1. Registra uma mensagem de depuração no log da aplicação Flask.
2. Executa `get_item()` para consultar a tabela.
3. Informa o identificador por meio da chave `game_id`.
4. Verifica se a resposta contém o atributo `Item`.
5. Caso não encontre o item, gera uma exceção `KeyError`.
6. Caso encontre, retorna o conteúdo do atributo `data`.

Exemplo:

```python
game = repository.retrieve("aB12cD34")

print(game)
```

Resultado esperado:

```python
{
    "password": "dGVzdGU=",
    "attempts": []
}
```

### 9.6. Configuração de acesso à AWS

O código utiliza `boto3.resource()` sem informar diretamente credenciais ou região no construtor.

Portanto, a configuração deve estar disponível por meio dos mecanismos reconhecidos pelo SDK da AWS, como:

- Variáveis de ambiente.
- Arquivos de configuração e credenciais da AWS.
- Perfis configurados no ambiente.
- IAM Role associada à infraestrutura de execução, quando disponível.

A região precisa estar configurada por um desses mecanismos para que o SDK saiba onde acessar o serviço.

A tabela deve existir previamente, e a identidade utilizada pela aplicação precisa ter permissões adequadas para as operações de leitura e escrita, como `dynamodb:GetItem` e `dynamodb:PutItem`.

### 9.7. Características do DynamoDBRepository

- Armazenamento NoSQL gerenciado pela AWS.
- Utiliza `boto3` para comunicação com o serviço.
- Armazena cada partida como um item.
- Utiliza `game_id` como chave de consulta.
- Armazena os dados da partida dentro do atributo `data`.
- Não cria automaticamente a tabela no código apresentado.
- Permite configurar um endpoint alternativo.

**Quando utilizar:** em aplicações que precisam de um banco NoSQL gerenciado, integração com serviços AWS e armazenamento escalável sem administrar diretamente um servidor de banco de dados.

## 10. Comparação entre as implementações

As quatro classes implementam o mesmo contrato, mas possuem diferenças importantes em relação ao armazenamento, conexão e tratamento de registros inexistentes.

| Característica | Hash | SQLite | PostgreSQL | DynamoDB |
|---|---|---|---|---|
| Tipo | Memória | Relacional | Relacional | NoSQL |
| Armazenamento | Dicionário | Arquivo | Servidor | Serviço AWS |
| Persistência após reiniciar | Não | Sim | Sim | Sim |
| Utiliza SQL | Não | Sim | Sim | Não |
| Exige serviço externo | Não | Não | Sim | Sim |
| Criação da estrutura | Dicionário | Automática | Automática | Tabela pré-existente |
| Método de escrita | Atribuição | `INSERT` | `INSERT` | `put_item()` |
| Método de leitura | Dicionário | `SELECT` | `SELECT` | `get_item()` |

### 10.1. Diferenças no retorno de `retrieve()`

Embora todas as classes implementem `retrieve()`, existe uma diferença importante no tratamento de partidas inexistentes:

| Implementação | Quando a partida não existe |
|---|---|
| `HashRepository` | Gera `KeyError` |
| `SQLiteRepository` | Retorna `None` |
| `PostgresRepository` | Retorna `None` |
| `DynamoDBRepository` | Gera `KeyError` |

Essa diferença deve ser considerada ao desenvolver novas funcionalidades que utilizem o repositório.

Também existe uma diferença na representação do campo `attempts`:

- `HashRepository` armazena o dicionário recebido sem modificá-lo.
- `DynamoDBRepository` armazena o dicionário recebido dentro do atributo `data`.
- `SQLiteRepository` e `PostgresRepository` armazenam o valor inteiro `0` na coluna `attempts`, independentemente do valor recebido no dicionário.

Portanto, embora as implementações compartilhem a mesma interface, a representação interna dos dados não é completamente uniforme.

## 11. Seleção do repositório na aplicação Flask

A escolha do mecanismo de persistência é realizada no arquivo `guess/__init__.py`, dentro da função `create_app()`.

A função utiliza o padrão *Application Factory*, criando e configurando uma instância Flask.

### 11.1. Carregamento das configurações

```python
app = Flask(__name__)

app.config.from_prefixed_env()
```

O método `from_prefixed_env()` carrega variáveis de ambiente que começam com o prefixo `FLASK_`.

Por exemplo:

```text
FLASK_DB_TYPE=postgres
```

é disponibilizada na configuração Flask como:

```python
app.config["DB_TYPE"]
```

Depois, a função aplica as configurações fornecidas diretamente:

```python
app.config.update(config or {})
```

Isso permite sobrescrever configurações, como acontece nos testes automatizados.

### 11.2. Seleção do HashRepository

```python
if app.config.get('TESTING'):
    app.db = hash.HashRepository()
```

Quando `TESTING=True`, a aplicação utiliza automaticamente o `HashRepository`.

Essa estratégia evita a necessidade de iniciar um banco PostgreSQL, criar um arquivo SQLite ou acessar uma conta AWS durante os testes.

### 11.3. Seleção do SQLite

```python
elif db_type == 'sqlite':
    path = "{}/db/database.db".format(
        pathlib.Path(__file__).parent.parent.absolute()
    )

    app.db = sqlite.SQLiteRepository(
        app.config.get('DB_PATH', path)
    )
```

Quando `DB_TYPE` recebe o valor `sqlite`, a aplicação instancia `SQLiteRepository`.

O caminho pode ser configurado por meio de `DB_PATH`. Caso essa configuração não seja fornecida, utiliza o caminho padrão definido no código.

### 11.4. Seleção do DynamoDB

```python
elif db_type == 'dynamodb':
    db_table_name = app.config.get(
        'DB_TABLE_NAME',
        'GameTable'
    )

    app.db = dynamodb.DynamoDBRepository(db_table_name)
```

Quando `DB_TYPE` recebe `dynamodb`, a aplicação:

1. Lê o nome da tabela configurado em `DB_TABLE_NAME`.
2. Utiliza `GameTable` como valor padrão.
3. Instancia `DynamoDBRepository`.
4. Associa o objeto à propriedade `app.db`.

### 11.5. Seleção do PostgreSQL

```python
elif db_type == 'postgres':
    db_string = (
        f"dbname={app.config.get('DB_NAME')} "
        f"user={app.config.get('DB_USER')} "
        f"password={app.config.get('DB_PASSWORD')} "
        f"host={app.config.get('DB_HOST')}"
    )

    try:
        app.db = postgres.PostgresRepository(db_string)

    except Exception as e:
        app.logger.error(
            f"Error connecting to database: {e}"
        )
        raise e
```

Quando `DB_TYPE` recebe `postgres`, a aplicação monta a string de conexão com as configurações:

| Variável | Finalidade |
|---|---|
| `DB_NAME` | Nome do banco |
| `DB_USER` | Usuário de conexão |
| `DB_PASSWORD` | Senha do banco |
| `DB_HOST` | Endereço do servidor |

Em seguida, instancia `PostgresRepository`.

Caso ocorra uma falha na inicialização, a exceção é registrada no log e propagada.

### 11.6. Fluxo de seleção

```mermaid
flowchart TD
    A[create_app] --> B{TESTING ativo?}
    B -->|Sim| C[HashRepository]
    B -->|Não| D[Ler DB_TYPE]
    D --> E{Qual mecanismo?}
    E -->|sqlite| F[SQLiteRepository]
    E -->|postgres| G[PostgresRepository]
    E -->|dynamodb| H[DynamoDBRepository]
    C --> I[app.db]
    F --> I
    G --> I
    H --> I
    I --> J[Registro das rotas Flask]
```

**Atenção:** o código define `dynamodb` como valor padrão de `DB_TYPE` quando essa configuração não é informada. Também não apresenta um tratamento explícito para um valor desconhecido de `DB_TYPE`. Nesse caso, `app.db` pode não ser inicializado, provocando erros quando uma rota tentar utilizá-lo.

## 12. Configuração no Docker Compose

O projeto utiliza Docker Compose para orquestrar os serviços da aplicação.

No arquivo `docker-compose.yml`, o backend está configurado para utilizar PostgreSQL.

O trecho relevante é:

```yaml
environment:
  FLASK_DB_TYPE: postgres
  FLASK_DB_NAME: guessgame
  FLASK_DB_USER: guessuser
  FLASK_DB_PASSWORD: guesspassword
  FLASK_DB_HOST: database
```

Essas variáveis são carregadas pelo Flask por meio de `from_prefixed_env()`.

A configuração seleciona o PostgreSQL, informa o banco, as credenciais e o hostname utilizado para acessar o serviço.

### 12.1. Serviço PostgreSQL

O Compose também define um serviço chamado `database`, responsável por executar o PostgreSQL.

A comunicação entre os containers ocorre pela rede interna do Docker.

Por isso, o backend utiliza:

```text
database
```

como endereço do banco, e não `localhost`.

Dentro do container do backend, `localhost` representa o próprio container.

### 12.2. Dependência de inicialização

O backend possui uma dependência do serviço de banco de dados com a condição `service_healthy`.

Isso faz com que o Compose aguarde o healthcheck do PostgreSQL antes de iniciar o backend, conforme a configuração declarada no arquivo.

### 12.3. Arquitetura de execução

```mermaid
flowchart LR
    A[Frontend React] --> B[NGINX]
    B --> C[Backend Flask]
    C --> D[PostgresRepository]
    D --> E[(PostgreSQL)]
```

Embora o código disponibilize quatro implementações, essa é a configuração utilizada pelo ambiente Docker Compose atual.

Para utilizar SQLite ou DynamoDB, seria necessário alterar as configurações do backend e garantir que o ambiente tenha os arquivos, permissões, credenciais e recursos necessários.

## 13. Integração com as rotas Flask

A camada Repository é utilizada pelas rotas definidas em `guess/game_routes.py`.

O código não instancia diretamente um banco de dados dentro das rotas. Em vez disso, utiliza `current_app.db`.

### 13.1. Criação de uma partida

Na rota `POST /create`, a aplicação prepara os dados:

```python
data = {
    "password": f"{encoded_password}",
    "attempts": []
}
```

Depois, armazena a partida:

```python
current_app.db.store(game_id, data)
```

A rota não precisa saber se o objeto associado a `current_app.db` é um `PostgresRepository`, `SQLiteRepository`, `DynamoDBRepository` ou `HashRepository`.

### 13.2. Recuperação de uma partida

Na rota `POST /guess/<game_id>`, a aplicação recupera os dados:

```python
data = current_app.db.retrieve(game_id)
```

O resultado é utilizado para recuperar a senha codificada e executar a lógica do jogo.

Essa integração demonstra a principal vantagem do padrão Repository: a rota trabalha com uma interface comum, enquanto cada implementação resolve os detalhes de persistência.

## 14. Testes automatizados

O projeto utiliza `HashRepository` durante os testes automatizados.

No arquivo `tests/test_app.py`, a aplicação é inicializada com:

```python
app = create_app({
    "TESTING": True
})
```

Como a função `create_app()` verifica a configuração `TESTING`, o repositório em memória é selecionado automaticamente.

Isso permite testar a criação e a recuperação de partidas sem depender de um banco externo.

Exemplo conceitual:

```python
repository = HashRepository()

repository.store(
    "game123",
    {
        "password": "dGVzdGU=",
        "attempts": []
    }
)

data = repository.retrieve("game123")

assert data["password"] == "dGVzdGU="
```

A utilização de um repositório em memória torna os testes mais simples de executar e reduz a dependência de infraestrutura externa.

## 15. Boas práticas e pontos de atenção

A implementação atual oferece diferentes alternativas de persistência, mas existem aspectos importantes a considerar na manutenção e evolução do projeto.

### 15.1. Padronização do contrato

Embora as classes implementem `store()` e `retrieve()`, os retornos e os comportamentos diante de registros inexistentes não são idênticos.

Uma evolução possível seria padronizar o comportamento de todas as implementações, por exemplo, definindo que `retrieve()` sempre retorna um dicionário ou `None` quando não encontra a partida.

### 15.2. Tratamento de erros

Cada tecnologia possui exceções próprias.

Exemplos:

- `KeyError` para chaves inexistentes no dicionário ou itens ausentes no DynamoDB.
- `sqlite3.Error` para problemas no SQLite.
- `psycopg2.Error` para problemas no PostgreSQL.
- Exceções do `boto3` para falhas de comunicação ou permissões na AWS.

É importante tratar esses erros adequadamente na aplicação, evitando que falhas de infraestrutura sejam confundidas com erros de lógica do jogo.

### 15.3. Segurança das credenciais

Credenciais de banco de dados e da AWS não devem ser armazenadas diretamente no código-fonte.

Recomenda-se utilizar variáveis de ambiente, arquivos de configuração protegidos, IAM Roles e mecanismos de gerenciamento de segredos.

O exemplo de senha presente no Docker Compose deve ser tratado como configuração demonstrativa, não como credencial adequada para produção.

### 15.4. Segurança das senhas armazenadas

A codificação Base64 utilizada pelo jogo não protege efetivamente as senhas.

Para uma aplicação real, recomenda-se utilizar uma função própria para armazenamento seguro de senhas, como Argon2id, scrypt ou bcrypt, com salt apropriado.

### 15.5. Gerenciamento de conexões

As implementações SQL precisam gerenciar corretamente conexões, cursores e transações.

No SQLite, o código abre e fecha uma conexão em cada operação. No PostgreSQL, a conexão é mantida na instância do repositório, sendo importante definir quando ela será encerrada.

### 15.6. Consistência dos dados

O campo `attempts` é representado de formas diferentes:

- Como lista na estrutura inicial enviada pelas rotas.
- Como inteiro nas implementações SQLite e PostgreSQL.
- Como parte do dicionário armazenado diretamente no Hash e no DynamoDB.

Essa diferença deve ser considerada antes de implementar funcionalidades que dependam da contagem ou do histórico de tentativas.

## 16. Referências da documentação

Para compreender os componentes relacionados à persistência, consulte também:

- [Visão geral do Backend](backend.md)
- [Pacote Guess](guess.md)
- [Visão geral da API](../api/api.md)
- [Endpoints da API](../api/endpoints.md)
- [Documentação do Flask](../api/flask.md)

Documentação oficial das tecnologias utilizadas:

- [Python — abc](https://docs.python.org/3/library/abc.html)
- [Python — sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [PostgreSQL](https://www.postgresql.org/docs/)
- [Psycopg](https://www.psycopg.org/docs/)
- [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/)
- [Boto3 — DynamoDB](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/dynamodb.html)

## 17. Considerações finais

A camada Repository do Guess Game foi desenvolvida para permitir diferentes mecanismos de persistência sem exigir que as rotas Flask conheçam os detalhes de cada tecnologia.

A classe abstrata `Repository` define o contrato comum, enquanto as implementações concretas fornecem as operações específicas de cada mecanismo:

- `HashRepository`: armazenamento temporário em memória.
- `SQLiteRepository`: persistência relacional em arquivo local.
- `PostgresRepository`: persistência relacional em servidor PostgreSQL.
- `DynamoDBRepository`: persistência NoSQL no serviço Amazon DynamoDB.

A seleção é realizada durante a inicialização da aplicação, dentro de `create_app()`, e o repositório escolhido fica disponível por meio de `app.db`.

No ambiente Docker Compose atual, a implementação selecionada é o PostgreSQL. Já nos testes automatizados, a aplicação utiliza o HashRepository para evitar dependências externas.

Essa organização demonstra como o padrão Repository pode tornar uma aplicação mais modular, flexível e preparada para utilizar diferentes tecnologias de armazenamento.