# Pytest — Framework de Testes Automatizados para Python

## 1. Introdução

O **Pytest** é um framework de testes automatizados para Python utilizado para criar, organizar, executar e analisar testes de software.

Ele permite verificar se funções, classes, módulos, APIs e aplicações apresentam os comportamentos esperados.

Com o Pytest, é possível executar testes automaticamente, comparar resultados, identificar falhas, preparar ambientes isolados, simular dependências e gerar relatórios sobre a execução.

Além dos recursos próprios do framework, o Pytest possui um ecossistema de plugins que amplia suas funcionalidades. Um dos mais utilizados é o `pytest-cov`, responsável por integrar a análise de cobertura de código à execução dos testes.

No projeto **Guess Game**, o Pytest é utilizado para testar o backend desenvolvido com Flask.

O arquivo principal de testes do backend é:

```text
Kubernetes_guess_game/
└── tests/
    └── test_app.py
```

Nesse arquivo são verificadas operações como:

- Criação de partidas.
- Retorno de identificadores.
- Processamento de tentativas corretas.
- Processamento de tentativas incorretas.
- Tratamento de partidas inexistentes.

O projeto também possui o pacote `pytest-cov` nas dependências de desenvolvimento, permitindo medir a cobertura do código executado durante os testes.

## 2. Para que serve o Pytest?

O Pytest pode ser utilizado em diferentes etapas do desenvolvimento de software.

Suas principais finalidades são:

1. **Testes unitários:** verificar funções e métodos individualmente.
2. **Testes de integração:** verificar a comunicação entre diferentes componentes.
3. **Testes de APIs:** realizar requisições HTTP e validar respostas.
4. **Testes funcionais:** verificar se funcionalidades apresentam os resultados esperados.
5. **Testes de regressão:** identificar se alterações no código introduziram problemas.
6. **Testes parametrizados:** executar o mesmo teste com diferentes entradas.
7. **Cobertura de código:** identificar quais partes da aplicação foram executadas durante os testes.
8. **Geração de relatórios:** apresentar resultados de execução e cobertura em diferentes formatos.

O Pytest não se limita a testar pequenas funções. Ele também pode ser utilizado para testar aplicações completas, desde que o ambiente e as dependências necessárias sejam preparados corretamente.

## 3. Instalação do Pytest

O Pytest é distribuído como um pacote Python e pode ser instalado utilizando `pip` ou gerenciadores como `uv`.

### 3.1. Instalação com pip

```bash
pip install pytest
```

### 3.2. Instalação com uv

```bash
uv add --dev pytest
```

O parâmetro `--dev` indica que o pacote é uma dependência de desenvolvimento, não necessariamente uma dependência necessária para executar a aplicação em produção.

### 3.3. Instalação do pytest-cov

Para utilizar os recursos de cobertura:

```bash
pip install pytest-cov
```

Ou:

```bash
uv add --dev pytest-cov
```

O `pytest-cov` é um plugin que integra o mecanismo de cobertura do Coverage.py ao Pytest.

Ele permite medir quais linhas e ramificações do código foram executadas durante os testes e gerar relatórios no terminal, HTML, XML, JSON e outros formatos.

### 3.4. Verificar as versões instaladas

Para verificar a versão do Pytest:

```bash
pytest --version
```

Para verificar a versão do pytest-cov:

```bash
pip show pytest-cov
```

Também é possível consultar os pacotes instalados:

```bash
pip list
```

Utilizando `uv`:

```bash
uv run pytest --version
uv run python -m pip show pytest-cov
```

## 4. Como funciona o Pytest?

O funcionamento do Pytest pode ser dividido em algumas etapas:

1. Descoberta dos arquivos de teste.
2. Identificação das funções e classes de teste.
3. Preparação dos recursos necessários.
4. Execução dos testes.
5. Avaliação das asserções.
6. Apresentação dos resultados.

O fluxo pode ser representado assim:

```mermaid
flowchart TD
    A["Executar pytest"] --> B["Descobrir arquivos de teste"]
    B --> C["Identificar funções test_*"]
    C --> D["Preparar fixtures"]
    D --> E["Executar os testes"]
    E --> F["Avaliar asserções"]
    F --> G{"Resultado"}
    G -->|Condições verdadeiras| H["PASSED"]
    G -->|Asserção falsa| I["FAILED"]
    G -->|Erro de execução| J["ERROR"]
    H --> K["Gerar resumo"]
    I --> K
    J --> K
```

### 4.1. Descoberta automática dos testes

O Pytest utiliza convenções de nomenclatura para localizar arquivos e funções de teste.

Por padrão, procura arquivos com nomes como:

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

- `test_soma()` é identificada como uma função de teste.
- `resultado` armazena o valor calculado.
- `assert` verifica se o resultado corresponde ao esperado.

O Pytest consegue identificar e executar essa função automaticamente.

### 4.2. Execução das asserções

Uma asserção é uma verificação utilizada para confirmar se determinada condição é verdadeira.

O Pytest utiliza a instrução nativa `assert` do Python.

Exemplo:

