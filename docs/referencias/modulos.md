# Módulos e Pacotes Python

## 1. Introdução

Uma das principais características do Python é permitir organizar aplicações em módulos e pacotes.

Essa organização possibilita dividir um sistema em arquivos menores, cada um responsável por uma funcionalidade específica.

Em vez de concentrar toda a aplicação em um único arquivo, podemos separar:

- Inicialização da aplicação.
- Regras de negócio.
- Rotas e endpoints.
- Acesso aos bancos de dados.
- Configurações.
- Testes automatizados.

No projeto **Guess Game**, essa organização é utilizada para separar a aplicação Flask da lógica do jogo e das implementações de persistência.

A estrutura principal está dividida em dois pacotes:

- `guess/`: contém a inicialização da aplicação Flask, as rotas e as regras do jogo.
- `repository/`: contém o contrato de persistência e suas implementações.

O objetivo desta documentação é explicar o funcionamento dos módulos Python utilizados no projeto, suas responsabilidades, importações e relações entre os componentes.

---

## 2. O que são módulos Python?

Um módulo Python é um arquivo com extensão `.py` que contém código reutilizável.

Um módulo pode armazenar:

- Variáveis.
- Funções.
- Classes.
- Constantes.
- Instruções de importação.
- Definições de outros componentes.

Por exemplo:

```python
# calculadora.py

def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b
```

Nesse exemplo, `calculadora.py` é um módulo Python que disponibiliza duas funções.

Outro arquivo pode importar essas funções:

```python
from calculadora import somar, subtrair

resultado = somar(10, 5)

print(resultado)
```

A saída será:

```text
15
```

A utilização de módulos evita duplicação de código e permite reutilizar funcionalidades em diferentes partes de uma aplicação.

### 2.1. Vantagens dos módulos

| Vantagem | Descrição |
|---|---|
| Organização | Divide o sistema em arquivos menores e mais compreensíveis. |
| Reutilização | Permite importar funções e classes em diferentes módulos. |
| Manutenção | Facilita localizar e modificar funcionalidades específicas. |
| Separação de responsabilidades | Cada módulo pode concentrar uma finalidade. |
| Testabilidade | Permite testar componentes individualmente. |
| Legibilidade | Facilita compreender a estrutura e o funcionamento do projeto. |

---

## 3. O que são pacotes Python?

Um pacote Python é uma estrutura utilizada para agrupar módulos relacionados.

Em pacotes tradicionais, o arquivo `__init__.py` identifica o diretório como um pacote Python e pode conter código de inicialização ou disponibilizar elementos para importação.

Exemplo:

```text
projeto/
│
├── main.py
│
└── usuarios/
    ├── __init__.py
    ├── cadastro.py
    └── autenticacao.py
```

Nesse exemplo:

- `projeto/` é o diretório principal.
- `usuarios/` é um pacote.
- `cadastro.py` é um módulo.
- `autenticacao.py` é outro módulo.
- `__init__.py` identifica e pode inicializar o pacote.

A partir de outro módulo, podemos importar funcionalidades:

```python
from usuarios.cadastro import cadastrar_usuario
```

### 3.1. Diferença entre módulo e pacote

| Conceito | Definição | Exemplo no Guess Game |
|---|---|---|
| Módulo | Arquivo Python com extensão `.py`. | `guess/discover.py` |
| Pacote | Diretório que agrupa módulos Python. | `guess/` |
| Arquivo de inicialização | Arquivo `__init__.py` associado ao pacote. | `guess/__init__.py` |
| Ponto de entrada | Arquivo utilizado para iniciar a execução da aplicação. | `run.py` |

---

## 4. Estrutura de módulos do Guess Game

A organização dos principais arquivos Python do projeto é:

```text
guess_game-main/
│
├── run.py
│
├── main.py
│
├── guess/
│   ├── __init__.py
│   ├── discover.py
│   └── game_routes.py
│
├── repository/
│   ├── __init__.py
│   ├── entities.py
│   ├── hash.py
│   ├── sqlite.py
│   ├── postgres.py
│   └── dynamodb.py
│
├── tests/
│   └── test_app.py
│
├── backend/
│   └── Dockerfile
│
├── requirements.txt
└── docker-compose.yml
```

O projeto também possui outros arquivos e diretórios relacionados ao frontend, documentação e infraestrutura Docker.

### 4.1. Responsabilidade dos principais componentes

| Arquivo ou diretório | Responsabilidade |
|---|---|
| `run.py` | Ponto de entrada para executar a aplicação Flask. |
| `main.py` | Arquivo Python adicional presente na raiz do projeto. |
| `guess/__init__.py` | Inicialização e configuração da aplicação Flask. |
| `guess/game_routes.py` | Declaração dos endpoints HTTP do jogo. |
| `guess/discover.py` | Implementação das regras de comparação dos palpites. |
| `repository/__init__.py` | Identificação e descrição do pacote de persistência. |
| `repository/entities.py` | Definição do contrato abstrato dos repositórios. |
| `repository/hash.py` | Armazenamento em memória utilizando dicionário Python. |
| `repository/sqlite.py` | Persistência utilizando SQLite. |
| `repository/postgres.py` | Persistência utilizando PostgreSQL. |
| `repository/dynamodb.py` | Persistência utilizando Amazon DynamoDB. |
| `tests/test_app.py` | Testes automatizados do backend. |

---

# 5. Pacote guess — aplicação e regras do jogo

O pacote `guess/` concentra os componentes responsáveis pelo funcionamento da aplicação Flask e pelas regras de negócio do jogo.

Sua estrutura é:

```text
guess/
│
├── __init__.py
├── game_routes.py
└── discover.py
```

Cada módulo possui uma responsabilidade diferente.

| Módulo | Responsabilidade |
|---|---|
| `__init__.py` | Criar e configurar a aplicação Flask. |
| `game_routes.py` | Receber requisições HTTP e executar as operações do jogo. |
| `discover.py` | Avaliar os palpites e comparar as palavras. |

