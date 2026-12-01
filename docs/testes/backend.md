# Testes do Backend com Pytest

## 1. Introdução

O backend do Guess Game é desenvolvido em Python utilizando o framework Flask. Ele recebe as requisições HTTP, executa as regras de negócio do jogo e interage com a camada de persistência para armazenar e recuperar as partidas.

Para verificar o funcionamento dessa parte da aplicação, o projeto utiliza o **Pytest**, um framework de testes automatizados para Python.

Os testes do backend estão localizados no diretório `tests/`, na raiz do projeto:

```text
guess_game-main/
├── guess/
│   ├── __init__.py
│   ├── game_routes.py
│   └── discover.py
│
├── repository/
│   ├── entities.py
│   ├── hash.py
│   ├── sqlite.py
│   ├── postgres.py
│   └── dynamodb.py
│
└── tests/
    └── test_app.py
```

O arquivo `tests/test_app.py` contém três funções de teste:

| Função | Finalidade |
|---|---|
| `test_create_game()` | Verifica se uma partida pode ser criada e se a API retorna um identificador de oito caracteres. |
| `test_guess()` | Verifica palpites corretos e incorretos e uma partida inexistente com o `HashRepository`. |
| `test_guess_missing_game_when_repository_returns_none()` | Verifica HTTP 404 quando o repositório retorna `None`, comportamento utilizado pelo `PostgresRepository`. |

Os três cenários de palpite correto, incorreto e ID inexistente no `HashRepository` permanecem agrupados em `test_guess()`. A terceira função isola o contrato alternativo de repositório que retorna `None` para um ID inexistente, como faz o PostgreSQL.

Este documento apresenta o funcionamento dos testes, a preparação do ambiente, as requisições realizadas e as verificações utilizadas.

## 2. O que é Pytest?

O Pytest é um framework utilizado para criar, organizar e executar testes automatizados em Python.

Ele permite escrever testes utilizando funções convencionais e instruções `assert` para verificar se o comportamento do programa corresponde ao resultado esperado.

Por padrão, o Pytest identifica arquivos com nomes como:

```text
test_*.py
*_test.py
```

E funções cujo nome começa com:

```python
def test_():
    ...
```

Por exemplo:

```python
def test_soma():
    resultado = 2 + 2

    assert resultado == 4
```

Nesse exemplo:

- `test_soma()` é uma função de teste.
- `resultado` recebe o valor calculado.
- `assert` verifica se o resultado corresponde ao valor esperado.
- Se a condição for verdadeira, o teste passa.
- Se a condição for falsa, o Pytest registra uma falha.

O Pytest também oferece recursos importantes:

- **Fixtures:** preparam e disponibilizam recursos para os testes.
- **Assertions:** verificam os resultados das operações.
- **Parametrização:** permite executar um mesmo teste com diferentes conjuntos de dados.
- **Test discovery:** identifica automaticamente os testes existentes.
- **Plugins:** adicionam funcionalidades, como medição da cobertura de código.

No Guess Game, o Pytest é utilizado para testar os endpoints do Flask por meio de um cliente de testes.

## 3. Dependências e ambiente de testes

As dependências de desenvolvimento estão declaradas em:

```text
requirements-dev.txt
```

Entre elas estão:

```text
pytest
pytest-cov
```

O pacote `pytest` fornece o framework de execução dos testes.

O pacote `pytest-cov` permite medir a cobertura de código, ou seja, identificar quais partes do código foram executadas durante os testes.

### 3.1. Instalação das dependências

Na raiz do projeto, execute:

```powershell
uv pip install -r requirements-dev.txt
```

Caso o ambiente virtual ainda não exista, ele pode ser criado com:

```powershell
uv venv
```

No Windows, a ativação pode ser feita com:

```powershell
.venv\Scripts\Activate.ps1
```

Depois da ativação, instale as dependências.

### 3.2. Verificar a instalação