```python
def test_soma():
    resultado = 10 + 5

    assert resultado == 15
```

Se o resultado for 15, o teste passa.

Se o resultado for diferente, o teste falha.

Outros exemplos:

```python
def test_comparacoes():
    assert 10 > 5

    assert 10 == 10

    assert 10 != 5

    assert "Guess Game" in "Projeto Guess Game"

    assert isinstance(10, int)
```

As asserções podem verificar:

| Operador | Finalidade |
|---|---|
| `==` | Igualdade |
| `!=` | Diferença |
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |
| `in` | Verifica se um elemento está presente |
| `is` | Verifica identidade de objetos |
| `isinstance()` | Verifica o tipo de um objeto |

Uma característica importante do Pytest é que ele apresenta informações detalhadas quando uma asserção falha, facilitando a identificação do valor esperado e do valor recebido.

## 5. Criando os primeiros testes

Considere a seguinte estrutura:

```text
projeto/
│
├── calculadora.py
│
└── tests/
    └── test_calculadora.py
```

O arquivo `calculadora.py` contém:

```python
def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    if b == 0:
        raise ValueError("Não é possível dividir por zero")

    return a / b
```

O arquivo `tests/test_calculadora.py` contém:

```python
import pytest

from calculadora import (
    somar,
    subtrair,
    multiplicar,
    dividir
)


def test_somar():
    assert somar(2, 3) == 5


def test_subtrair():
    assert subtrair(5, 2) == 3


def test_multiplicar():
    assert multiplicar(4, 3) == 12


def test_dividir():
    assert dividir(10, 2) == 5


def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)
```

Esse exemplo demonstra diferentes formas de verificar o comportamento de funções.

### 5.1. Testando valores esperados

```python
def test_somar():
    assert somar(2, 3) == 5
```

Verifica se a função `somar()` retorna o resultado esperado.

### 5.2. Testando exceções

```python
def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)
```

O recurso `pytest.raises()` permite verificar se determinada operação gera uma exceção.

Nesse exemplo, o teste passa quando a função `dividir()` lança uma exceção `ValueError`.

Se nenhuma exceção for lançada, o teste falha.

Também é possível verificar a mensagem:

```python
def test_dividir_por_zero():
    with pytest.raises(
        ValueError,
        match="Não é possível dividir por zero"
    ):
        dividir(10, 0)
```

O parâmetro `match` permite verificar se a mensagem da exceção corresponde ao padrão informado.

## 6. Fixtures

As fixtures são um dos recursos mais importantes do Pytest.

Elas permitem preparar objetos, dados e ambientes necessários para a execução dos testes.

Uma fixture pode:

- Criar objetos.
- Preparar dados.
- Inicializar aplicações.
- Disponibilizar clientes HTTP.
- Abrir conexões.
- Preparar bancos de dados temporários.
- Executar procedimentos de limpeza após os testes.

Uma fixture é declarada utilizando o decorador:

```python
@pytest.fixture
```

### 6.1. Exemplo básico

```python
import pytest


@pytest.fixture
def numeros():
    return [10, 20, 30]


def test_soma(numeros):
    resultado = sum(numeros)

    assert resultado == 60
```

O funcionamento é:

1. O Pytest identifica a fixture `numeros`.
2. Executa a função antes do teste.
3. Obtém a lista retornada.
4. Disponibiliza essa lista no argumento `numeros`.
5. Executa a função de teste.

A fixture evita que cada teste precise construir manualmente os mesmos dados.

### 6.2. Fixture com yield

Uma fixture também pode utilizar `yield` para disponibilizar um recurso e executar procedimentos de finalização.

```python
import pytest


@pytest.fixture
def recurso():
    print("Preparando recurso")

    objeto = {"status": "ativo"}

    yield objeto

    print("Finalizando recurso")


def test_recurso(recurso):
    assert recurso["status"] == "ativo"
```

A execução ocorre em três etapas:

1. O código anterior ao `yield` prepara o recurso.
2. O objeto disponibilizado pelo `yield` é utilizado pelo teste.
3. O código posterior ao `yield` é executado quando o teste termina.

Esse mecanismo é útil para fechar conexões, liberar recursos e remover dados temporários.

### 6.3. Escopo das fixtures

O parâmetro `scope` determina durante quanto tempo uma fixture será reutilizada.

| Escopo | Comportamento |
|---|---|
| `function` | Uma instância para cada função de teste |
| `class` | Uma instância para cada classe de testes |
| `module` | Uma instância para cada módulo Python |
| `package` | Uma instância para cada pacote de testes |
| `session` | Uma instância durante toda a sessão de testes |

Exemplo:

```python
@pytest.fixture(scope="session")
def configuracao():
    return {
        "ambiente": "teste"
    }
```

Nesse caso, a fixture é compartilhada durante a sessão de execução.

O escopo deve ser escolhido considerando o isolamento necessário. Compartilhar recursos pode melhorar o desempenho, mas também pode permitir que um teste altere dados utilizados por outro.

### 6.4. Fixtures no Guess Game

No arquivo `tests/test_app.py`, o projeto utiliza:

```python
@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

Essa fixture prepara a aplicação Flask e disponibiliza um cliente HTTP.

Os testes utilizam esse recurso por meio do argumento `client`:

```python
def test_create_game(client):
    response = client.post(
        '/create',
        json={'password': 'testpassword'}
    )

    assert response.status_code == 200
```

O Pytest executa automaticamente a fixture antes do teste.

O uso de `app.test_client()` permite simular requisições HTTP diretamente na aplicação, sem iniciar um servidor web real.

No Guess Game, a configuração `TESTING=True` também faz com que a aplicação utilize `HashRepository`, mantendo os dados das partidas em memória durante esses testes.

A documentação específica desse código está em `backend.md`.

## 7. Parametrização de testes

A parametrização permite executar uma mesma função de teste com diferentes conjuntos de dados.

Esse recurso evita a criação de várias funções que verificam essencialmente o mesmo comportamento.

O decorador utilizado é:

```python
@pytest.mark.parametrize()
```

### 7.1. Exemplo básico

```python
import pytest


@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (2, 3, 5),
        (10, 5, 15),
        (7, 8, 15),
        (100, 200, 300)
    ]
)
def test_somar(a, b, esperado):
    assert a + b == esperado
```

Nesse exemplo, o Pytest executa a função quatro vezes.

Cada execução recebe um conjunto diferente de valores.

| Execução | `a` | `b` | Resultado esperado |
|---|---:|---:|---:|
| 1 | 2 | 3 | 5 |
| 2 | 10 | 5 | 15 |
| 3 | 7 | 8 | 15 |
| 4 | 100 | 200 | 300 |

Isso permite verificar vários cenários sem duplicar a estrutura do teste.

### 7.2. Parametrizando cenários do Guess Game

Um exemplo didático de parametrização para a lógica de adivinhação seria:

```python
import pytest


@pytest.mark.parametrize(
    "senha, tentativa, resultado",
    [
        ("teste", "teste", True),
        ("python", "python", True),
        ("senha", "errada", False),
        ("guess", "game", False)
    ]
)
def test_comparacao(senha, tentativa, resultado):
    assert (senha == tentativa) == resultado
```

Esse exemplo verifica diferentes comparações de strings.

Ele ilustra a parametrização, mas não substitui os testes reais da classe `Guess` nem faz parte do `tests/test_app.py` atual.

### 7.3. Identificando os cenários

Também é possível atribuir nomes aos conjuntos de dados:

```python
@pytest.mark.parametrize(
    "a, b, esperado",
    [
        pytest.param(2, 3, 5, id="valores-positivos"),
        pytest.param(-2, -3, -5, id="valores-negativos"),
        pytest.param(0, 10, 10, id="com-zero")
    ]
)
def test_somar(a, b, esperado):
    assert a + b == esperado
```

Os identificadores tornam a saída dos testes mais fácil de interpretar.

## 8. Marks e controle dos testes

O Pytest utiliza *marks* para adicionar metadados aos testes e controlar sua execução.

Os marks são aplicados por meio de:

```python
@pytest.mark
```

### 8.1. Mark skip

O `skip` permite ignorar um teste.

```python
import pytest


@pytest.mark.skip(reason="Funcionalidade ainda não implementada")
def test_nova_funcionalidade():
    assert True
```

O teste será identificado, mas não será executado.

### 8.2. Mark skipif

O `skipif` permite ignorar um teste quando determinada condição é verdadeira.

```python
import pytest
import sys


@pytest.mark.skipif(
    sys.platform == "win32",
    reason="Teste não disponível no Windows"
)
def test_recurso_linux():
    assert True
```

### 8.3. Mark xfail

O `xfail` indica que determinado teste é conhecido por falhar nas condições atuais.

```python
import pytest


@pytest.mark.xfail(
    reason="Comportamento ainda não corrigido"
)
def test_funcionalidade_com_problema():
    assert 2 + 2 == 5
```

O resultado é apresentado como `XFAIL`, indicando que a falha era esperada.

Se o teste passar inesperadamente, o Pytest poderá apresentar `XPASS`.

### 8.4. Marks personalizados

É possível criar classificações próprias para organizar os testes.

```python
import pytest


@pytest.mark.integration
def test_integracao_api():
    assert True


@pytest.mark.slow
def test_processamento_demorado():
    assert True
```

Para evitar avisos de marks desconhecidos, recomenda-se registrá-los na configuração do projeto.

Exemplo em `pytest.ini`:

```ini
[pytest]
markers =
    integration: testes de integração
    slow: testes de execução demorada
```

Para executar apenas os testes de integração:

```bash
pytest -m integration
```

Para executar os testes que não estão marcados como lentos:

```bash
pytest -m "not slow"
```

## 9. Principais funcionalidades do Pytest

Além das fixtures, parametrização e marks, o Pytest oferece vários recursos úteis.

### 9.1. tmp_path

A fixture `tmp_path` fornece um diretório temporário exclusivo para cada teste.

É útil para testar operações com arquivos sem modificar os arquivos reais do projeto.

```python
def test_criar_arquivo(tmp_path):
    arquivo = tmp_path / "dados.txt"

    arquivo.write_text(
        "Guess Game",
        encoding="utf-8"
    )

    assert arquivo.exists()

    conteudo = arquivo.read_text(
        encoding="utf-8"
    )

    assert conteudo == "Guess Game"