## 5.1. guess/__init__.py

O arquivo `__init__.py` inicializa o pacote `guess` e disponibiliza a função `create_app()`.

Essa função implementa o padrão arquitetural **Application Factory** do Flask.

O padrão consiste em criar uma instância da aplicação por meio de uma função, permitindo configurar diferentes ambientes de execução.

### Importações

O módulo utiliza:

```python
import pathlib

from flask import Flask, jsonify
from flask_cors import CORS
from opentelemetry.instrumentation.flask import FlaskInstrumentor

from repository import dynamodb, hash, sqlite, postgres
```

As importações possuem as seguintes responsabilidades:

| Importação | Finalidade |
|---|---|
| `pathlib` | Manipulação de caminhos e diretórios. |
| `Flask` | Criação da aplicação web. |
| `jsonify` | Geração de respostas JSON. |
| `CORS` | Configuração do compartilhamento de recursos entre origens. |
| `FlaskInstrumentor` | Instrumentação da aplicação Flask com OpenTelemetry. |
| `dynamodb` | Disponibiliza o repositório DynamoDB. |
| `hash` | Disponibiliza o repositório em memória. |
| `sqlite` | Disponibiliza o repositório SQLite. |
| `postgres` | Disponibiliza o repositório PostgreSQL. |

### Função create_app()

A função principal é:

```python
def create_app(config=None):
```

Seu objetivo é criar e configurar uma instância Flask.

Uma versão simplificada das primeiras etapas de inicialização é:

```python
def create_app(config=None):
    app = Flask(__name__)

    app.config.from_prefixed_env()

    print(app.config)

    CORS(app)

    app.config.update(config or {})

    FlaskInstrumentor().instrument_app(app)
```

Cada instrução possui uma finalidade:

**1. Criar a aplicação Flask**

```python
app = Flask(__name__)
```

Cria a instância que representa a aplicação web.

**2. Carregar variáveis de ambiente**

```python
app.config.from_prefixed_env()
```

Carrega as variáveis de ambiente iniciadas com `FLASK_`, removendo esse prefixo ao disponibilizá-las na configuração Flask.

Por exemplo:

```text
FLASK_DB_TYPE=postgres
```

É disponibilizada como:

```python
app.config["DB_TYPE"]
```

**3. Imprimir as configurações**

```python
print(app.config)
```

O código atual imprime as configurações no terminal.

Essa prática merece atenção, pois pode expor credenciais e outras informações sensíveis nos logs.

**4. Configurar CORS**

```python
CORS(app)
```

Inicializa a extensão Flask-CORS na aplicação.

No código atual, não existe uma lista explícita de origens permitidas nessa chamada.

**5. Aplicar configurações adicionais**

```python
app.config.update(config or {})
```

Permite receber configurações adicionais por meio de um dicionário Python.

Essa funcionalidade é utilizada nos testes.

**6. Instrumentar a aplicação**

```python
FlaskInstrumentor().instrument_app(app)
```

Ativa a instrumentação da aplicação Flask com OpenTelemetry.

Essa instrumentação permite acompanhar as requisições por meio de recursos de observabilidade, desde que a infraestrutura de telemetria esteja configurada.

### Seleção do repositório

Depois da configuração inicial, a factory seleciona o mecanismo de persistência.

```python
if app.config.get('TESTING'):
    app.db = hash.HashRepository()
else:
    db_type = app.config.get('DB_TYPE', 'dynamodb')
```

Quando `TESTING=True`, a aplicação utiliza `HashRepository`.

Caso contrário, consulta a configuração `DB_TYPE`.

As opções implementadas são:

| Valor de `DB_TYPE` | Classe utilizada |
|---|---|
| `sqlite` | `SQLiteRepository` |
| `dynamodb` | `DynamoDBRepository` |
| `postgres` | `PostgresRepository` |

Caso `DB_TYPE` não esteja definido, o valor padrão utilizado é `dynamodb`.

No ambiente Docker Compose do projeto, a configuração seleciona PostgreSQL.

### Registro das rotas

Após configurar o repositório, a factory importa e registra o Blueprint:

```python
from .game_routes import game_bp

app.register_blueprint(game_bp)
```

O Blueprint agrupa as rotas HTTP relacionadas ao jogo.

### Endpoint de saúde

O módulo também declara diretamente a rota `/health`:

```python
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})
```

Esse endpoint retorna uma resposta JSON indicando que a aplicação Flask está respondendo.

Ele não verifica diretamente a conectividade com o banco de dados.

### Responsabilidade geral do módulo

O `guess/__init__.py` é responsável por:

- Criar a instância Flask.
- Carregar as configurações de ambiente.
- Inicializar o CORS.
- Aplicar configurações adicionais.
- Instrumentar a aplicação com OpenTelemetry.
- Selecionar o repositório de persistência.
- Registrar o Blueprint.
- Disponibilizar o endpoint `/health`.

A implementação completa está em `guess/__init__.py`.

---

## 5.2. guess/game_routes.py

O módulo `game_routes.py` implementa as rotas HTTP responsáveis pela comunicação entre o frontend e o backend.

É nele que estão declarados os endpoints:

- `POST /create`
- `POST /guess/<game_id>`

O módulo utiliza o Blueprint do Flask para organizar as rotas.

### Importações

```python
import hashlib
import base64
import random
import string

from flask import Blueprint, jsonify, request, current_app

from .discover import Guess, WrongAttempt
```