Para verificar se o Pytest está disponível:

```powershell
pytest --version
```

Também é possível utilizar:

```powershell
uv run pytest --version
```

## 4. Organização dos testes

O arquivo `tests/test_app.py` contém a fixture `client` e três funções de teste.

A organização lógica é:

```text
tests/
└── test_app.py
    │
    ├── client()
    │   └── Prepara a aplicação Flask e o cliente de testes
    │
    ├── test_create_game()
    │   └── Testa a criação de uma partida
    │
    ├── test_guess()
    │   ├── Testa um palpite correto
    │   ├── Testa um palpite incorreto
    │   └── Testa uma partida inexistente no HashRepository
    │
    └── test_guess_missing_game_when_repository_returns_none()
        └── Testa uma partida inexistente quando retrieve() retorna None
```

O Pytest identifica três funções de teste. Os três cenários de palpite correto, incorreto e ID inexistente do `HashRepository` continuam agrupados na função `test_guess()`. A terceira função cobre o retorno `None` do repositório PostgreSQL.

## 5. Código de `tests/test_app.py`

O arquivo começa com a documentação do módulo e as importações:

```python
import pytest

from guess import create_app
```

Em seguida, define a fixture:

```python
@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

Depois, são definidas as três funções de teste:

```python
def test_create_game(client):
    response = client.post(
        '/create',
        json={'password': 'testpassword'}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert 'game_id' in data
    assert len(data['game_id']) == 8
```

E:

```python
def test_guess(client):
    # Cria uma partida para obter um identificador válido.
    create_response = client.post(
        '/create',
        json={'password': 'test'}
    )

    game_id = create_response.get_json()['game_id']

    # Testa o envio de um palpite correto.
    guess_response = client.post(
        f'/guess/{game_id}',
        json={'guess': 'test'}
    )

    assert guess_response.status_code == 200
    assert guess_response.get_json()['result'] == "Correct"

    # Testa o envio de um palpite incorreto.
    wrong_guess_response = client.post(
        f'/guess/{game_id}',
        json={'guess': 'wrong'}
    )

    assert wrong_guess_response.status_code == 200
    assert wrong_guess_response.get_json()['result'].startswith("Incorrect")

    # Testa a consulta de uma partida inexistente.
    wrong_game_id = client.post(
        '/guess/xxxxxx',
        json={'guess': 'test'}
    )

    assert wrong_game_id.status_code == 404
```

O código acima apresenta as duas primeiras funções. A terceira função verifica especificamente o comportamento de um repositório que retorna `None` quando não encontra uma partida:

```python
def test_guess_missing_game_when_repository_returns_none(client):
    # Simula o comportamento do PostgresRepository para um ID ausente.
    class RepositoryWithoutGame:
        def retrieve(self, game_id):
            return None

    # Substitui o repositório em memória da fixture.
    client.application.db = RepositoryWithoutGame()

    response = client.post(
        '/guess/NOEXIST99',
        json={'guess': 'CASA'}
    )

    # A API deve converter a ausência da partida em HTTP 404.
    assert response.status_code == 404
    assert response.get_json() == {'error': 'Game not found'}
```

A fixture é utilizada pelas três funções, evitando a repetição da configuração da aplicação.

## 6. Importação das dependências

### 6.1. `import pytest`

Importa o framework Pytest.

No arquivo, ele é utilizado principalmente para disponibilizar o decorador:

```python
@pytest.fixture
```

Esse decorador identifica uma função como uma fixture, permitindo que o Pytest a execute e disponibilize seus recursos aos testes.

### 6.2. `from guess import create_app`

Importa a função `create_app`, definida em:

```text
guess/__init__.py
```

Essa função implementa o padrão *Application Factory*, responsável por criar e configurar uma instância da aplicação Flask.

Em vez de depender de uma aplicação global previamente inicializada, o projeto pode criar instâncias com configurações diferentes.

Isso é especialmente útil para testes, pois permite inicializar a aplicação com configurações específicas sem alterar a configuração de produção.

## 7. Fixture `client`

A fixture é responsável por preparar a aplicação Flask e disponibilizar um cliente de testes para as funções que precisam executar requisições HTTP.

Código:

```python
@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

### 7.1. Decorador `@pytest.fixture`

```python
@pytest.fixture
```

Informa ao Pytest que a função seguinte é uma fixture.

Quando uma função de teste recebe um argumento chamado `client`, o Pytest procura uma fixture com esse nome e a executa antes do teste.

Por exemplo:

```python
def test_create_game(client):
    ...
```

O argumento `client` é fornecido automaticamente pelo Pytest.

Não é necessário chamar manualmente a função da fixture.

### 7.2. Inicialização da aplicação

```python
app = create_app({'TESTING': True})
```

Essa instrução cria uma instância da aplicação Flask com a configuração `TESTING=True`.

No arquivo `guess/__init__.py`, a aplicação atualiza suas configurações e verifica se está sendo executada em modo de teste.

A lógica relevante é:

```python
app.config.update(config or {})

if app.config.get('TESTING'):
    app.db = hash.HashRepository()
else:
    # Configuração do repositório de acordo com DB_TYPE
    ...
```

Como os testes passam `TESTING=True`, a aplicação utiliza o `HashRepository`.

Isso significa que os testes não precisam conectar a um banco de dados PostgreSQL, SQLite ou DynamoDB.

### 7.3. O que é `HashRepository`?

O `HashRepository` está implementado em:

```text
repository/hash.py
```

Ele é uma implementação de repositório que utiliza um dicionário Python para armazenar os dados das partidas em memória.

Sua implementação é:

```python
from .entities import Repository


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

O método `store()` armazena os dados de uma partida:

```python
def store(self, id, data: dict):
    self.data[id] = data
```

O método `retrieve()` recupera os dados utilizando o identificador:

```python
def retrieve(self, id: str):
    return self.data[id]
```

Se o identificador não existir no dicionário, o acesso gera uma exceção `KeyError`.

Essa característica é relevante para entender o teste de partida inexistente: a exceção gerada pela tentativa de recuperar uma partida que não existe é tratada pela rota do backend, que retorna HTTP 404.

### 7.4. Cliente de testes do Flask

```python
with app.test_client() as client:
    yield client
```

O método `app.test_client()` cria um cliente de testes disponibilizado pelo Flask.

Ele permite simular requisições HTTP diretamente contra a aplicação, sem iniciar um servidor web real.

Por exemplo:

```python
response = client.post(
    '/create',
    json={'password': 'testpassword'}
)
```

Essa instrução executa uma requisição POST na aplicação e retorna um objeto de resposta que pode ser utilizado nas asserções.

O cliente de testes é especialmente útil para testar endpoints sem precisar abrir o navegador ou executar `app.run()`.

### 7.5. Palavra-chave `yield`

```python
yield client
```

O `yield` disponibiliza o cliente para a função de teste.

Diferentemente de um simples `return`, ele permite que a execução da fixture seja retomada depois que o teste termina.

Nesse caso, o cliente permanece dentro do bloco `with` durante a execução do teste. Ao finalizar, o contexto é encerrado automaticamente.

Assim, a fixture prepara o recurso, disponibiliza-o ao teste e permite sua finalização adequada.

## 8. Teste de criação de partida: `test_create_game()`

O primeiro teste verifica se a API consegue criar uma partida e retornar um identificador válido.

Código:

```python
def test_create_game(client):
    response = client.post(
        '/create',
        json={'password': 'testpassword'}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert 'game_id' in data
    assert len(data['game_id']) == 8
```

### 8.1. Recebimento da fixture

```python
def test_create_game(client):
```

O argumento `client` recebe o cliente de testes preparado pela fixture.

Dessa forma, a função já começa com uma aplicação Flask inicializada e pronta para receber requisições.

### 8.2. Envio da requisição

```python
response = client.post(
    '/create',
    json={'password': 'testpassword'}
)
```

O método `post()` simula uma requisição HTTP POST para:

```text
POST /create
```

O parâmetro `json` envia os dados no corpo da requisição no formato JSON:

```json
{
    "password": "testpassword"
}
```

A rota correspondente está implementada em `guess/game_routes.py`.

Ela recebe a senha, codifica seu conteúdo em Base64, gera um identificador aleatório de oito caracteres e armazena os dados da partida no repositório.

O resultado esperado é uma resposta semelhante a:

```json
{
    "game_id": "aB12cD34"
}
```

O identificador é ilustrativo. A aplicação gera um valor aleatório a cada criação.

### 8.3. Verificação do status HTTP

```python
assert response.status_code == 200
```

Verifica se a requisição foi processada com sucesso.

O código HTTP 200 indica que o endpoint respondeu corretamente à solicitação.

Se a resposta apresentar outro código, a asserção falha e o Pytest registra o teste como reprovado.

### 8.4. Recuperação dos dados JSON

```python
data = response.get_json()
```

O método `get_json()` interpreta o corpo da resposta e disponibiliza os dados como um objeto Python.

Nesse caso, o resultado é um dicionário semelhante a:

```python
{
    'game_id': 'aB12cD34'
}
```

### 8.5. Verificação do identificador

```python
assert 'game_id' in data
```

Verifica se a resposta contém a propriedade `game_id`.

Em seguida:

```python
assert len(data['game_id']) == 8
```

Verifica se o identificador possui exatamente oito caracteres.

Portanto, o teste valida três aspectos:

1. A requisição retorna HTTP 200.
2. A resposta contém a propriedade `game_id`.
3. O identificador possui oito caracteres.

## 9. Teste de palpites: `test_guess()`

A função `test_guess()` verifica o comportamento do endpoint responsável por receber os palpites.

Diferentemente de `test_create_game()`, ela executa três cenários dentro de uma única função:

1. Palpite correto.
2. Palpite incorreto.
3. Partida inexistente.

Todos os cenários são executados sequencialmente.

### 9.1. Criação de uma partida para o teste

O primeiro trecho é:

```python
create_response = client.post(
    '/create',
    json={'password': 'test'}
)

game_id = create_response.get_json()['game_id']
```

Antes de testar os palpites, a função cria uma partida utilizando o endpoint `/create`.

A senha definida para essa partida é:

```text
test
```

A resposta da API contém o identificador da partida, que é recuperado com:

```python
game_id = create_response.get_json()['game_id']
```

Esse identificador será utilizado nas próximas requisições.

Essa etapa é importante porque os testes de palpite precisam de uma partida existente para verificar o comportamento do jogo.

### 9.2. Cenário 1: palpite correto

Código:

```python
guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'test'}
)

