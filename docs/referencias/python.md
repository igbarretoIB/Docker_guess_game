# Python

## 1. O que é Python?

Python é uma linguagem de programação de alto nível, interpretada, de propósito geral e conhecida por sua sintaxe simples e legível.

É utilizada em diferentes áreas do desenvolvimento de software, como:

- Desenvolvimento de aplicações web.
- Desenvolvimento de APIs.
- Automação de tarefas.
- Ciência de dados e análise de dados.
- Inteligência Artificial e Machine Learning.
- Computação científica.
- Integração com bancos de dados.
- Desenvolvimento de scripts e ferramentas.

No projeto Guess Game, Python é utilizado no backend para implementar a aplicação Flask, disponibilizar os endpoints HTTP, executar as regras do jogo e realizar a persistência dos dados.

## 2. Como funciona o Python?

Python é uma linguagem interpretada. O código-fonte é processado pelo interpretador Python, que executa as instruções do programa.

Os arquivos Python utilizam a extensão `.py`.

Exemplo:

```python
print("Hello, World!")
```

Para executar um arquivo Python pelo terminal:

```bash
python arquivo.py
```

No projeto Guess Game, o arquivo `run.py` funciona como ponto de entrada da aplicação:

```python
from guess import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
```

Nesse código:

- `from guess import create_app`: importa a função responsável por criar a aplicação Flask.
- `app = create_app()`: cria uma instância da aplicação.
- `if __name__ == '__main__'`: verifica se o arquivo está sendo executado diretamente.
- `app.run(debug=True)`: inicia o servidor de desenvolvimento Flask quando o arquivo é executado diretamente.

## 3. Sintaxe básica do Python

### 3.1. Comentários

Comentários são utilizados para explicar o código e não são executados pelo interpretador.

Comentário de uma linha:

```python
# Este é um comentário
print("Guess Game")
```

Comentários de múltiplas linhas podem ser escritos utilizando várias linhas iniciadas por `#` ou uma string delimitada por aspas triplas.

```python
# Primeira explicação.
# Segunda explicação.
# Terceira explicação.
```

No projeto, também são utilizadas docstrings para documentar módulos, classes e funções.

```python
def create_app(config=None):
    """Cria e configura uma instância da aplicação Flask."""
```

### 3.2. Indentação

Python utiliza a indentação para definir blocos de código.

Diferentemente de linguagens que utilizam chaves `{}`, Python identifica os blocos pela organização dos espaços.

```python
if True:
    print("Dentro do bloco")

print("Fora do bloco")
```

A convenção mais utilizada é empregar quatro espaços por nível de indentação.

### 3.3. Variáveis

Variáveis armazenam valores que podem ser utilizados durante a execução do programa.

```python
game_id = "aB12cD34"
password = "senha123"
attempts = 0
```

Python possui tipagem dinâmica: não é necessário declarar explicitamente o tipo da variável antes de utilizá-la.

```python
value = 10
value = "Guess Game"
```

O tipo pode ser consultado com `type()`:

```python
print(type(value))
```

### 3.4. Tipos de dados

Os principais tipos nativos utilizados em Python são:

| Tipo | Descrição | Exemplo |
|---|---|---|
| `str` | Texto | `"Guess Game"` |
| `int` | Número inteiro | `10` |
| `float` | Número decimal | `10.5` |
| `bool` | Valor lógico | `True` |
| `list` | Lista de elementos | `[1, 2, 3]` |
| `tuple` | Coleção imutável | `(1, 2, 3)` |
| `dict` | Estrutura de chave e valor | `{"password": "abc"}` |
| `set` | Conjunto de elementos únicos | `{1, 2, 3}` |
| `NoneType` | Ausência de valor | `None` |

Exemplo utilizando um dicionário semelhante ao utilizado na criação de uma partida:

```python
data = {
    "password": "c2VuaGE=",
    "attempts": []
}
```

Nesse exemplo:

- `data` é um dicionário (`dict`).
- `"password"` é uma chave do dicionário.
- `"c2VuaGE="` é o valor associado à chave.
- `"attempts"` é outra chave.
- `[]` representa uma lista vazia.