| Importação | Finalidade |
|---|---|
| `hashlib` | Disponibiliza algoritmos de hash, como SHA-256. |
| `base64` | Codifica e decodifica os dados armazenados. |
| `random` | Seleciona aleatoriamente caracteres para o identificador da partida. |
| `string` | Disponibiliza conjuntos de caracteres, como letras e números. |
| `Blueprint` | Agrupa as rotas da aplicação. |
| `jsonify` | Gera respostas JSON. |
| `request` | Permite acessar os dados recebidos na requisição HTTP. |
| `current_app` | Permite acessar a instância Flask ativa. |
| `Guess` | Classe responsável por avaliar um palpite. |
| `WrongAttempt` | Exceção utilizada para representar tentativas incorretas. |

### Criando o Blueprint

```python
game_bp = Blueprint('game_bp', __name__)
```

O Blueprint funciona como um agrupador de rotas.

As rotas declaradas com `@game_bp.route()` são associadas a esse objeto e posteriormente registradas pela factory Flask.

### Função hash_password()

O módulo possui a função:

```python
def hash_password(password, salt):
    hasher = hashlib.sha256()
    hasher.update(f"{salt}{password}".encode('utf-8'))
    return hasher.hexdigest()
```

Ela concatena um salt à senha, converte o resultado em bytes e calcula seu hash SHA-256.

O retorno é uma representação hexadecimal do hash.

**Importante:** essa função está declarada no código, mas não é utilizada pelas rotas atuais. O armazenamento da senha em `/create` utiliza Base64, e não essa função.

Além disso, SHA-256 com concatenação simples não substitui algoritmos específicos para armazenamento seguro de senhas, como Argon2id, scrypt ou bcrypt.

### Endpoint POST /create

O endpoint `/create` cria uma nova partida.

Declaração:

```python
@game_bp.route('/create', methods=['POST'])
def create_game():
```

A rota recebe um JSON contendo a senha:

```json
{
    "password": "senha123"
}
```

Primeiro, recupera o valor:

```python
password = request.json['password']
```

Em seguida, codifica a senha em Base64:

```python
encoded_password = base64.b64encode(
    password.encode('utf-8')
).decode()
```

Depois, gera um identificador aleatório de oito caracteres:

```python
game_id = ''.join(
    random.choices(
        string.ascii_letters + string.digits,
        k=8
    )
)
```

O identificador é formado por letras maiúsculas, letras minúsculas e números.

Os dados são organizados em um dicionário:

```python
data = {
    'password': f"{encoded_password}",
    'attempts': []
}
```

Finalmente, a partida é armazenada pelo repositório configurado:

```python
current_app.db.store(game_id, data)
```

A resposta é:

```python
return jsonify({'game_id': game_id})
```

Exemplo:

```json
{
    "game_id": "aB12cD34"
}
```

O código HTTP padrão dessa resposta é 200.

**Observação de segurança:** Base64 é uma codificação reversível, não uma criptografia. Portanto, não protege a senha contra acesso indevido.

### Endpoint POST /guess/<game_id>

Esse endpoint recebe e avalia um palpite.

Declaração:

```python
@game_bp.route('/guess/<game_id>', methods=['POST'])
def guess(game_id):
```

O identificador da partida é recebido diretamente na URL.

Exemplo:

```text
POST /guess/aB12cD34
```

O corpo JSON contém o palpite:

```json
{
    "guess": "senha123"
}
```

A função executa as seguintes operações:

**1. Recuperar a partida**

```python
data = current_app.db.retrieve(game_id)
```

O repositório consulta os dados armazenados para o identificador informado.

**2. Recuperar o palpite**

```python
myguess = request.json['guess']
```

Obtém o valor enviado no corpo JSON.

**3. Decodificar a senha**

```python
decoded_password = base64.b64decode(
    data['password']
).decode()
```

Recupera a palavra original armazenada em Base64.

**4. Criar o objeto de comparação**

```python
guess = Guess(decoded_password)
```

Instancia a classe `Guess`, definida em `discover.py`.

**5. Avaliar a tentativa**

```python
guess.attempt(myguess)
```

Executa a comparação entre a palavra secreta e o palpite.

Se ocorrer `WrongAttempt`, a exceção é capturada:

```python
except WrongAttempt as e:
    return jsonify({'result': str(e)})
```

Caso o palpite esteja correto:

```python
return jsonify({'result': 'Correct'})
```

A rota também possui tratamento para `KeyError`:

```python
except KeyError:
    current_app.logger.error(f"Game {game_id} not found")
    return jsonify({'error': 'Game not found'}), 404
```

Esse tratamento transforma qualquer `KeyError` ocorrido dentro do bloco em uma resposta HTTP 404. Isso inclui não apenas uma partida inexistente, mas também a ausência de determinadas chaves nos dados recebidos.

**Diferença importante entre os repositórios:** Hash e DynamoDB lançam `KeyError` quando o identificador não é encontrado. SQLite e PostgreSQL retornam `None`. Nesse último caso, a tentativa de acessar `data['password']` pode gerar `TypeError`, que não é capturado por esse `except`.

### Uso de current_app

O módulo utiliza:

```python
current_app.db
```

`current_app` é um recurso do Flask que permite acessar a instância da aplicação ativa dentro de uma requisição.

Na inicialização, a factory associa o repositório à aplicação:

```python
app.db = hash.HashRepository()
```

ou:

```python
app.db = postgres.PostgresRepository(db_string)
```

Assim, as rotas podem utilizar:

```python
current_app.db.store(...)
current_app.db.retrieve(...)
```

sem precisar importar diretamente a implementação concreta do banco de dados.

Essa abordagem reduz o acoplamento entre as rotas e a tecnologia de persistência.

---

## 5.3. guess/discover.py

O módulo `discover.py` contém a lógica de domínio responsável por comparar a palavra secreta com o palpite do jogador.

Diferentemente de `game_routes.py`, esse módulo não depende do Flask nem de um banco de dados.

Sua responsabilidade é exclusivamente avaliar as tentativas.

As principais estruturas são:

- `WrongAttempt`
- `Guess`
- `plural()`

### Classe WrongAttempt

```python
class WrongAttempt(Exception):
    pass
```