assert guess_response.status_code == 200
assert guess_response.get_json()['result'] == "Correct"
```

O teste envia uma requisição POST para:

```text
POST /guess/<game_id>
```

O identificador é inserido dinamicamente na URL por meio de uma f-string.

O corpo da requisição contém:

```json
{
    "guess": "test"
}
```

Como a senha da partida também é `test`, o palpite está correto.

A primeira asserção:

```python
assert guess_response.status_code == 200
```

verifica se a API retornou HTTP 200.

A segunda:

```python
assert guess_response.get_json()['result'] == "Correct"
```

verifica se o campo `result` da resposta contém exatamente a mensagem `Correct`.

Resultado esperado:

```json
{
    "result": "Correct"
}
```

Esse cenário confirma que o backend consegue reconhecer um palpite correto e retornar o resultado esperado.

### 9.3. Cenário 2: palpite incorreto

Código:

```python
wrong_guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'wrong'}
)

assert wrong_guess_response.status_code == 200
assert wrong_guess_response.get_json()['result'].startswith("Incorrect")
```

Nesse cenário, o teste utiliza a mesma partida criada anteriormente, mas envia um palpite diferente da senha original.

O corpo da requisição é:

```json
{
    "guess": "wrong"
}
```

Como a senha da partida é `test`, o palpite `wrong` não corresponde à senha armazenada.

A primeira asserção verifica se a API retornou HTTP 200:

```python
assert wrong_guess_response.status_code == 200
```

É importante observar que um palpite incorreto não representa necessariamente um erro HTTP.

A requisição foi recebida e processada corretamente. O resultado do jogo é que indica que a tentativa está incorreta.

A segunda asserção é:

```python
assert wrong_guess_response.get_json()['result'].startswith("Incorrect")
```

O método `startswith()` verifica se o conteúdo da resposta começa com a palavra `Incorrect`.

O teste utiliza essa abordagem porque a mensagem pode conter informações adicionais sobre o motivo do erro, como diferenças entre o tamanho do palpite e a senha.

O resultado esperado possui uma estrutura semelhante a:

```json
{
    "result": "Incorrect ..."
}
```

O conteúdo exato da mensagem depende da regra de comparação implementada no módulo `guess/discover.py`.

Esse cenário confirma que o backend identifica um palpite incorreto e retorna uma mensagem correspondente.

### 9.4. Cenário 3: partida inexistente

Código:

```python
wrong_game_id = client.post(
    '/guess/xxxxxx',
    json={'guess': 'test'}
)