```

O diretório temporário é administrado pelo Pytest.

### 9.2. monkeypatch

A fixture `monkeypatch` permite substituir temporariamente atributos, funções, variáveis de ambiente e outros recursos durante um teste.

Exemplo:

```python
import os


def test_variavel_ambiente(monkeypatch):
    monkeypatch.setenv(
        "APP_ENV",
        "testing"
    )

    assert os.getenv("APP_ENV") == "testing"
```

A alteração é revertida automaticamente ao final do teste.

Esse recurso é útil quando a aplicação depende de variáveis de ambiente.

### 9.3. capsys

A fixture `capsys` captura as saídas produzidas por `print()` e outras operações de saída padrão.

```python
def test_saida_terminal(capsys):
    print("Teste executado")

    captured = capsys.readouterr()

    assert captured.out == "Teste executado\n"
```

Ela permite verificar mensagens exibidas durante a execução.

### 9.4. caplog

A fixture `caplog` permite verificar mensagens geradas pelo sistema de logging do Python.

```python
import logging


def test_log(caplog):
    with caplog.at_level(logging.INFO):
        logging.info("Aplicação iniciada")

    assert "Aplicação iniciada" in caplog.text
```

Esse recurso é útil para verificar se eventos importantes estão sendo registrados corretamente.

### 9.5. pytest.raises

Permite verificar se uma operação lança uma exceção esperada.

```python
import pytest


def test_erro():
    with pytest.raises(ZeroDivisionError):
        resultado = 10 / 0
```

### 9.6. Testes de aproximação

Para comparações de números de ponto flutuante, pode-se utilizar `pytest.approx()`.

```python
import pytest


def test_divisao():
    resultado = 10 / 3

    assert resultado == pytest.approx(
        3.333333,
        abs=0.00001
    )
```

Isso evita problemas de precisão em comparações de números decimais.

## 10. Executando os testes

O Pytest oferece diversos comandos para selecionar, executar e controlar os testes.

### 10.1. Executar todos os testes

```bash
pytest
```

Executa os testes encontrados a partir do diretório atual, seguindo as convenções de descoberta.

No Guess Game:

```bash
uv run pytest
```

### 10.2. Executar um arquivo específico

```bash
pytest tests/test_app.py
```

Com `uv`:

```bash
uv run pytest tests/test_app.py
```

### 10.3. Executar uma função específica

```bash
pytest tests/test_app.py::test_create_game
```

Esse comando executa somente a função `test_create_game`.

### 10.4. Modo verbose

```bash
pytest -v
```

Apresenta os nomes dos testes e seus resultados.

### 10.5. Modo muito detalhado

```bash
pytest -vv
```

Apresenta informações adicionais durante a execução.

### 10.6. Interromper na primeira falha

```bash
pytest -x
```

Interrompe a execução assim que um teste falhar.

### 10.7. Limitar a quantidade de falhas

```bash
pytest --maxfail=3
```

Interrompe a execução após três falhas ou erros.

### 10.8. Executar testes por palavra-chave

```bash
pytest -k "create"
```

Executa os testes cujos identificadores correspondem à expressão informada.

Também é possível excluir termos:

```bash
pytest -k "not create"
```

### 10.9. Reexecutar somente os testes que falharam

```bash
pytest --lf
```

O parâmetro `--lf` significa *last failed*.

Ele utiliza o histórico armazenado pelo cache do Pytest para executar novamente os testes que falharam na execução anterior.

### 10.10. Executar os testes que falharam primeiro

```bash
pytest --ff
```

Executa todos os testes, mas prioriza aqueles que falharam anteriormente.

### 10.11. Exibir informações de depuração

```bash
pytest -s
```

Desativa a captura padrão de saída, permitindo visualizar mensagens produzidas por `print()` durante a execução.

### 10.12. Verificar os testes sem executá-los

```bash
pytest --collect-only
```

O comando realiza a descoberta dos testes e apresenta quais seriam executados, sem executar suas funções.

## 11. Cobertura de código — Code Coverage

A cobertura de código, ou *Code Coverage*, é uma métrica que indica quanto do código de uma aplicação foi executado durante os testes.

Ela permite identificar partes do sistema que não foram exercitadas pelos testes automatizados.

Por exemplo, imagine uma aplicação com 100 linhas executáveis.

Durante os testes, 80 dessas linhas são executadas.

A cobertura de linhas será:

\[
Coverage = \frac{80}{100} \times 100 = 80\%
\]

Nesse exemplo, 80% das linhas executáveis foram executadas durante os testes.

### 11.1. Para que serve a cobertura?

A cobertura ajuda a:

- Identificar módulos pouco testados.
- Localizar linhas que nunca foram executadas.
- Avaliar a abrangência dos testes.
- Orientar a criação de novos cenários.
- Acompanhar a evolução da qualidade da suíte de testes.
- Estabelecer critérios mínimos de cobertura em pipelines de CI/CD.

Entretanto, cobertura não é sinônimo de qualidade.

Um código pode apresentar 100% de cobertura e ainda possuir testes inadequados.

Por exemplo:

```python
def dividir(a, b):
    return a / b