É uma exceção personalizada que representa uma tentativa incorreta.

Ela herda de `Exception`, permitindo que a lógica de comparação sinalize uma tentativa que não descobriu a palavra.

A rota `guess()` captura essa exceção e utiliza sua mensagem na resposta JSON.

### Classe Guess

A classe `Guess` armazena a palavra secreta:

```python
class Guess:
    def __init__(self, word):
        self.word = word
```

O atributo `self.word` mantém a palavra que será utilizada como referência durante as comparações.

### Método attempt()

O método `attempt()` avalia o palpite:

```python
def attempt(self, guess):
    if len(guess) < len(self.word):
        raise WrongAttempt(
            "Incorrect. Guess is too short"
        )

    if len(guess) > len(self.word):
        raise WrongAttempt(
            "Incorrect. Guess is too long"
        )

    correct, wrong = self.compare_strings(guess)

    if correct == len(self.word):
        return True

    else:
        raise WrongAttempt(
            (
                f"Incorrect, but you gessed "
                f"{correct} {plural('letter', correct)} "
                f"in correct {plural('position', correct)}, "
                f"{wrong} in wrong {plural('position', wrong)}, "
                f"of {len(self.word)} "
                f"{plural('letter', len(self.word))}"
            )
        )
```

O método executa três etapas:

1. Verifica se o palpite possui menos caracteres que a palavra secreta.
2. Verifica se o palpite possui mais caracteres que a palavra secreta.
3. Se os tamanhos forem iguais, executa a comparação das letras.

Se todas as letras estiverem nas posições corretas, retorna `True`.

Caso contrário, lança `WrongAttempt` com uma mensagem contendo a quantidade de letras corretas e letras encontradas em posições diferentes.

### Método compare_strings()

Esse método compara as duas palavras e contabiliza:

- Letras que estão na posição correta.
- Letras que existem na palavra secreta, mas aparecem em posições diferentes.

Trecho da implementação:

```python
def compare_strings(self, guess):
    target = self.word

    if len(target) != len(guess):
        raise WrongAttempt(
            "Incorrect. Both strings must be of the same length."
        )

    correct_letters = 0
    correct_positions = 0

    target_letter_counted = [False] * len(target)

    for i in range(len(target)):
        if guess[i] == target[i]:
            correct_positions += 1
            target_letter_counted[i] = True

    for i in range(len(guess)):
        if guess[i] != target[i]:
            for j in range(len(target)):
                if (
                    guess[i] == target[j]
                    and not target_letter_counted[j]
                ):
                    correct_letters += 1
                    target_letter_counted[j] = True
                    break

    return correct_positions, correct_letters
```

O algoritmo utiliza duas etapas.

**Primeira etapa: letras na posição correta**

```python
for i in range(len(target)):
    if guess[i] == target[i]:
        correct_positions += 1
        target_letter_counted[i] = True
```

Compara cada caractere da palavra secreta com o caractere correspondente do palpite.

Quando os caracteres são iguais, incrementa `correct_positions`.

O vetor `target_letter_counted` registra quais posições da palavra secreta já foram contabilizadas.

**Segunda etapa: letras corretas em posições diferentes**

```python
for i in range(len(guess)):
    if guess[i] != target[i]:
        for j in range(len(target)):
            if (
                guess[i] == target[j]
                and not target_letter_counted[j]
            ):
                correct_letters += 1
                target_letter_counted[j] = True
                break
```

O algoritmo procura letras que existem na palavra secreta, mas aparecem em posições diferentes.

A condição:

```python
not target_letter_counted[j]
```

impede que uma mesma posição da palavra secreta seja contabilizada mais de uma vez.

Isso é importante quando existem letras repetidas.

O método retorna:

```python
return correct_positions, correct_letters
```

### Exemplo de comparação

Considere:

```python
target = "CASA"
guess = "SACA"
```

Comparação:

| Posição | Palavra secreta | Palpite | Resultado |
|---:|---|---|---|
| 1 | C | S | Letra em posição diferente |
| 2 | A | A | Posição correta |
| 3 | S | C | Letra em posição diferente |
| 4 | A | A | Posição correta |

Resultado:

```python
correct_positions = 2
correct_letters = 2
```

Existem duas letras na posição correta e duas letras que existem na palavra, mas estão em posições diferentes.

### Função plural()

A função `plural()` é utilizada para ajustar o plural nas mensagens:

```python
def plural(word, count):
    return word if count == 1 else word + "s"
```

Exemplos:

```python
plural("letter", 1)
# letter

plural("letter", 2)
# letters

plural("position", 1)
# position

plural("position", 3)
# positions
```

---

# 6. Pacote repository — persistência de dados

O pacote `repository/` concentra as implementações responsáveis por armazenar e recuperar os dados das partidas.

Sua finalidade é separar as operações de persistência das regras de negócio e das rotas HTTP.

Estrutura:

```text
repository/
│
├── __init__.py
├── entities.py
├── hash.py
├── sqlite.py
├── postgres.py
└── dynamodb.py
```

O pacote utiliza uma interface abstrata chamada `Repository`.

As implementações concretas seguem esse contrato, mas utilizam tecnologias diferentes para armazenar os dados.

## 6.1. repository/__init__.py

O arquivo `__init__.py` identifica o pacote `repository`.

Seu conteúdo apresenta a finalidade geral do pacote:

```python
"""Implementações de persistência utilizadas pelo Guess Word Game.

As classes deste pacote implementam o contrato Repository definido em
repository.entities e oferecem diferentes estratégias de armazenamento.
"""
```

Esse arquivo não implementa operações de banco de dados.

Sua função é documentar e identificar o pacote que agrupa as implementações de persistência.

## 6.2. repository/entities.py

O módulo `entities.py` define a classe abstrata `Repository`.

Ela funciona como um contrato que determina quais operações precisam existir em todas as implementações de persistência.

