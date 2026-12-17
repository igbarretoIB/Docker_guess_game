# Pacote Guess

## 1. Introdução

O pacote `guess` concentra os componentes responsáveis pela inicialização da aplicação Flask, pelo registro das rotas HTTP e pela implementação das regras de domínio do jogo Guess Game.

Desenvolvido em Python, o pacote organiza as funcionalidades do backend em três módulos:

- `__init__.py`: cria e configura a aplicação Flask por meio da função `create_app()`.
- `game_routes.py`: define as rotas HTTP para criação de partidas e envio de palpites.
- `discover.py`: implementa a lógica de comparação entre a palavra secreta e os palpites enviados.

Essa organização separa a inicialização da aplicação, a comunicação HTTP e as regras do jogo, facilitando a manutenção e os testes.

## 2. Organização do pacote

A estrutura do diretório é:

```text
guess/
├── __init__.py
├── game_routes.py
└── discover.py
```

Cada arquivo possui uma responsabilidade específica.

| Arquivo | Responsabilidade |
|---|---|
| `__init__.py` | Inicialização da aplicação Flask, configuração de extensões, seleção do repositório e registro das rotas. |
| `game_routes.py` | Implementação das rotas HTTP para criação de partidas e avaliação de palpites. |
| `discover.py` | Implementação das regras de comparação de palavras, validação de palpites e mensagens de erro. |

O pacote `guess` utiliza também o pacote `repository`, responsável pelas implementações de persistência.

A relação entre esses componentes pode ser representada assim:

```mermaid
flowchart TD
    A["run.py"] --> B["guess/__init__.py"]
    B --> C["create_app()"]
    C --> D["Configura Flask"]
    C --> E["Seleciona Repository"]
    C --> F["Registra game_bp"]
    F --> G["game_routes.py"]
    G --> H["discover.py"]
    G --> I["current_app.db"]
    I --> J["Pacote repository"]
    J --> K["Mecanismo de persistência"]
    C --> L["Rota /health"]
```

## 3. Inicialização da aplicação — `__init__.py`

O arquivo `guess/__init__.py` disponibiliza a função `create_app()`, responsável por criar e configurar uma instância da aplicação Flask.

Essa função implementa o padrão **Application Factory**, utilizado para separar a criação da aplicação de sua execução.

O módulo também importa as implementações de repositório:

```python
from repository import dynamodb, hash, sqlite, postgres
```

Isso permite que a aplicação selecione o mecanismo de persistência conforme a configuração recebida.

### 3.1. O padrão Application Factory

Application Factory é um padrão de organização no qual uma função é responsável por criar e configurar uma aplicação.

Em vez de concentrar a criação do objeto Flask diretamente no escopo global do módulo, utiliza-se uma função que retorna uma instância configurada.

No projeto, essa função é:

```python
def create_app(config=None):
    ...
```

O parâmetro `config` permite fornecer configurações adicionais ou sobrescrever configurações carregadas do ambiente.

Esse padrão oferece algumas vantagens:

- Permite criar diferentes instâncias da aplicação.
- Facilita a configuração de ambientes distintos.
- Simplifica a criação de testes automatizados.
- Favorece a organização dos componentes Flask.
- Permite selecionar diferentes mecanismos de persistência.
- Evita concentrar toda a inicialização em um único ponto de execução.

### 3.2. Criação da aplicação Flask

O primeiro passo da função é criar a instância:

```python
app = Flask(__name__)
```

O objeto `Flask` representa a aplicação web.

O parâmetro `__name__` informa ao Flask o módulo em que a aplicação está sendo criada, permitindo que ele identifique recursos associados ao pacote.

### 3.3. Carregamento das variáveis de ambiente

Em seguida, o código executa:

```python
app.config.from_prefixed_env()
```

Esse método carrega variáveis de ambiente que possuem o prefixo `FLASK_` e as disponibiliza na configuração da aplicação sem esse prefixo.

Por exemplo:

```text
FLASK_DB_TYPE=postgres
FLASK_DB_NAME=guessgame
FLASK_DB_USER=guessuser
```

As configurações correspondentes ficam disponíveis como:

```python
app.config["DB_TYPE"]
app.config["DB_NAME"]
app.config["DB_USER"]
```

Essa abordagem permite configurar o backend sem precisar inserir diretamente os parâmetros de conexão no código Python.

O projeto também executa:

```python
print(app.config)
```

Essa instrução imprime a configuração carregada no processo. Como as configurações podem conter informações sensíveis, é importante evitar a exposição de senhas e credenciais nos logs de ambientes reais.

### 3.4. Configuração do CORS

O código configura o CORS:

```python
CORS(app)
```

CORS significa *Cross-Origin Resource Sharing*.

É um mecanismo de segurança dos navegadores que controla quando uma aplicação web pode realizar requisições para uma origem diferente daquela que disponibilizou a página.

No projeto, o Flask utiliza a extensão `flask-cors` para configurar esse comportamento.

A configuração apresentada não restringe explicitamente as origens por meio de uma lista de domínios.

### 3.5. Aplicação de configurações adicionais

Depois do carregamento das variáveis de ambiente e da configuração do CORS, o código executa:

```python
app.config.update(config or {})
```

Essa instrução aplica as configurações fornecidas pelo argumento `config`.

Caso nenhuma configuração seja informada, é utilizado um dicionário vazio.

Uma utilização importante acontece nos testes:

```python
app = create_app({'TESTING': True})
```

Nesse caso, a aplicação recebe a configuração `TESTING=True`.

Como a atualização acontece depois do carregamento das variáveis de ambiente, os valores informados pelo argumento `config` podem sobrescrever os valores anteriormente carregados.

### 3.6. Instrumentação OpenTelemetry

O projeto também registra a instrumentação do Flask:

```python
FlaskInstrumentor().instrument_app(app)
```

O OpenTelemetry é um conjunto de ferramentas e padrões para observabilidade de aplicações.

Ele permite instrumentar aplicações para coletar informações como:

- Rastreamento de requisições.
- Informações de execução.
- Spans associados às operações.
- Dados utilizados na observabilidade e no diagnóstico.

A instrução registra a instrumentação na aplicação Flask.

A presença dessa chamada não significa, por si só, que exista um backend de observabilidade ou um coletor configurado. A exportação dos dados depende da configuração adicional do ambiente.

## 4. Seleção do mecanismo de persistência

Uma das responsabilidades de `create_app()` é selecionar a implementação de repositório utilizada pela aplicação.

O código verifica se a aplicação está em modo de teste:

```python
if app.config.get('TESTING'):
    app.db = hash.HashRepository()
```

Quando `TESTING=True`, é utilizado o `HashRepository`, que mantém os dados em memória.

Caso contrário, a aplicação consulta a configuração `DB_TYPE`:

```python
db_type = app.config.get('DB_TYPE', 'dynamodb')
```

Se a configuração não estiver definida, o valor padrão será `dynamodb`.

### 4.1. SQLite

Quando o tipo configurado é `sqlite`, a aplicação utiliza:

```python
elif db_type == 'sqlite':
    path = "{}/db/database.db".format(
        pathlib.Path(__file__).parent.parent.absolute()
    )

    app.db = sqlite.SQLiteRepository(
        app.config.get('DB_PATH', path)
    )
```

O código calcula um caminho padrão para o arquivo de banco de dados e permite sobrescrevê-lo utilizando `DB_PATH`.

A implementação utilizada é `SQLiteRepository`.

### 4.2. DynamoDB

Quando o tipo configurado é `dynamodb`, o código executa:

```python
elif db_type == 'dynamodb':
    db_table_name = app.config.get(
        'DB_TABLE_NAME',
        'GameTable'
    )

    app.db = dynamodb.DynamoDBRepository(db_table_name)
```

A configuração `DB_TABLE_NAME` define o nome da tabela.

Caso não seja informada, o nome padrão será `GameTable`.

A aplicação instancia `DynamoDBRepository` com esse nome.

### 4.3. PostgreSQL

Quando o tipo configurado é `postgres`, o código constrói uma string de conexão:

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
        app.logger.error(f"Error connecting to database: {e}")
        raise e