```

Um teste como:

```python
def test_dividir():
    dividir(10, 2)
```

Executa a linha da função, mas não verifica se o resultado está correto.

Uma verificação melhor seria:

```python
def test_dividir():
    assert dividir(10, 2) == 5
```

Portanto, a cobertura indica quais partes do código foram executadas, mas não comprova que todos os resultados e comportamentos foram validados.

## 12. Tipos de cobertura

Existem diferentes métricas de cobertura.

### 12.1. Line Coverage — Cobertura de linhas

Mede a proporção de linhas executáveis que foram executadas durante os testes.

Exemplo:

```python
def verificar_idade(idade):
    if idade >= 18:
        return "Maior de idade"

    return "Menor de idade"
```

Se o teste executar somente:

```python
def test_maior_idade():
    assert verificar_idade(20) == "Maior de idade"
```

A linha do retorno de menoridade não será executada.

O relatório poderá indicar essa linha como não coberta.

### 12.2. Statement Coverage — Cobertura de instruções

Mede a execução das instruções consideradas executáveis pelo Coverage.py.

Na prática, relatórios de cobertura de linhas normalmente são apresentados como uma forma de medir a execução das instruções associadas às linhas do código-fonte.

### 12.3. Branch Coverage — Cobertura de ramificações

Mede se os diferentes caminhos de decisão do código foram executados.

Considere:

```python
def verificar_idade(idade):
    if idade >= 18:
        return "Maior de idade"
    else:
        return "Menor de idade"
```

Existem dois caminhos:

- Condição verdadeira: idade maior ou igual a 18.
- Condição falsa: idade menor que 18.

Um teste que verifica apenas a idade 20 executa somente um dos caminhos.

Para testar os dois:

```python
def test_maior_idade():
    assert verificar_idade(20) == "Maior de idade"


def test_menor_idade():
    assert verificar_idade(15) == "Menor de idade"
```

A cobertura de ramificações ajuda a identificar condições que foram parcialmente testadas.

### 12.4. Comparação das métricas

| Métrica | O que verifica |
|---|---|
| Line Coverage | Linhas executáveis percorridas |
| Statement Coverage | Instruções executadas |
| Branch Coverage | Caminhos alternativos das decisões |
| Test Coverage | Termo geral para a abrangência dos testes, que pode incluir diferentes métricas |

## 13. Coverage.py e pytest-cov

Para medir cobertura utilizando Pytest, é necessário entender dois componentes:

**Coverage.py:** biblioteca responsável por monitorar a execução do código Python e calcular métricas de cobertura.

**pytest-cov:** plugin que integra o Coverage.py ao Pytest, disponibilizando opções de linha de comando para medir e gerar relatórios durante os testes.

A relação pode ser representada assim:

```mermaid
flowchart TD
    A["Pytest"] --> B["Executa os testes"]
    B --> C["pytest-cov"]
    C --> D["Coverage.py"]
    D --> E["Monitora o código executado"]
    E --> F["Calcula a cobertura"]
    F --> G["Relatório no terminal"]
    F --> H["Relatório HTML"]
    F --> I["Relatório XML"]
    F --> J["Relatório JSON"]
```

No Guess Game, o pacote `pytest-cov` está declarado nas dependências de desenvolvimento.

## 14. Utilizando pytest-cov

O comando básico para medir cobertura é:

```bash
pytest --cov=nome_do_pacote
```

O parâmetro `--cov` indica qual pacote ou diretório deve ser monitorado.

### 14.1. Medir cobertura de um módulo

```bash
pytest --cov=guess
```

Nesse exemplo, o Coverage.py acompanha a execução dos módulos pertencentes ao pacote `guess`.

### 14.2. Medir cobertura de vários módulos

```bash
pytest --cov=guess --cov=repository
```

Esse comando mede a cobertura dos pacotes `guess` e `repository`.

No Guess Game, essa abordagem permite acompanhar tanto os módulos que implementam as rotas e regras do jogo quanto os módulos de persistência.

### 14.3. Medir cobertura de um arquivo de teste específico

```bash
pytest tests/test_app.py --cov=guess --cov=repository
```

Executa os testes do arquivo `test_app.py` e mede a cobertura dos pacotes selecionados.

É importante entender que o argumento `tests/test_app.py` seleciona quais testes serão executados, enquanto `--cov` determina quais partes do código serão monitoradas.

## 15. Geração de relatórios de cobertura

O pytest-cov permite gerar relatórios em diferentes formatos.

O parâmetro utilizado é:

```bash
--cov-report
```

Os formatos mais utilizados são:

| Formato | Finalidade |
|---|---|
| `term` | Relatório resumido no terminal |
| `term-missing` | Relatório no terminal com linhas não executadas |
| `html` | Relatório navegável em HTML |
| `xml` | Relatório XML, utilizado por ferramentas de integração |
| `json` | Relatório estruturado em JSON |
| `annotate` | Código-fonte anotado com informações de cobertura |
| `markdown` | Relatório em Markdown |

### 15.1. Relatório no terminal

```bash
pytest --cov=guess --cov-report=term
```

Apresenta um resumo da cobertura diretamente no terminal.

Um exemplo ilustrativo:

```text
---------- coverage: platform win32 ----------