### Importação

```python
import abc
```

O módulo `abc` faz parte da biblioteca padrão do Python e permite criar classes abstratas.

### Classe Repository

```python
class Repository(abc.ABC):
```

A herança de `abc.ABC` transforma a classe em uma classe abstrata.

Uma classe abstrata define uma estrutura que deve ser implementada pelas classes derivadas.

No projeto, são definidos dois métodos abstratos:

```python
@abc.abstractmethod
def store(self, id, data):
    pass


@abc.abstractmethod
def retrieve(self, id):
    pass
```

### Método store()

```python
def store(self, id, data):
```

Responsável por armazenar os dados de uma partida.

Parâmetros:

| Parâmetro | Descrição |
|---|---|
| `id` | Identificador da partida. |
| `data` | Dados associados à partida. |

### Método retrieve()

```python
def retrieve(self, id):
```

Responsável por recuperar os dados de uma partida a partir de seu identificador.

O contrato não obriga todas as implementações a utilizarem a mesma tecnologia, mas exige que disponibilizem essas operações.

### Por que utilizar uma classe abstrata?

A classe abstrata permite que as rotas utilizem operações padronizadas.

Por exemplo:

```python
current_app.db.store(game_id, data)
```

Essa chamada pode utilizar qualquer implementação que ofereça o método `store()`.

O mesmo vale para:

```python
current_app.db.retrieve(game_id)
```

Dessa maneira, a aplicação não precisa conhecer os detalhes internos de cada banco de dados.

---

## 6.3. repository/hash.py

O módulo `hash.py` implementa o `HashRepository`.

Essa implementação utiliza um dicionário Python para armazenar as partidas diretamente na memória do processo.

### Importação

```python
from .entities import Repository
```

Importa a classe abstrata definida no mesmo pacote.

### Classe HashRepository

```python
class HashRepository(Repository):

    def __init__(self):
        self.data = {}

    def store(self, id, data: dict):
        self.data[id] = data

    def retrieve(self, id: str):
        return self.data[id]
```

O atributo:

```python
self.data = {}
```

cria um dicionário vazio.

O identificador da partida é utilizado como chave, e os dados da partida são armazenados como valor.

### Método store()

```python
def store(self, id, data: dict):
    self.data[id] = data
```

Armazena os dados no dicionário.

Exemplo:

```python
repository = HashRepository()

repository.store(
    "game123",
    {
        "password": "senha_codificada",
        "attempts": []
    }
)
```

### Método retrieve()

```python
def retrieve(self, id: str):
    return self.data[id]
```

Recupera os dados armazenados utilizando o identificador.

Se a chave não existir, o Python lança `KeyError`.

### Características

- Armazenamento em memória.
- Não utiliza banco de dados externo.
- Não realiza persistência em disco.
- Os dados são perdidos quando a instância é encerrada.
- É utilizado automaticamente quando `TESTING=True`.

Essa implementação é especialmente útil para testes automatizados.

**Observação sobre o código atual:** o arquivo `repository/hash.py` possui duas declarações da classe `HashRepository`. A segunda definição substitui a primeira durante a execução do módulo. A primeira declaração é redundante e pode ser removida para evitar duplicação.

---

## 6.4. repository/sqlite.py

O módulo `sqlite.py` implementa o `SQLiteRepository`.

Essa classe utiliza a biblioteca padrão `sqlite3` para armazenar os dados em um banco SQLite.

Diferentemente do HashRepository, os dados ficam armazenados em um arquivo local e continuam disponíveis após o encerramento do processo.

### Importações

```python
import sqlite3

from .entities import Repository
```

| Importação | Finalidade |
|---|---|
| `sqlite3` | Biblioteca padrão para acessar bancos SQLite. |
| `Repository` | Contrato abstrato de persistência. |

### Classe SQLiteRepository

```python
class SQLiteRepository(Repository):
```

A classe implementa os métodos obrigatórios da interface `Repository`.

### Construtor

```python
def __init__(self, db_path):
    self.db_path = db_path
    self._create_game_table()
```

O parâmetro `db_path` representa o caminho do arquivo SQLite.

Durante a inicialização, o repositório chama `_create_game_table()`.

### Método _create_game_table()

Esse método cria a tabela `game` caso ela ainda não exista.

```python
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

A tabela possui três colunas:

| Coluna | Tipo | Finalidade |
|---|---|---|
| `game_id` | TEXT | Identificador da partida e chave primária. |
| `password` | TEXT | Senha codificada. |
| `attempts` | INTEGER | Quantidade de tentativas armazenada. |

### Método store()

O método `store()` insere uma nova partida:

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

O código utiliza parâmetros posicionais `?` para fornecer os valores à instrução SQL.

Isso evita concatenar diretamente os dados recebidos na consulta.

A quantidade de tentativas é inicializada com zero, independentemente do valor de `attempts` presente no dicionário recebido.

A operação utiliza `INSERT`, portanto não atualiza automaticamente registros que já possuem o mesmo identificador.

### Método retrieve()

O método recupera os dados da partida:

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

Quando encontra o registro, retorna um dicionário com `password` e `attempts`.

Quando não encontra a partida, retorna `None`.

### Gerenciamento de conexão

O SQLite abre e fecha uma conexão em cada operação.

Isso acontece nos métodos de criação da tabela, armazenamento e recuperação.

---

## 6.5. repository/postgres.py

O módulo `postgres.py` implementa o `PostgresRepository`.

Ele utiliza a biblioteca `psycopg2` para acessar um banco de dados PostgreSQL.

### Importações

```python
import psycopg2

from .entities import Repository
```

| Importação | Finalidade |
|---|---|
| `psycopg2` | Estabelecer conexões e executar operações no PostgreSQL. |
| `Repository` | Contrato abstrato de persistência. |

### Classe PostgresRepository

```python
class PostgresRepository(Repository):
```

A classe implementa as operações de armazenamento e recuperação de partidas.

### Construtor

```python
def __init__(self, db_string):
    self.db_string = db_string
    self.conn = psycopg2.connect(self.db_string)
    self._create_game_table()