```

A string reúne os parâmetros necessários para a conexão:

| Configuração | Finalidade |
|---|---|
| `DB_NAME` | Nome do banco de dados. |
| `DB_USER` | Usuário de conexão. |
| `DB_PASSWORD` | Senha de conexão. |
| `DB_HOST` | Host do servidor PostgreSQL. |

O repositório é criado por meio de `PostgresRepository`.

Caso ocorra uma exceção durante essa inicialização, o erro é registrado no logger da aplicação e propagado novamente.

### 4.4. Resumo da seleção

| Condição | Implementação utilizada |
|---|---|
| `TESTING=True` | `HashRepository` |
| `DB_TYPE=sqlite` | `SQLiteRepository` |
| `DB_TYPE=dynamodb` | `DynamoDBRepository` |
| `DB_TYPE=postgres` | `PostgresRepository` |

**Observação:** o código não apresenta um bloco `else` para tipos de banco desconhecidos. Portanto, se `TESTING` não estiver ativo e `DB_TYPE` receber um valor diferente dos três tipos reconhecidos, a função não atribuirá um repositório a `app.db`.

Para conhecer os detalhes de cada implementação, consulte [repository.md](repository.md).

## 5. Registro das rotas HTTP

Depois da configuração da aplicação e da seleção do repositório, o código importa e registra o Blueprint:

```python
from .game_routes import game_bp

app.register_blueprint(game_bp)
```

### 5.1. O que é Blueprint?

Blueprint é um recurso do Flask que permite organizar rotas em módulos independentes.

Em aplicações maiores, ele evita concentrar todos os endpoints em um único arquivo.

No projeto, o Blueprint é definido em `game_routes.py`:

```python
game_bp = Blueprint('game_bp', __name__)
```

O objeto `game_bp` agrupa as rotas relacionadas às operações do jogo.

Depois de registrado na aplicação, seus endpoints ficam disponíveis para receber requisições HTTP.

### 5.2. Rotas implementadas

O módulo `game_routes.py` declara duas rotas:

| Método | Endpoint | Função | Finalidade |
|---|---|---|---|
| POST | `/create` | `create_game()` | Criar uma partida. |
| POST | `/guess/<game_id>` | `guess()` | Avaliar um palpite para uma partida. |

Além dessas rotas, `create_app()` registra diretamente o endpoint `/health`.

## 6. Endpoint de saúde — `/health`

O endpoint de saúde é declarado diretamente em `create_app()`:

```python
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})
```

Ele aceita requisições HTTP GET e retorna um objeto JSON:

```json
{
    "status": "ok"
}
```

Essa rota é utilizada para verificar se a aplicação Flask está respondendo.

No Docker Compose, o healthcheck do backend realiza uma requisição para:

```text
http://127.0.0.1:5000/health
```

Se a requisição for bem-sucedida, o comando de verificação considera que a aplicação respondeu corretamente.

**Importante:** esse endpoint verifica a resposta da aplicação Flask. Ele não executa uma validação completa da disponibilidade de todos os mecanismos de persistência.

## 7. Rotas HTTP — `game_routes.py`

O arquivo `game_routes.py` implementa os endpoints utilizados para criar partidas e avaliar palpites.

O módulo importa os recursos necessários:

```python
import hashlib
import base64
import random
import string

from flask import Blueprint, jsonify, request, current_app

from .discover import Guess, WrongAttempt
```

As principais dependências são:

| Biblioteca ou recurso | Finalidade |
|---|---|
| `hashlib` | Disponibiliza algoritmos de hash. |
| `base64` | Codifica e decodifica a senha armazenada. |
| `random` | Gera elementos aleatórios. |
| `string` | Fornece os caracteres utilizados no identificador. |
| `Blueprint` | Agrupa as rotas do jogo. |
| `jsonify` | Produz respostas JSON. |
| `request` | Acessa os dados da requisição HTTP. |
| `current_app` | Acessa a aplicação Flask ativa e seu repositório. |
| `Guess` | Implementa a avaliação dos palpites. |
| `WrongAttempt` | Representa uma tentativa incorreta. |

### 7.1. Criação do Blueprint

O módulo cria o agrupamento de rotas:

```python
game_bp = Blueprint('game_bp', __name__)
```

As rotas são associadas a esse objeto por meio do decorador `@game_bp.route()`.

Isso permite que a aplicação principal registre todas as rotas do módulo com:

```python
app.register_blueprint(game_bp)
```

Como o Blueprint é registrado sem um `url_prefix`, os caminhos declarados nas rotas são utilizados diretamente.

## 8. Função `hash_password()`

O arquivo `game_routes.py` também declara:

```python
def hash_password(password, salt):
    hasher = hashlib.sha256()
    hasher.update(f"{salt}{password}".encode('utf-8'))
    return hasher.hexdigest()