Name                     Stmts   Miss  Cover
--------------------------------------------
guess/__init__.py           20      2    90%
guess/game_routes.py        45      5    89%
guess/discover.py           30      3    90%
--------------------------------------------
TOTAL                       95     10    89%
```

As colunas significam:

| Coluna | Significado |
|---|---|
| `Name` | Arquivo ou módulo analisado |
| `Stmts` | Quantidade de instruções executáveis |
| `Miss` | Instruções não executadas |
| `Cover` | Percentual de cobertura |

Os números são fictícios e servem apenas para explicar a estrutura do relatório.

### 15.2. Relatório com linhas não cobertas

```bash
pytest --cov=guess --cov-report=term-missing
```

Esse comando apresenta as linhas que não foram executadas.

Exemplo ilustrativo:

```text
Name                     Stmts   Miss  Cover   Missing
------------------------------------------------------
guess/__init__.py           20      2    90%    35-36
guess/game_routes.py        45      5    89%    42, 48-51
guess/discover.py           30      3    90%    27-29
------------------------------------------------------
TOTAL                       95     10    89%
```

A coluna `Missing` identifica as linhas que precisam de atenção.

Isso permite localizar trechos de código que ainda não foram alcançados pelos testes.

### 15.3. Relatório HTML

```bash
pytest --cov=guess --cov-report=html
```

O comando gera um diretório:

```text
htmlcov/
```

Dentro dele é criado um arquivo:

```text
htmlcov/index.html
```

Para abrir o relatório no Windows:

```powershell
Start-Process .\htmlcov\index.html
```

Ou no Linux:

```bash
xdg-open htmlcov/index.html
```

O relatório HTML permite navegar pelos módulos e visualizar as linhas executadas e não executadas.

<pre>
htmlcov/
│
├── index.html
├── class_index.html
├── function_index.html
├── status.json
└── arquivos HTML dos módulos analisados
</pre>

O arquivo `index.html` apresenta o resumo geral.

Ao selecionar um módulo, é possível visualizar seu código-fonte com a indicação das linhas cobertas e não cobertas.

### 15.4. Relatório XML

```bash
pytest --cov=guess --cov-report=xml
```

Gera:

```text
coverage.xml
```

O XML é útil para integração com ferramentas de qualidade de código e pipelines de integração contínua.

Ele permite que outros sistemas processem os dados de cobertura de forma estruturada.

### 15.5. Relatório JSON

```bash
pytest --cov=guess --cov-report=json
```

Gera:

```text
coverage.json
```

O JSON permite consumir os resultados programaticamente, por exemplo, utilizando Python ou ferramentas de análise.

### 15.6. Relatório Markdown

```bash
pytest --cov=guess --cov-report=markdown
```

Gera um relatório em Markdown, adequado para documentação ou integração com sistemas que aceitam esse formato.

### 15.7. Gerar vários relatórios na mesma execução

É possível combinar diferentes formatos:

```bash
pytest \
    --cov=guess \
    --cov=repository \
    --cov-report=term-missing \
    --cov-report=html \
    --cov-report=xml \
    --cov-report=json