```

O parâmetro `db_string` contém as informações necessárias para estabelecer a conexão.

No Guess Game, a string é construída na factory Flask utilizando:

- `DB_NAME`
- `DB_USER`
- `DB_PASSWORD`
- `DB_HOST`

A conexão é criada durante a inicialização do repositório.

### Método _create_game_table()

O método cria a tabela `game`, caso ela ainda não exista.

```python
cursor.execute('''
    CREATE TABLE IF NOT EXISTS game (
        game_id TEXT PRIMARY KEY,
        password TEXT,
        attempts INTEGER
    )
''')

conn.commit()
```

A estrutura é equivalente à utilizada pelo SQLite.

### Método store()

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

O método utiliza `INSERT` para armazenar uma nova partida.

Os parâmetros SQL utilizam `%s`, conforme o padrão do adaptador psycopg2.

A quantidade de tentativas é inicializada com zero.

### Método retrieve()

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

O método consulta a tabela e retorna os dados da partida.

Se não encontrar o registro, retorna `None`.

### Gerenciamento de conexão

Diferentemente do SQLite, o PostgreSQL mantém a conexão no atributo:

```python
self.conn
```

Essa conexão é estabelecida no construtor e reutilizada nas operações.

O código atual não apresenta um método próprio de encerramento da conexão. Portanto, o gerenciamento do ciclo de vida e o fechamento da conexão são pontos que merecem melhoria.

### Características

- Utiliza PostgreSQL.
- Conecta-se por meio de `psycopg2`.
- Cria a tabela durante a inicialização.
- Utiliza consultas parametrizadas.
- Mantém uma conexão na instância do repositório.
- Retorna `None` quando uma partida não existe.

---

## 6.6. repository/dynamodb.py

O módulo `dynamodb.py` implementa o `DynamoDBRepository`.

Ele utiliza a biblioteca `boto3`, SDK da AWS para Python, para acessar o Amazon DynamoDB.

### Importações

```python
import boto3

from flask import current_app

from .entities import Repository
```

| Importação | Finalidade |
|---|---|
| `boto3` | Comunicação com os serviços AWS. |
| `current_app` | Acesso ao contexto Flask para registrar mensagens de log. |
| `Repository` | Contrato abstrato de persistência. |

### Classe DynamoDBRepository

```python
class DynamoDBRepository(Repository):
```

A classe utiliza uma tabela DynamoDB para armazenar os dados das partidas.

### Construtor

```python
def __init__(self, table_name, endpoint_url=None):
    self.table_name = table_name
    self.endpoint_url = endpoint_url

    self.dynamodb = boto3.resource(
        'dynamodb',
        endpoint_url=self.endpoint_url
    )

    self.table = self.dynamodb.Table(self.table_name)
```

Os parâmetros são:

| Parâmetro | Finalidade |
|---|---|
| `table_name` | Nome da tabela DynamoDB. |
| `endpoint_url` | Endpoint opcional para conexão com um serviço DynamoDB alternativo ou local. |

O recurso boto3 é criado e a referência à tabela é armazenada no atributo `self.table`.

### Estrutura dos dados

Cada partida é armazenada como um item contendo:

```json
{
    "game_id": "aB12cD34",
    "data": {
        "password": "c2VuaGExMjM=",
        "attempts": []
    }
}
```

O atributo `game_id` identifica o item.

O atributo `data` contém as informações da partida.

### Método store()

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

O método utiliza `put_item()` para armazenar o item na tabela.

A operação pode substituir um item existente com a mesma chave primária.

Diferentemente dos repositórios SQL, o método retorna a resposta da operação `put_item()` do boto3.

### Método retrieve()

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

O método:

1. Registra uma mensagem de log.
2. Consulta a tabela pelo identificador.
3. Verifica se existe um item na resposta.
4. Lança `KeyError` quando o item não é encontrado.
5. Retorna o conteúdo do atributo `data` quando encontra o registro.

### Características

- Utiliza Amazon DynamoDB.
- Integra-se à AWS por meio de boto3.
- Utiliza `game_id` como chave do item.
- Armazena os dados da partida no atributo `data`.
- Retorna os dados armazenados quando encontra o item.
- Lança `KeyError` quando não encontra o identificador.

---

# 7. Comparação entre os repositórios

Embora todas as implementações sigam o contrato `Repository`, existem diferenças importantes entre elas.

| Característica | Hash | SQLite | PostgreSQL | DynamoDB |
|---|---|---|---|---|
| Tecnologia | Dicionário Python | SQLite | PostgreSQL | Amazon DynamoDB |
| Armazenamento | Memória | Arquivo local | Banco relacional | Banco NoSQL gerenciado |
| Persistência após encerrar o processo | Não | Sim | Sim | Sim |
| Conexão externa | Não | Não | Sim | Sim |
| Método de armazenamento | Dicionário | INSERT SQL | INSERT SQL | `put_item()` |
| Método de consulta | Dicionário | SELECT SQL | SELECT SQL | `get_item()` |
| Registro inexistente | `KeyError` | `None` | `None` | `KeyError` |
| Utilização no projeto | Testes | Alternativa | Configuração Docker | Padrão da factory |

### 7.1. Diferenças importantes no contrato

O contrato abstrato define somente:

```python
store(id, data)
retrieve(id)
```

Ele não padroniza todos os detalhes do comportamento interno.

Por isso, as implementações apresentam diferenças:

- `HashRepository.store()` não retorna um valor.
- `SQLiteRepository.store()` não retorna um valor.
- `PostgresRepository.store()` não retorna um valor.
- `DynamoDBRepository.store()` retorna a resposta do boto3.
- Hash e DynamoDB lançam `KeyError` para identificadores inexistentes.
- SQLite e PostgreSQL retornam `None` quando não encontram registros.

Essa diferença influencia diretamente o tratamento de erros das rotas Flask.

No código atual, a rota `/guess/<game_id>` captura `KeyError`, mas não trata o retorno `None` dos repositórios SQL.

Uma melhoria arquitetural seria padronizar o comportamento de todos os repositórios para que a aplicação trate a ausência de uma partida da mesma maneira, independentemente da tecnologia utilizada.

---

# 8. Como os módulos trabalham em conjunto

Os módulos não funcionam isoladamente. Eles se comunicam por meio de importações, chamadas de funções, instâncias de classes e objetos compartilhados no contexto Flask.

## 8.1. Fluxo de inicialização

O arquivo `run.py` importa e executa `create_app()`:

```python
from guess import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```

A factory configura a aplicação, seleciona o repositório e registra as rotas.

```mermaid
flowchart TD
    A["run.py"] --> B["guess/__init__.py"]
    B --> C["create_app()"]
    C --> D["Carrega configurações"]
    D --> E["Inicializa CORS e OpenTelemetry"]
    E --> F["Seleciona Repository"]
    F --> G["Registra game_bp"]
    G --> H["Disponibiliza aplicação Flask"]
    H --> I["app.run()"]