```

A função concatena o salt à senha, converte o resultado para bytes e calcula um hash SHA-256.

O resultado é retornado em formato hexadecimal.

Parâmetros:

| Parâmetro | Descrição |
|---|---|
| `password` | Senha original. |
| `salt` | Valor adicional concatenado à senha. |

Embora a função esteja declarada no módulo, ela não é chamada pelas funções `create_game()` ou `guess()` na implementação atual.

É importante não confundir essa função com o armazenamento efetivamente realizado na criação de partidas: o código atual utiliza Base64 para codificar a senha antes de armazená-la.

**Atenção:** SHA-256 simples com salt não é, isoladamente, a abordagem recomendada para armazenamento seguro de senhas de usuários. Para esse objetivo, normalmente são utilizados algoritmos próprios para derivação de senhas, como Argon2id, scrypt ou bcrypt.

## 9. Criação de partidas — `create_game()`

A função `create_game()` implementa o endpoint responsável pela criação de uma nova partida.

A declaração é:

```python
@game_bp.route('/create', methods=['POST'])
def create_game():
    ...
```

A rota aceita o método HTTP POST.

### 9.1. Recebimento da senha

A função obtém a senha a partir do JSON enviado na requisição:

```python
password = request.json['password']
```

Portanto, o corpo da requisição deve conter a propriedade `password`.

Exemplo:

```json
{
    "password": "senha123"
}
```

### 9.2. Codificação Base64

Em seguida, a senha é codificada:

```python
encoded_password = base64.b64encode(
    password.encode('utf-8')
).decode()
```

O processo acontece em três etapas:

1. `encode('utf-8')` transforma a string em bytes.
2. `base64.b64encode()` converte os bytes para Base64.
3. `decode()` transforma o resultado em uma string Python.

**Importante:** Base64 é uma codificação, não um algoritmo de criptografia ou hash. O valor original pode ser recuperado utilizando a operação inversa.

### 9.3. Geração do identificador

O código gera um identificador aleatório:

```python
game_id = ''.join(
    random.choices(
        string.ascii_letters + string.digits,
        k=8
    )
)
```

São utilizados:

- `string.ascii_letters`: letras maiúsculas e minúsculas.
- `string.digits`: números de 0 a 9.
- `random.choices()`: seleciona caracteres aleatórios.
- `k=8`: define oito caracteres.

O resultado é uma string de oito caracteres que identifica a partida.

### 9.4. Estrutura dos dados da partida

A função prepara os dados:

```python
data = {
    'password': f"{encoded_password}",
    'attempts': []
}
```

O registro contém:

| Campo | Descrição |
|---|---|
| `password` | Senha codificada em Base64. |
| `attempts` | Lista inicialmente vazia de tentativas. |

### 9.5. Persistência

Os dados são armazenados pelo repositório associado à aplicação:

```python
current_app.db.store(game_id, data)
```

`current_app` é um proxy do Flask que representa a aplicação ativa durante o processamento da requisição.

O atributo `db` foi definido anteriormente pela função `create_app()`.

Dessa forma, a rota não precisa conhecer diretamente se os dados estão sendo armazenados em PostgreSQL, SQLite, DynamoDB ou memória.

### 9.6. Resposta da API

Depois do armazenamento, a função retorna:

```python
return jsonify({'game_id': game_id})
```

A resposta é um JSON contendo o identificador da partida.

Exemplo:

```json
{
    "game_id": "aB12cD34"
}
```

Como não há código de status explícito na resposta, o Flask utiliza HTTP 200 como padrão.

### 9.7. Fluxo completo da criação

```mermaid
flowchart TD
    A["POST /create"] --> B["Recebe JSON"]
    B --> C["Lê password"]
    C --> D["Codifica senha em Base64"]
    D --> E["Gera game_id de 8 caracteres"]
    E --> F["Cria estrutura password + attempts"]
    F --> G["current_app.db.store()"]
    G --> H["Retorna JSON com game_id"]