```

No PowerShell, utilize uma linha única:

```powershell
uv run pytest --cov=guess --cov=repository --cov-report=term-missing --cov-report=html --cov-report=xml --cov-report=json
```

A execução dos testes é realizada uma vez, e os diferentes relatórios são produzidos a partir dos dados coletados.

Quando um tipo de relatório é informado explicitamente, não se deve presumir que o relatório padrão do terminal será acrescentado automaticamente. Por isso, inclua `--cov-report=term` ou `--cov-report=term-missing` se também quiser visualizar o resumo no terminal.

## 16. Principais parâmetros do pytest-cov

O plugin oferece vários parâmetros para controlar a coleta e a apresentação da cobertura.

| Parâmetro | Finalidade |
|---|---|
| `--cov=PACOTE` | Define o pacote ou diretório monitorado |
| `--cov-report=term` | Exibe cobertura no terminal |
| `--cov-report=term-missing` | Exibe linhas não cobertas |
| `--cov-report=html` | Gera relatório HTML |
| `--cov-report=xml` | Gera relatório XML |
| `--cov-report=json` | Gera relatório JSON |
| `--cov-report=markdown` | Gera relatório Markdown |
| `--cov-report=annotate` | Gera código anotado |
| `--cov-branch` | Ativa medição de ramificações |
| `--cov-fail-under=N` | Define cobertura mínima exigida |
| `--cov-append` | Acrescenta dados à cobertura anterior |
| `--cov-config=ARQUIVO` | Informa arquivo de configuração |
| `--no-cov` | Desativa a coleta de cobertura |
| `--no-cov-on-fail` | Evita gerar relatório quando a execução dos testes falha |

### 16.1. Definir cobertura mínima

É possível definir um percentual mínimo de cobertura:

```bash
pytest --cov=guess --cov-fail-under=80
```

Nesse exemplo, a execução falha se a cobertura total ficar abaixo de 80%.

Esse recurso é útil para estabelecer critérios mínimos de qualidade.

Entretanto, exigir uma porcentagem elevada não garante que os testes sejam bons. O percentual deve ser acompanhado da análise dos cenários e das verificações realizadas.

### 16.2. Ativar Branch Coverage

```bash
pytest --cov=guess --cov-branch
```

Ativa a medição de ramificações.

Isso permite verificar se os diferentes caminhos de decisões condicionais foram percorridos.

### 16.3. Ignorar arquivos cobertos

```bash
pytest --cov=guess --cov-report=term-missing:skip-covered
```

O parâmetro `skip-covered` evita exibir arquivos que possuem cobertura completa no relatório do terminal.

## 17. Configurando a cobertura

Além de utilizar parâmetros diretamente no terminal, é possível centralizar as configurações em arquivos do projeto.

O Coverage.py permite utilizar o arquivo `.coveragerc`.

Exemplo:

```ini
[run]
branch = True
source =
    guess
    repository