```

## 8.2. Fluxo de criação de uma partida

Quando o frontend envia uma requisição para `/create`, o Flask executa a função `create_game()`.

```mermaid
flowchart TD
    A["Frontend React"] --> B["POST /create"]
    B --> C["game_routes.py"]
    C --> D["Lê password do JSON"]
    D --> E["Codifica em Base64"]
    E --> F["Gera game_id"]
    F --> G["Monta dicionário da partida"]
    G --> H["current_app.db.store()"]
    H --> I["Repository selecionado"]
    I --> J["Armazena os dados"]
    J --> K["Resposta JSON com game_id"]
```

## 8.3. Fluxo de envio de um palpite

Quando o jogador envia um palpite, a rota recupera os dados da partida e utiliza a classe `Guess`.

```mermaid
flowchart TD
    A["Frontend React"] --> B["POST /guess/game_id"]
    B --> C["game_routes.py"]
    C --> D["current_app.db.retrieve()"]
    D --> E["Repository"]
    E --> F["Dados da partida"]
    F --> G["Decodifica a senha"]
    G --> H["Instancia Guess"]
    H --> I["Guess.attempt()"]
    I --> J["compare_strings()"]
    J --> K["Resultado ou WrongAttempt"]
    K --> L["Resposta JSON"]
    L --> A
```

## 8.4. Relação entre os pacotes

A arquitetura pode ser resumida da seguinte maneira:

```mermaid
flowchart TD
    A["run.py"] --> B["Pacote guess"]
    B --> C["__init__.py"]
    C --> D["game_routes.py"]
    D --> E["discover.py"]
    C --> F["Pacote repository"]
    D --> F
    F --> G["entities.py"]
    G --> H["hash.py"]
    G --> I["sqlite.py"]
    G --> J["postgres.py"]
    G --> K["dynamodb.py"]
```

O pacote `guess` concentra a aplicação e as regras do jogo.

O pacote `repository` concentra o contrato e as implementações de persistência.

A separação permite alterar o mecanismo de armazenamento sem precisar reescrever a lógica de comparação ou os endpoints.

---

# 9. Módulos de teste

## 9.1. tests/test_app.py

O módulo `test_app.py` contém os testes automatizados da aplicação Flask.

Ele utiliza Pytest e o cliente de testes disponibilizado pelo Flask.

### Importações

```python
import pytest

from guess import create_app
```

### Fixture client

O projeto define a seguinte fixture:

```python
@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

A fixture:

1. Cria uma instância da aplicação.
2. Ativa `TESTING=True`.
3. Seleciona automaticamente o `HashRepository`.
4. Cria um cliente de testes Flask.
5. Disponibiliza esse cliente para os testes.

O cliente permite simular chamadas HTTP sem iniciar o servidor Flask.

### Teste de criação

O teste `test_create_game()` envia uma requisição POST:

```python
response = client.post(
    '/create',
    json={'password': 'testpassword'}
)
```

Em seguida, verifica:

```python
assert response.status_code == 200

data = response.get_json()

assert 'game_id' in data
assert len(data['game_id']) == 8
```

O teste confirma que a rota cria uma partida e retorna um identificador de oito caracteres.

### Teste de palpites

O teste `test_guess()` verifica três situações:

- Envio de um palpite correto.
- Envio de um palpite incorreto.
- Consulta de uma partida inexistente.

Esses testes validam os principais comportamentos dos endpoints utilizando o repositório em memória.

**Limitação atual:** os testes não validam diretamente as implementações SQLite, PostgreSQL e DynamoDB. Também não cobrem todos os cenários de dados inválidos ou falhas de conexão.

---

# 10. Bibliotecas externas e módulos da biblioteca padrão

Além dos módulos desenvolvidos no próprio projeto, o backend utiliza bibliotecas externas e módulos nativos do Python.

## 10.1. Bibliotecas externas

| Biblioteca | Utilização |
|---|---|
| Flask | Criação da aplicação e das rotas HTTP. |
| Flask-CORS | Configuração de CORS. |
| boto3 | Comunicação com Amazon DynamoDB. |
| psycopg2 | Comunicação com PostgreSQL. |
| OpenTelemetry | Instrumentação e observabilidade da aplicação. |

As dependências estão declaradas em `requirements.txt`.

## 10.2. Biblioteca padrão do Python