### 3.5. Conversão de tipos

Python permite converter valores entre diferentes tipos.

```python
number = "10"

integer_number = int(number)
decimal_number = float(number)
text_number = str(integer_number)
```

Conversões também são utilizadas no projeto para transformar senhas entre texto e bytes durante a codificação Base64.

```python
password = "senha123"

encoded_password = base64.b64encode(
    password.encode('utf-8')
).decode()
```

Nesse processo:

1. `password.encode('utf-8')` transforma a string em bytes.
2. `base64.b64encode()` codifica os bytes em Base64.
3. `.decode()` transforma o resultado em string.

Base64 é uma codificação, não um mecanismo de criptografia ou proteção de senhas.

## 4. Operadores

### 4.1. Operadores aritméticos

| Operador | Operação | Exemplo |
|---|---|---|
| `+` | Adição | `10 + 5` |
| `-` | Subtração | `10 - 5` |
| `*` | Multiplicação | `10 * 5` |
| `/` | Divisão | `10 / 5` |
| `//` | Divisão inteira | `10 // 3` |
| `%` | Resto da divisão | `10 % 3` |
| `**` | Potenciação | `2 ** 3` |

### 4.2. Operadores de comparação

| Operador | Significado |
|---|---|
| `==` | Igual |
| `!=` | Diferente |
| `>` | Maior |
| `<` | Menor |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

Exemplo:

```python
if len(guess) == len(word):
    print("Tamanho válido")
```

Esse tipo de comparação é utilizado na classe `Guess`, que verifica se o palpite possui o mesmo tamanho da palavra secreta.

### 4.3. Operadores lógicos

| Operador | Significado |
|---|---|
| `and` | E |
| `or` | OU |
| `not` | Negação |

Exemplo:

```python
if len(guess) == len(word) and guess == word:
    print("Palavra correta")
```

### 4.4. Operadores de atribuição

```python
attempts = 0

attempts += 1
attempts -= 1
attempts *= 2
```

Os operadores compostos permitem atualizar uma variável utilizando seu próprio valor.

## 5. Estruturas condicionais

As estruturas condicionais permitem executar diferentes instruções dependendo de uma condição.

### 5.1. if

Executa um bloco quando uma condição é verdadeira.

```python
if password == guess:
    print("Correct")
```

### 5.2. if e else

Permite definir um comportamento alternativo.

```python
if password == guess:
    print("Correct")
else:
    print("Incorrect")
```

### 5.3. if, elif e else

Permite verificar múltiplas condições.

```python
if len(guess) < len(password):
    print("Guess is too short")

elif len(guess) > len(password):
    print("Guess is too long")

else:
    print("Valid guess length")
```

Essa lógica representa a validação de tamanho implementada em `guess/discover.py`.

## 6. Estruturas de repetição

### 6.1. for

O `for` percorre os elementos de uma sequência ou coleção.

```python
letters = ["A", "B", "C"]

for letter in letters:
    print(letter)
```

No projeto, a classe `Guess` utiliza estruturas `for` para percorrer as letras da palavra secreta e do palpite.

```python
for i in range(len(target)):
    if guess[i] == target[i]:
        correct_positions += 1
```

Nesse exemplo:

- `range()` gera uma sequência de índices.
- `len(target)` retorna o tamanho da palavra.
- `target[i]` acessa o caractere na posição `i`.
- `correct_positions += 1` incrementa o contador.

### 6.2. while

O `while` executa um bloco enquanto uma condição permanecer verdadeira.

```python
attempts = 0

while attempts < 3:
    print("Tentativa:", attempts)
    attempts += 1
```

### 6.3. break e continue

`break` interrompe o laço.

```python
for number in range(10):
    if number == 5:
        break
```

`continue` pula para a próxima iteração.

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

## 7. Strings

Strings representam sequências de caracteres.

```python
name = "Guess Game"
```

### 7.1. Operações com strings

```python
word = "Python"

print(len(word))
print(word.upper())
print(word.lower())
print(word[0])
print(word[1:4])
```

Resultados:

- `len(word)`: retorna a quantidade de caracteres.
- `upper()`: transforma os caracteres em maiúsculas.
- `lower()`: transforma os caracteres em minúsculas.
- `word[0]`: acessa o primeiro caractere.
- `word[1:4]`: obtém uma parte da string.

### 7.2. f-strings

As f-strings permitem inserir variáveis e expressões diretamente em textos.

```python
game_id = "aB12cD34"

message = f"Game ID: {game_id}"
```

O projeto utiliza esse recurso na montagem das mensagens de retorno:

```python
return jsonify({'result': 'Correct'})
```

E na construção de mensagens de tentativas incorretas em `guess/discover.py`:

```python
f"Incorrect, but you gessed "
f"{correct} {plural('letter', correct)} in correct "
```

## 8. Listas, tuplas e dicionários

### 8.1. Listas

Listas armazenam coleções ordenadas e mutáveis.

```python
attempts = []

attempts.append("ABC")
attempts.append("DEF")

print(attempts)
```

Principais operações:

| Método | Finalidade |
|---|---|
| `append()` | Adiciona um elemento |
| `remove()` | Remove um elemento |
| `pop()` | Remove e retorna um elemento |
| `sort()` | Ordena a lista |
| `len()` | Retorna a quantidade de elementos |

No projeto, listas são utilizadas na comparação de caracteres:

```python
target_letter_counted = [False] * len(target)
```

Essa lista registra quais posições da palavra secreta já foram contabilizadas durante a comparação.

### 8.2. Tuplas

Tuplas armazenam coleções ordenadas que não podem ser modificadas após sua criação.

```python
coordinates = (10, 20)
```

### 8.3. Dicionários

Dicionários armazenam informações no formato chave e valor.

```python
game = {
    "password": "senha_codificada",
    "attempts": []
}
```

Acessando valores:

```python
password = game["password"]
attempts = game["attempts"]
```

Adicionando ou modificando valores:

```python
game["attempts"] = 1
game["status"] = "active"
```

No projeto, os dicionários são utilizados para transportar informações das partidas entre as rotas e os repositórios.

## 9. Funções

Funções agrupam instruções que podem ser executadas sempre que necessário.

### 9.1. Definição de funções

Utiliza-se a palavra-chave `def`.

```python
def calculate_total(value, quantity):
    return value * quantity
```

Chamando a função:

```python
result = calculate_total(10, 5)
```

### 9.2. Parâmetros e argumentos

Parâmetros são as variáveis declaradas na definição da função.

Argumentos são os valores enviados durante sua chamada.

```python
def create_game(password):
    return password

create_game("senha123")
```

### 9.3. Parâmetros com valores padrão

```python
def create_app(config=None):
    pass
```

Nesse caso, `config` possui valor padrão `None`, permitindo chamar a função sem fornecer uma configuração.

Essa declaração é utilizada no projeto para permitir a criação da aplicação Flask com ou sem configurações adicionais.

### 9.4. Retorno de funções

A palavra-chave `return` devolve um resultado para quem chamou a função.

```python
def multiply(a, b):
    return a * b
```

Uma função sem `return` explícito retorna `None`.

### 9.5. Anotações de tipo

Python permite indicar o tipo esperado de parâmetros e valores de retorno.

```python
def retrieve(self, id: str):
    return self.data[id]
```

A anotação `id: str` indica que o identificador esperado é uma string.

As anotações ajudam na documentação e na análise estática, mas não realizam automaticamente a validação dos tipos durante a execução.

## 10. Programação orientada a objetos

Python oferece suporte à programação orientada a objetos (POO).

Os principais conceitos são:

- Classes.
- Objetos.
- Atributos.
- Métodos.
- Herança.
- Encapsulamento.
- Polimorfismo.

### 10.1. Classes e objetos

Uma classe define uma estrutura e um comportamento.

```python
class Game:
    def __init__(self, password):
        self.password = password

    def check_password(self, guess):
        return self.password == guess
```

Criando um objeto:

```python
game = Game("python")

print(game.check_password("python"))
```

### 10.2. Construtor __init__

O método `__init__` é executado quando um objeto é criado.

```python
class HashRepository:
    def __init__(self):
        self.data = {}
```