```

## 10. Envio e avaliação de palpites — `guess()`

A função `guess()` implementa o endpoint responsável por avaliar uma tentativa de adivinhação.

Sua declaração é:

```python
@game_bp.route('/guess/<game_id>', methods=['POST'])
def guess(game_id):
    ...
```

O endpoint recebe um identificador de partida como parte da URL.

Por exemplo:

```text
POST /guess/aB12cD34
```

O trecho `<game_id>` é um parâmetro dinâmico da rota.

### 10.1. Recuperação dos dados da partida

A função inicia recuperando os dados:

```python
data = current_app.db.retrieve(game_id)
```

O método `retrieve()` consulta o repositório utilizando o identificador informado.

O comportamento quando o identificador não existe depende da implementação do repositório. No caso do `HashRepository`, utilizado nos testes automatizados, a consulta pode gerar um `KeyError`.

**Atenção:** a rota atual captura `KeyError`, mas não verifica se `retrieve()` retornou `None`. Portanto, não é correto afirmar que todos os repositórios têm suas respostas normalizadas para HTTP 404.

### 10.2. Recebimento do palpite

O palpite é obtido do corpo JSON:

```python
myguess = request.json['guess']
```

Exemplo:

```json
{
    "guess": "palpite"
}
```

A propriedade esperada é `guess`.

### 10.3. Decodificação da senha

Como a senha foi armazenada em Base64 durante a criação da partida, a função precisa recuperar o valor original:

```python
decoded_password = base64.b64decode(
    data['password']
).decode()
```

A operação `base64.b64decode()` realiza a decodificação.

Depois, `decode()` converte os bytes resultantes em uma string.

### 10.4. Criação do avaliador

O código instancia a classe `Guess`:

```python
guess = Guess(decoded_password)
```

A palavra secreta é fornecida ao objeto, que será responsável por comparar o valor recebido com a palavra original.

A implementação dessa classe está no módulo `discover.py`.

### 10.5. Avaliação do palpite

A tentativa é executada por:

```python
guess.attempt(myguess)
```

Se o palpite estiver correto, o método termina normalmente.

Se estiver incorreto, a classe lança a exceção `WrongAttempt`.

A rota captura essa exceção:

```python
try:
    guess.attempt(myguess)
except WrongAttempt as e:
    return jsonify({'result': str(e)})
```

Nesse caso, a mensagem da exceção é utilizada como valor da propriedade `result`.

Se a tentativa estiver correta, a função retorna:

```python
return jsonify({'result': 'Correct'})
```

### 10.6. Tratamento de `KeyError`

A rota possui um tratamento para `KeyError`:

```python
except KeyError:
    current_app.logger.warning(f"Game {game_id} not found")
    return jsonify({'error': 'Game not found'}), 404