assert wrong_game_id.status_code == 404
```

Nesse cenário, o teste envia um palpite para um identificador que não corresponde à partida criada anteriormente.

A requisição é:

```text
POST /guess/xxxxxx
```

Com o corpo:

```json
{
    "guess": "test"
}
```

O identificador `xxxxxx` é utilizado como valor de teste e não foi criado pelo endpoint `/create`.

Quando o backend tenta recuperar essa partida no `HashRepository`, o dicionário não encontra a chave e gera uma exceção `KeyError`.

A rota trata essa exceção e retorna uma resposta HTTP 404.

A asserção:

```python
assert wrong_game_id.status_code == 404
```

verifica se a API respondeu com o código esperado.

O HTTP 404 indica que o recurso solicitado não foi encontrado.

Esse cenário confirma que o backend trata a tentativa de acessar uma partida inexistente.

## 10. Entendendo a diferença entre os resultados

Os cenários de `test_guess()` ajudam a compreender a diferença entre o sucesso de uma requisição HTTP e o resultado da regra de negócio do jogo.

| Cenário | Resposta HTTP esperada | Resultado esperado |
|---|---:|---|
| Palpite correto | 200 | `Correct` |
| Palpite incorreto | 200 | Mensagem iniciada por `Incorrect` |
| Partida inexistente | 404 | Recurso não encontrado |

Um palpite incorreto retorna HTTP 200 porque a API conseguiu processar a requisição. A resposta informa que a tentativa não acertou a senha, mas isso não significa que houve uma falha na comunicação HTTP.

Já uma partida inexistente retorna HTTP 404 porque o recurso solicitado não foi encontrado.

Essa distinção é importante para compreender como o backend separa erros de negócio dos códigos de status HTTP.

## 11. Como executar os testes

Os testes podem ser executados a partir da raiz do projeto.

### 11.1. Executar todos os testes

```powershell
pytest
```

Ou:

```powershell
uv run pytest
```

O Pytest procura automaticamente os arquivos e as funções que seguem suas convenções de nomenclatura.

### 11.2. Executar somente o arquivo do backend

```powershell
pytest tests/test_app.py
```

Ou:

```powershell
uv run pytest tests/test_app.py
```

### 11.3. Executar somente um teste

Para executar o teste de criação de partida:

```powershell
pytest tests/test_app.py::test_create_game
```

Para executar o teste dos palpites:

```powershell
pytest tests/test_app.py::test_guess
```

É importante lembrar que executar `test_guess` executa os três cenários contidos nessa função, e não apenas um deles.

### 11.4. Exibir os detalhes da execução

```powershell
pytest -v
```

A opção `-v` (*verbose*) apresenta os nomes dos testes e seus respectivos resultados.

Para exibir também as instruções `print()` e outras saídas durante a execução:

```powershell
pytest -v -s
```

### 11.5. Medir a cobertura de código

Como o projeto possui `pytest-cov` nas dependências de desenvolvimento, é possível executar:

```powershell
pytest --cov=guess --cov=repository
```

Esse comando solicita ao plugin que calcule a cobertura dos módulos `guess` e `repository`.

Para gerar um relatório HTML:

```powershell
pytest --cov=guess --cov=repository --cov-report=html
```

O relatório é gerado no diretório:

```text
htmlcov/
```

A cobertura indica quais partes do código foram executadas, mas não garante, isoladamente, que todos os comportamentos estejam corretamente testados.

## 12. Limitações da estratégia atual

Os testes existentes verificam operações importantes do backend, mas ainda não cobrem todas as funcionalidades e situações possíveis.

A estrutura atual possui:

| Teste | Cenários cobertos |
|---|---|
| `test_create_game()` | Criação de partida, status HTTP e formato do identificador. |
| `test_guess()` | Palpite correto, palpite incorreto e ID inexistente no `HashRepository`. |
| `test_guess_missing_game_when_repository_returns_none()` | ID inexistente quando `retrieve()` retorna `None`, simulando o contrato do PostgreSQL. |

Algumas situações ainda não possuem testes específicos:

- Requisição de criação sem o campo `password`.
- Requisição de palpite sem o campo `guess`.
- Senha ou palpite com valores inválidos.
- Falhas inesperadas durante o processamento.
- Endpoint `/health`.
- Testes individuais das regras de comparação de `guess/discover.py`.
- Testes independentes dos repositórios SQLite, PostgreSQL e DynamoDB.
- Integração real com os bancos de dados externos. O terceiro teste simula o retorno `None` do PostgreSQL, mas não abre uma conexão real com o banco.

Além disso, os três cenários de `test_guess()` compartilham a mesma partida. Isso funciona para a implementação atual, mas significa que os cenários não são isolados em funções independentes.

Uma possível evolução seria separar os cenários em funções específicas, por exemplo:

```python
def test_guess_correct(client):
    ...