No projeto, o construtor inicializa o dicionário responsável por armazenar as partidas em memória.

### 10.3. self

`self` representa a instância atual da classe.

```python
self.data = {}
```

Permite acessar atributos e métodos associados ao objeto.

### 10.4. Herança

Herança permite que uma classe utilize características de outra classe.

No projeto, as implementações de persistência herdam de `Repository`.

```python
class HashRepository(Repository):
    def __init__(self):
        self.data = {}
```

A classe `HashRepository` implementa os métodos definidos pela interface abstrata `Repository`.

### 10.5. Métodos

Métodos são funções declaradas dentro de classes.

Exemplo do projeto:

```python
def store(self, id, data):
    self.data[id] = data
```

O método `store()` associa um identificador aos dados de uma partida.

## 11. Exceções e tratamento de erros

Exceções representam situações que interrompem o fluxo normal de execução.

Python permite tratar exceções utilizando `try`, `except` e `finally`.

### 11.1. try e except

```python
try:
    result = 10 / 0

except ZeroDivisionError:
    print("Não é possível dividir por zero")
```

### 11.2. finally

O bloco `finally` é executado independentemente de ocorrer ou não uma exceção.

```python
try:
    print("Executando operação")

finally:
    print("Finalizando operação")
```

### 11.3. raise

A instrução `raise` permite lançar uma exceção manualmente.

No projeto, `WrongAttempt` é uma exceção personalizada:

```python
class WrongAttempt(Exception):
    pass
```

Ela é utilizada pela classe `Guess` para representar um palpite incorreto.

```python
if len(guess) < len(self.word):
    raise WrongAttempt("Incorrect. Guess is too short")
```

A rota captura essa exceção:

```python
try:
    guess.attempt(myguess)

except WrongAttempt as e:
    return jsonify({'result': str(e)})
```

Dessa maneira, uma tentativa incorreta é transformada em uma resposta JSON da API.

## 12. Módulos e pacotes

### 12.1. Módulos

Um módulo é um arquivo Python que contém código reutilizável.

Exemplos no projeto:

- `run.py`
- `guess/discover.py`
- `guess/game_routes.py`
- `repository/entities.py`
- `repository/postgres.py`

### 12.2. Pacotes

Um pacote organiza módulos em diretórios.

No projeto, `guess/` e `repository/` organizam os componentes do backend e da persistência.

### 12.3. import

Importa um módulo ou biblioteca.

```python
import random
```

### 12.4. from import

Importa um elemento específico de um módulo.

```python
from flask import Flask, jsonify
```

### 12.5. Importações relativas

São utilizadas para importar componentes dentro do mesmo pacote.

```python
from .entities import Repository
```

O ponto indica que a importação parte do pacote atual.

## 13. Decoradores

Decoradores permitem modificar ou complementar o comportamento de funções e métodos.

São identificados pelo símbolo `@`.

O Flask utiliza decoradores para associar funções a rotas HTTP.

Exemplo real do projeto:

```python
@game_bp.route('/create', methods=['POST'])
def create_game():
    ...
```

Nesse caso:

- `game_bp` é um Blueprint do Flask.
- `route()` registra a rota.
- `/create` é o caminho HTTP.
- `methods=['POST']` define o método HTTP permitido.
- `create_game()` é a função executada quando a rota é chamada.

Outro exemplo:

```python
@abc.abstractmethod
def store(self, id, data):
    pass
```

Esse decorador indica que o método deve ser implementado pelas classes concretas que herdam de `Repository`.

## 14. Gerenciamento de caminhos e arquivos

Python disponibiliza bibliotecas para trabalhar com arquivos e diretórios.

Uma delas é `pathlib`.

No projeto:

```python
import pathlib

path = "{}/db/database.db".format(
    pathlib.Path(__file__).parent.parent.absolute()
)
```

Nesse exemplo:

- `__file__` representa o caminho do arquivo Python atual.
- `Path()` cria um objeto para manipulação de caminhos.
- `parent` acessa o diretório pai.
- `absolute()` retorna o caminho absoluto.
- `format()` insere o caminho na string.

O resultado é utilizado como caminho padrão do banco SQLite.