```

Quando um `KeyError` é lançado dentro do bloco `try` da função, a exceção é capturada e a rota retorna:

```json
{
    "error": "Game not found"
}
```

com status HTTP 404.

No cenário de um identificador inexistente consultado pelo `HashRepository`, esse comportamento permite informar que a partida não foi encontrada.

Entretanto, é importante observar dois detalhes da implementação atual:

1. O bloco `try` envolve mais operações do que apenas a consulta ao repositório. Assim, um `KeyError` causado pela ausência de `guess` no JSON ou de `password` nos dados recuperados também pode ser interpretado como partida inexistente.
2. Se `retrieve()` retornar `None`, a rota não verifica esse resultado. Ao tentar executar `data['password']`, ocorre um `TypeError`, que não é capturado pelo `except KeyError` e normalmente resulta em HTTP 500.

Portanto, o tratamento atual não uniformiza todos os possíveis comportamentos dos repositórios.

### 10.7. Respostas do endpoint

| Cenário | HTTP | Resposta |
|---|---:|---|
| Palpite correto | 200 | `{"result": "Correct"}` |
| Palpite incorreto | 200 | `{"result": "Mensagem da tentativa incorreta"}` |
| `KeyError` capturado | 404 | `{"error": "Game not found"}` |
| Repositório retorna `None` | Normalmente 500 | Erro decorrente do acesso a `data['password']`. |

Observe que o palpite incorreto não representa um erro HTTP. A requisição foi processada normalmente, mas o resultado da regra de negócio indica que a palavra não foi descoberta.

### 10.8. Fluxo completo da avaliação

```mermaid
flowchart TD
    A["POST /guess/game_id"] --> B["Recupera partida no repository"]
    B --> C["Lê guess do JSON"]
    C --> D["Decodifica senha Base64"]
    D --> E["Cria objeto Guess"]
    E --> F["Executa attempt()"]
    F --> G{"Palpite correto?"}
    G -->|"Sim"| H["Retorna result: Correct"]
    G -->|"Não"| I["Captura WrongAttempt"]
    I --> J["Retorna mensagem em result"]
    B -->|"KeyError"| K["Registra aviso"]
    K --> L["Retorna HTTP 404"]
    B -->|"None"| M["Acesso a data['password']"]
    M --> N["TypeError — normalmente HTTP 500"]
```

## 11. Regras do jogo — `discover.py`

O módulo `discover.py` implementa a lógica de domínio utilizada para avaliar os palpites.

Ele não depende diretamente do Flask nem do repositório.

Sua responsabilidade é comparar a palavra secreta com a tentativa recebida e produzir o resultado correspondente.

O módulo contém:

- `WrongAttempt`: exceção utilizada para representar uma tentativa incorreta.
- `Guess`: classe responsável por avaliar os palpites.
- `plural()`: função auxiliar para construir mensagens no singular ou plural.

### 11.1. Exceção WrongAttempt

A classe é declarada assim:

```python
class WrongAttempt(Exception):
    pass
```

Ela herda de `Exception` e representa uma tentativa que não descobriu a palavra.

A rota `guess()` captura essa exceção para devolver sua mensagem ao cliente.

### 11.2. Classe Guess

A classe recebe a palavra secreta durante sua inicialização:

```python
class Guess:
    def __init__(self, word):
        self.word = word
```

O atributo `self.word` armazena a palavra que será utilizada como referência nas comparações.

### 11.3. Método attempt()

O método `attempt()` verifica se o palpite possui o mesmo tamanho da palavra secreta.

```python
def attempt(self, guess):
    if len(guess) < len(self.word):
        raise WrongAttempt("Incorrect. Guess is too short")

    if len(guess) > len(self.word):
        raise WrongAttempt("Incorrect. Guess is too long")
```

Existem três possibilidades:

1. O palpite é menor que a palavra secreta.
2. O palpite é maior que a palavra secreta.
3. Os dois possuem o mesmo tamanho.

Nos dois primeiros casos, a função lança `WrongAttempt` com uma mensagem específica.

Quando os tamanhos são iguais, o método executa:

```python
correct, wrong = self.compare_strings(guess)
```

O resultado da comparação é utilizado para verificar se todas as posições foram acertadas:

```python
if correct == len(self.word):
    return True
```

Se todas as letras estiverem nas posições corretas, o método retorna `True`.

Caso contrário, lança `WrongAttempt` com uma mensagem contendo as quantidades de letras corretas e incorretas em suas posições.

### 11.4. Método compare_strings()

O método `compare_strings()` realiza a comparação entre a palavra secreta e o palpite.

Primeiro, verifica se os tamanhos são iguais:

```python
if len(target) != len(guess):
    raise WrongAttempt(
        "Incorrect. Both strings must be of the same length."
    )
```

Depois, inicializa os contadores:

```python
correct_letters = 0
correct_positions = 0

target_letter_counted = [False] * len(target)
```

O vetor `target_letter_counted` controla quais posições da palavra secreta já foram consideradas na contagem de letras.

#### Primeira etapa: letras na posição correta

```python
for i in range(len(target)):
    if guess[i] == target[i]:
        correct_positions += 1
        target_letter_counted[i] = True