omit =
    */__pycache__/*
    */tests/*

[report]
show_missing = True
skip_covered = False
precision = 2

exclude_also =
    if TYPE_CHECKING:
    raise NotImplementedError
```

### 17.1. Seção `[run]`

Define as configurações utilizadas durante a coleta da cobertura.

- `branch = True`: ativa a cobertura de ramificações.
- `source`: define os pacotes que devem ser monitorados.
- `omit`: exclui arquivos da medição.

### 17.2. Seção `[report]`

Define opções utilizadas na apresentação dos relatórios.

- `show_missing = True`: apresenta linhas não cobertas.
- `skip_covered = False`: mantém arquivos com cobertura completa no relatório.
- `precision = 2`: define duas casas decimais na apresentação dos percentuais.
- `exclude_also`: adiciona padrões de código a serem excluídos da análise.

A configuração deve ser ajustada de acordo com a versão do Coverage.py instalada e as necessidades do projeto.

### 17.3. Utilizando a configuração

Depois de criar `.coveragerc`, pode-se executar:

```bash
pytest --cov --cov-report=term-missing --cov-report=html
```

O plugin utiliza a configuração de cobertura para determinar os pacotes e as opções de medição.

## 18. Integração com o Guess Game

No Guess Game, o Pytest e o pytest-cov podem ser utilizados para verificar o backend Flask e acompanhar a cobertura dos módulos da aplicação.

Considerando a estrutura:

```text
Kubernetes_guess_game/
│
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
├── tests/
│   └── test_app.py
│
└── requirements-dev.txt
```

Os comandos abaixo permitem analisar diferentes partes do backend.

### 18.1. Executar os testes

Na raiz do projeto:

```powershell
uv run pytest
```

### 18.2. Medir cobertura do pacote Guess

```powershell
uv run pytest --cov=guess --cov-report=term-missing
```

### 18.3. Medir cobertura dos módulos Guess e Repository

```powershell
uv run pytest --cov=guess --cov=repository --cov-report=term-missing
```

### 18.4. Gerar relatório HTML

```powershell
uv run pytest --cov=guess --cov=repository --cov-report=html
```

### 18.5. Gerar relatório completo

```powershell
uv run pytest --cov=guess --cov=repository --cov-report=term-missing --cov-report=html --cov-report=xml
```

### 18.6. Estabelecer cobertura mínima

```powershell
uv run pytest --cov=guess --cov=repository --cov-fail-under=80
```

Esse comando exige pelo menos 80% de cobertura total para considerar a execução bem-sucedida.

**Observação importante:** os comandos acima são exemplos de execução. A porcentagem real de cobertura do Guess Game somente pode ser conhecida após executar os testes no ambiente do projeto.

Além disso, os testes atuais inicializam a aplicação com `TESTING=True`, utilizando `HashRepository`. Portanto, executar esses testes não significa que os adaptadores SQLite, PostgreSQL e DynamoDB foram exercitados. Para medir esses módulos de forma significativa, é necessário criar testes que executem suas implementações.

## 19. Automatizando os comandos

Para evitar digitar comandos extensos, é possível definir scripts no `pyproject.toml`.

Exemplo:

```toml
[dependency-groups]
dev = [
    "pytest",
    "pytest-cov"
]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py", "*_test.py"]
python_functions = ["test_*"]
addopts = "-v"

[tool.coverage.run]
branch = true
source = ["guess", "repository"]

[tool.coverage.report]
show_missing = true
precision = 2
```

Nesse exemplo:

- `dependency-groups.dev` declara dependências de desenvolvimento.
- `testpaths` define onde o Pytest procura os testes.
- `python_files` define padrões de arquivos.
- `python_functions` define padrões de funções.
- `addopts` adiciona opções padrão de execução.
- `tool.coverage.run` configura a coleta de cobertura.
- `tool.coverage.report` configura a apresentação dos resultados.

A configuração é um exemplo de organização possível. Antes de adicioná-la ao Guess Game, é necessário verificar o `pyproject.toml` existente e preservar suas configurações e dependências atuais.

Depois de configurar os parâmetros, a execução pode ser simplificada:

```powershell
uv run pytest
```

O Pytest utiliza automaticamente as opções registradas no arquivo de configuração.

## 20. Integração com CI/CD

O Pytest também pode ser utilizado em pipelines de integração e entrega contínua.

Em um pipeline, os testes podem ser executados automaticamente após alterações no repositório.

Um fluxo simplificado seria:

```mermaid
flowchart TD
    A["Commit ou Pull Request"] --> B["Instalar dependências"]
    B --> C["Executar Pytest"]
    C --> D["Medir cobertura"]
    D --> E{"Testes passaram?"}
    E -->|Não| F["Pipeline interrompido"]
    E -->|Sim| G{"Cobertura mínima atingida?"}
    G -->|Não| F
    G -->|Sim| H["Continuar pipeline"]
    H --> I["Build e validações seguintes"]
```

Um exemplo de comando para um pipeline seria:

```bash
uv run pytest \
    --cov=guess \
    --cov=repository \
    --cov-report=xml \
    --cov-report=term-missing \
    --cov-fail-under=80
```

Nesse cenário:

1. Os testes são executados.
2. A cobertura é coletada.
3. O relatório XML é gerado.
4. O percentual mínimo é verificado.
5. A execução retorna um código de saída que permite ao pipeline identificar sucesso ou falha.

O arquivo XML também pode ser utilizado por plataformas externas para apresentar métricas de cobertura.

## 21. Boas práticas

Para utilizar o Pytest de maneira eficiente, recomenda-se:

### 21.1. Utilizar nomes descritivos

Prefira:

```python
def test_create_game_returns_game_id():
    ...
```

Em vez de:

```python
def test_1():
    ...
```

O nome deve indicar o comportamento que está sendo verificado.

### 21.2. Testar um comportamento por vez

Cada teste deve possuir um objetivo claro.

Isso facilita a identificação da origem de uma falha.

### 21.3. Utilizar fixtures para preparação

Quando vários testes precisam do mesmo recurso, utilize fixtures para evitar repetição de código.

### 21.4. Testar cenários positivos e negativos

Não verifique somente situações em que tudo funciona.

Também devem ser testados:

- Entradas inválidas.
- Dados ausentes.
- Recursos inexistentes.
- Exceções.
- Falhas de comunicação.
- Condições limites.

### 21.5. Evitar dependência entre testes

Um teste não deve depender da execução anterior de outro teste.

Sempre que possível, prepare seus próprios dados e recursos.

### 21.6. Medir cobertura de forma contínua

A cobertura deve ser acompanhada durante a evolução do projeto.

O objetivo não é simplesmente atingir 100%, mas identificar áreas que precisam de testes melhores.

### 21.7. Separar testes unitários e testes de integração

Testes unitários devem verificar comportamentos isolados.

Testes de integração devem avaliar a comunicação entre componentes reais.

Essa separação ajuda a compreender o que foi efetivamente validado.

## 22. Referências e documentação oficial

- [Pytest — Documentação oficial](https://docs.pytest.org/en/stable/)
- [Pytest — Como executar testes](https://docs.pytest.org/en/stable/how-to/usage.html)
- [Pytest — Fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html)
- [Pytest — Parametrização](https://docs.pytest.org/en/stable/how-to/parametrize.html)
- [Pytest — Configuração](https://docs.pytest.org/en/stable/reference/customize.html)
- [pytest-cov — Documentação oficial](https://pytest-cov.readthedocs.io/en/stable/)
- [pytest-cov — Configuração](https://pytest-cov.readthedocs.io/en/stable/config.html)
- [pytest-cov — Relatórios](https://pytest-cov.readthedocs.io/en/stable/reporting.html)
- [Coverage.py — Documentação oficial](https://coverage.readthedocs.io/en/latest/)

## 23. Considerações finais

O Pytest é uma ferramenta importante para automatizar a validação de aplicações Python.

Sua simplicidade permite criar testes utilizando funções convencionais, enquanto seus recursos mais avançados, como fixtures, parametrização, marks e plugins, permitem organizar suítes de testes mais completas.

A integração com o `pytest-cov` amplia essas possibilidades, permitindo medir a cobertura de código e gerar relatórios que ajudam a identificar áreas ainda não exercitadas pelos testes.

No Guess Game, essas ferramentas permitem validar o backend Flask, acompanhar a evolução dos testes e estabelecer uma base para a implementação de verificações mais abrangentes.

A combinação de testes bem estruturados, análise de cobertura e execução automatizada contribui para a manutenção, confiabilidade e evolução da aplicação.