## 15. Bibliotecas e dependências

Python possui uma biblioteca padrão com recursos nativos e permite instalar bibliotecas externas.

No projeto, as principais dependências externas são:

| Biblioteca | Utilização |
|---|---|
| Flask | Aplicação web e API HTTP |
| Flask-CORS | Configuração de Cross-Origin Resource Sharing |
| boto3 | Integração com serviços AWS, incluindo DynamoDB |
| psycopg2-binary | Conexão com PostgreSQL |
| OpenTelemetry | Instrumentação e observabilidade da aplicação |

Também são utilizados módulos da biblioteca padrão:

| Módulo | Utilização |
|---|---|
| `pathlib` | Manipulação de caminhos |
| `hashlib` | Cálculo de hashes |
| `base64` | Codificação e decodificação Base64 |
| `random` | Geração de valores aleatórios |
| `string` | Conjuntos de caracteres |
| `sqlite3` | Integração com SQLite |
| `abc` | Classes e métodos abstratos |

As dependências externas estão declaradas no arquivo `requirements.txt`.

Para instalá-las:

```bash
pip install -r requirements.txt
```

## 16. Variáveis de ambiente

Variáveis de ambiente permitem configurar uma aplicação sem precisar alterar seu código-fonte.

No projeto, o Flask carrega variáveis com prefixo `FLASK_`:

```python
app.config.from_prefixed_env()
```

Exemplo:

```text
FLASK_DB_TYPE=postgres
FLASK_DB_NAME=guessgame
FLASK_DB_USER=guessuser
FLASK_DB_PASSWORD=guesspassword
FLASK_DB_HOST=database
```

O Flask remove o prefixo `FLASK_` e disponibiliza os valores em `app.config`.

Exemplo:

```python
db_type = app.config.get('DB_TYPE', 'dynamodb')
```

Assim, a aplicação consegue selecionar o mecanismo de persistência conforme a configuração.

## 17. Python no projeto Guess Game

O Python é responsável por toda a camada de backend.

A organização principal é:

```text
Kubernetes_guess_game/
│
├── run.py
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
└── requirements.txt
```

### 17.1. Inicialização da aplicação

O arquivo `run.py` importa `create_app()` e cria a instância Flask.

### 17.2. Regras de negócio

O arquivo `guess/discover.py` implementa a classe `Guess`, responsável por comparar o palpite com a palavra secreta.

### 17.3. API HTTP

O arquivo `guess/game_routes.py` implementa as rotas:

- `POST /create`
- `POST /guess/<game_id>`

### 17.4. Persistência

O diretório `repository/` implementa os mecanismos de armazenamento:

- HashRepository.
- SQLiteRepository.
- PostgresRepository.
- DynamoDBRepository.

### 17.5. Testes

O arquivo `tests/test_app.py` utiliza Pytest e o cliente de testes do Flask para verificar a criação de partidas e a avaliação de palpites.

## 18. Boas práticas de desenvolvimento Python

Algumas práticas recomendadas:

1. Utilize nomes de variáveis e funções que representem claramente suas responsabilidades.
2. Mantenha funções pequenas e com responsabilidades bem definidas.
3. Organize o código em módulos e pacotes.
4. Utilize exceções específicas para tratar erros.
5. Documente módulos, classes e funções com docstrings.
6. Evite repetir código desnecessariamente.
7. Utilize ambientes virtuais para isolar dependências.
8. Mantenha as dependências declaradas em `requirements.txt`.
9. Utilize testes automatizados para verificar comportamentos.
10. Evite armazenar senhas em texto puro ou utilizar Base64 como mecanismo de proteção.

## 19. Resumo

Python é a linguagem responsável pelo backend do Guess Game.

Por meio dela, o projeto implementa:

- Inicialização da aplicação Flask.
- Criação e gerenciamento das partidas.
- Validação dos palpites.
- Comunicação com o frontend por meio de endpoints HTTP.
- Integração com diferentes mecanismos de persistência.
- Instrumentação da aplicação.
- Testes automatizados.

Compreender os conceitos de Python é fundamental para entender os arquivos do backend e acompanhar a implementação da aplicação.