```

O código percorre as posições e compara os caracteres.

Quando uma letra está na posição correta:

- Incrementa `correct_positions`.
- Marca a posição correspondente como já contabilizada.

#### Segunda etapa: letras corretas em posições diferentes

```python
for i in range(len(guess)):
    if guess[i] != target[i]:
        for j in range(len(target)):
            if guess[i] == target[j] and not target_letter_counted[j]:
                correct_letters += 1
                target_letter_counted[j] = True
                break
```

Essa etapa procura letras que existem na palavra secreta, mas aparecem em posições diferentes.

A lista `target_letter_counted` impede que a mesma ocorrência de uma letra seja contabilizada mais de uma vez.

O método retorna:

```python
return correct_positions, correct_letters
```

O primeiro valor representa a quantidade de letras nas posições corretas. O segundo representa a quantidade de letras existentes na palavra, mas em posições diferentes.

### 11.5. Exemplo de comparação

Considere a palavra secreta:

```text
CASA
```

E o palpite:

```text
SACA
```

Comparação:

| Posição | Palavra secreta | Palpite | Resultado |
|---:|---|---|---|
| 1 | C | S | Letra existente em posição diferente |
| 2 | A | A | Posição correta |
| 3 | S | C | Letra existente em posição diferente |
| 4 | A | A | Posição correta |

Nesse exemplo, o algoritmo identifica duas letras nas posições corretas e duas letras existentes em posições diferentes.

O resultado é:

```python
(2, 2)
```

O método considera as ocorrências das letras, evitando contar repetidamente a mesma posição da palavra secreta.

### 11.6. Função plural()

A função auxiliar `plural()` é utilizada para construir as mensagens:

```python
def plural(word, count):
    return word if count == 1 else word + "s"
```

Se a quantidade for igual a 1, retorna a palavra no singular.

Para os demais valores, acrescenta `s`.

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

## 12. Integração entre os módulos

A arquitetura do pacote separa quatro responsabilidades:

| Camada | Módulo | Responsabilidade |
|---|---|---|
| Inicialização | `__init__.py` | Criação e configuração da aplicação Flask. |
| Comunicação HTTP | `game_routes.py` | Recebimento de requisições e construção de respostas. |
| Regra de domínio | `discover.py` | Comparação das palavras e avaliação dos palpites. |
| Persistência | `repository/` | Armazenamento e recuperação dos dados das partidas. |

O fluxo de criação de uma partida utiliza a rota HTTP para receber os dados, gerar um identificador e chamar o repositório.

O fluxo de avaliação recupera os dados armazenados, utiliza a classe `Guess` para comparar a tentativa e devolve o resultado.

Essa separação permite modificar a implementação de persistência sem precisar reescrever a lógica de comparação das palavras. Entretanto, os contratos de retorno e exceção dos repositórios precisam ser compatíveis com o tratamento implementado nas rotas.

## 13. Testes automatizados

O projeto utiliza Pytest e o cliente de testes do Flask para verificar o comportamento das rotas.

O arquivo de testes correspondente é:

```text
tests/test_app.py
```

### 13.1. Fixture client

A fixture cria uma aplicação em modo de teste:

```python
@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

A configuração `TESTING=True` faz com que `create_app()` utilize o `HashRepository`.

O método `test_client()` disponibiliza um cliente HTTP que permite testar os endpoints sem iniciar um servidor externo.

### 13.2. Teste de criação de partida

O teste `test_create_game()` executa:

```python
response = client.post(
    '/create',
    json={'password': 'testpassword'}
)
```

Depois, verifica:

```python
assert response.status_code == 200

data = response.get_json()

assert 'game_id' in data
assert len(data['game_id']) == 8
```

Esse teste verifica:

- Se a rota aceita a requisição.
- Se a resposta possui status HTTP 200.
- Se o JSON contém `game_id`.
- Se o identificador possui oito caracteres.

### 13.3. Teste de palpites

O teste `test_guess()` verifica três situações:

1. Palpite correto.
2. Palpite incorreto.
3. Identificador de partida inexistente.