| Módulo | Utilização |
|---|---|
| `pathlib` | Manipulação de caminhos de arquivos. |
| `hashlib` | Cálculo de hash SHA-256. |
| `base64` | Codificação e decodificação da senha. |
| `random` | Geração aleatória do identificador. |
| `string` | Conjunto de letras e números para o identificador. |
| `sqlite3` | Acesso ao banco SQLite. |
| `abc` | Criação da classe abstrata Repository. |

---

# 11. Como funcionam as importações Python?

Python permite importar módulos, pacotes, funções e classes de diferentes maneiras.

## 11.1. Importação de um módulo completo

```python
import random

value = random.randint(1, 10)
```

O módulo é importado pelo nome, e seus recursos são acessados por meio do operador `.`.

## 11.2. Importação de elementos específicos

```python
from flask import Flask, jsonify
```

Nesse caso, somente os elementos informados são importados diretamente para o módulo atual.

## 11.3. Importação relativa

```python
from .entities import Repository
```

O ponto indica que o módulo `entities` pertence ao mesmo pacote do módulo que realiza a importação.

Esse padrão é utilizado pelos módulos de `repository/`.

Outro exemplo:

```python
from .discover import Guess, WrongAttempt
```

Nesse caso, `game_routes.py` importa classes de `discover.py`, que pertence ao mesmo pacote `guess`.

## 11.4. Importação a partir de um pacote

```python
from guess import create_app
```

Essa instrução importa a função `create_app`, disponibilizada pelo pacote `guess`.

A função está definida em:

```text
guess/__init__.py
```

## 11.5. Importação de módulos de um pacote

```python
from repository import dynamodb, hash, sqlite, postgres
```

Essa instrução importa os módulos de persistência utilizados pela factory Flask.

Posteriormente, as classes são acessadas utilizando o nome do módulo:

```python
hash.HashRepository()
```

```python
sqlite.SQLiteRepository(db_path)
```

```python
postgres.PostgresRepository(db_string)
```

---

# 12. Criando novos módulos no projeto

A arquitetura modular permite adicionar novas funcionalidades sem concentrar todo o código nos arquivos existentes.

Por exemplo, caso seja necessário separar validações de entrada, poderíamos criar:

```text
guess/
│
├── __init__.py
├── discover.py
├── game_routes.py
└── validators.py
```

O módulo `validators.py` poderia agrupar funções de validação.

Exemplo didático:

```python
def validate_game_id(game_id):
    return len(game_id) == 8
```

Para importar essa função em outro módulo do pacote:

```python
from .validators import validate_game_id
```

Esse exemplo demonstra uma possibilidade de extensão da arquitetura. A função `validate_game_id()` não existe atualmente no projeto.

Da mesma forma, seria possível adicionar um novo repositório:

```text
repository/
│
├── __init__.py
├── entities.py
├── hash.py
├── sqlite.py
├── postgres.py
├── dynamodb.py
└── redis.py
```

Uma nova implementação precisaria herdar de `Repository` e implementar:

```python
store(id, data)
retrieve(id)
```

Também seria necessário adicionar sua seleção na factory `create_app()`.

---

# 13. Pontos de atenção identificados no código atual

A análise dos módulos identificou alguns pontos que merecem atenção durante a manutenção do projeto.

| Arquivo | Ponto identificado | Consequência ou recomendação |
|---|---|---|
| `repository/hash.py` | A classe `HashRepository` está declarada duas vezes. | Remover a primeira declaração redundante. |
| `guess/game_routes.py` | `hash_password()` está declarada, mas não é utilizada pelas rotas. | Remover se não houver uso futuro ou integrá-la adequadamente ao fluxo de segurança. |
| `guess/game_routes.py` | A senha é codificada com Base64. | Base64 não protege senhas; utilizar um mecanismo apropriado de hash de senhas. |
| `guess/game_routes.py` | O tratamento de `KeyError` não contempla o retorno `None` dos repositórios SQL. | Padronizar o comportamento de partida inexistente. |
| `repository/entities.py` | O contrato não padroniza os retornos nem o tratamento de registros inexistentes. | Definir um comportamento uniforme para todas as implementações. |
| `repository/postgres.py` | A conexão é mantida na instância e não há método explícito de encerramento. | Implementar gerenciamento do ciclo de vida da conexão. |
| `repository/sqlite.py` | Cada operação abre e fecha uma conexão. | Preservar o fechamento mesmo quando ocorrer uma exceção, utilizando gerenciamento de contexto. |
| `guess/__init__.py` | A factory imprime todas as configurações. | Evitar exposição de credenciais nos logs. |

Esses pontos não impedem a compreensão da arquitetura, mas representam oportunidades de melhoria na qualidade, segurança e manutenção do código.

---

# 14. Considerações finais

A organização do Guess Game utiliza módulos e pacotes Python para separar as principais responsabilidades do backend.

O pacote `guess` reúne a inicialização da aplicação Flask, os endpoints HTTP e as regras de negócio responsáveis pela avaliação dos palpites.

O pacote `repository` implementa a camada de persistência, utilizando uma interface abstrata que permite trabalhar com diferentes tecnologias de armazenamento.

O contrato `Repository` reduz o acoplamento entre as rotas e os bancos de dados, enquanto a Application Factory permite selecionar a implementação adequada conforme o ambiente de execução.

Essa estrutura facilita a manutenção, os testes e a evolução da aplicação.

Compreender a relação entre os módulos é fundamental para entender como o frontend se comunica com o Flask, como as regras do jogo são executadas e como os dados das partidas são armazenados.

---

## 15. Documentação relacionada

Para aprofundar o funcionamento dos componentes, consulte também:

- [Python — Linguagem e fundamentos](python.md)
- [Flask — Framework Backend](../api/flask.md)
- [Endpoints da API](../api/endpoints.md)
- [API do Guess Game](../api/api.md)
- [Backend — Arquitetura e inicialização](../backend/backend.md)
- [Pacote guess](../backend/guess.md)
- [Camada Repository](../backend/repository.md)
- [Testes com Pytest](../testes/pytest.md)