def test_guess_incorrect(client):
    ...


def test_guess_nonexistent_game(client):
    ...
```

Essa organização facilitaria identificar exatamente qual cenário falhou e permitiria preparar os dados de cada teste de maneira independente.

Outra evolução seria adicionar testes unitários para as regras de comparação de senhas, além de testes específicos para cada implementação de repositório.

## 13. Conclusão

O projeto utiliza Pytest para verificar o funcionamento dos principais endpoints do backend Flask.

A estratégia atual possui uma fixture chamada `client`, responsável por inicializar a aplicação em modo de teste e disponibilizar um cliente HTTP.

Como a configuração utiliza `TESTING=True`, os testes trabalham com o `HashRepository`, que mantém os dados em memória e evita a necessidade de conectar a bancos de dados externos.

O arquivo `tests/test_app.py` contém três funções de teste:

- `test_create_game()`: verifica a criação de uma partida e o identificador retornado.
- `test_guess()`: agrupa os cenários de palpite correto, palpite incorreto e partida inexistente no `HashRepository`.
- `test_guess_missing_game_when_repository_returns_none()`: verifica HTTP 404 quando o repositório retorna `None`, simulando o comportamento do PostgreSQL.

Essa estrutura oferece uma verificação inicial do funcionamento da API, podendo ser ampliada futuramente com testes unitários, testes de persistência, validações de entrada e cobertura de situações de erro.