Para o palpite correto:

```python
guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'test'}
)

assert guess_response.status_code == 200
assert guess_response.get_json()['result'] == "Correct"
```

Para o palpite incorreto:

```python
wrong_guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'wrong'}
)

assert wrong_guess_response.status_code == 200

assert wrong_guess_response.get_json()['result'].startswith(
    "Incorrect"
)
```

Para uma partida inexistente:

```python
wrong_game_id = client.post(
    '/guess/xxxxxx',
    json={'guess': 'test'}
)

assert wrong_game_id.status_code == 404
```

Esse último cenário verifica o comportamento do `HashRepository` quando o identificador não existe e o `KeyError` é capturado pela rota.

**Limitação da cobertura atual:** esse teste não verifica o comportamento de repositórios que retornam `None` para identificadores inexistentes.

### 13.4. Executar os testes

Na raiz do projeto, execute:

```powershell
uv run pytest tests/test_app.py -v
```

O Pytest executará as funções de teste definidas no arquivo e apresentará o resultado de cada uma.

Atualmente, existem duas funções de teste nesse arquivo: `test_create_game()` e `test_guess()`. A segunda contém três cenários de verificação.

## 14. Referência automática com MkDocstrings

O projeto utiliza o plugin MkDocstrings para gerar documentação a partir das docstrings dos módulos Python.

No arquivo `docs/mkdocs.yml`, o plugin está configurado com o handler Python e com o estilo de docstring Google.

Exemplo da configuração:

```yaml
plugins:
  - mkdocstrings:
      default_handler: python
      handlers:
        python:
          paths:
            - .
          options:
            docstring_style: google
            docstring_section_style: table
            show_source: true
            show_signature: true
            show_signature_annotations: true
            show_root_heading: true
            show_category_heading: true
            members_order: source
            separate_signature: true
            inherited_members: true
```

No documento Markdown, as diretivas do MkDocstrings permitem referenciar objetos Python.

Para a função de inicialização:

```markdown
::: guess.create_app
```

Para o módulo de rotas:

```markdown
::: guess.game_routes
```

Essas referências permitem apresentar assinaturas, docstrings e trechos de código diretamente na documentação gerada.

É importante manter os caminhos de importação compatíveis com a estrutura do projeto e com os caminhos definidos na configuração do MkDocstrings.

## 15. Documentação relacionada

| Documento | Descrição |
|---|---|
| [Backend](backend.md) | Arquitetura geral e organização do backend. |
| [Persistência e Repository](repository.md) | Implementações de persistência e armazenamento das partidas. |
| [Flask](../api/flask.md) | Conceitos, inicialização e configuração do framework Flask. |
| [API](../api/api.md) | Arquitetura e funcionamento da API. |
| [Endpoints](../api/endpoints.md) | Métodos HTTP, rotas, parâmetros e respostas. |
| [Testes do backend](../testes/backend.md) | Testes automatizados das funcionalidades do backend. |
| [Pytest](../testes/pytest.md) | Funcionamento e utilização do framework Pytest. |

## 16. Considerações finais

O pacote `guess` representa a camada responsável pela inicialização da aplicação, pela comunicação HTTP e pelas regras de domínio do jogo.

A função `create_app()` organiza a configuração do Flask, seleciona o mecanismo de persistência, registra a instrumentação e disponibiliza as rotas.

O módulo `game_routes.py` recebe as requisições para criação de partidas e avaliação de palpites, enquanto `discover.py` implementa a lógica de comparação das palavras.

A separação entre inicialização, rotas, regras de domínio e persistência facilita a manutenção do projeto, permite utilizar diferentes repositórios e simplifica os testes automatizados.

**Ponto de atenção técnico:** o tratamento atual de partidas inexistentes na rota `guess()` captura `KeyError`, mas não trata explicitamente o retorno `None` de um repositório. Além disso, como o tratamento de `KeyError` abrange outras operações da rota, erros relacionados ao conteúdo da requisição também podem ser interpretados como ausência de partida. Uma evolução recomendada é padronizar o contrato dos repositórios e separar a validação da requisição da recuperação dos dados da partida.