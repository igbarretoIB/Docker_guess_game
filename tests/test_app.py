
"""Testes automatizados dos endpoints HTTP da aplicação Flask.

Este módulo contém os testes de integração responsáveis por verificar
o comportamento dos endpoints de criação de partidas e envio de palpites.

A biblioteca Pytest é utilizada para estruturar e executar os testes,
enquanto o cliente de testes do Flask permite simular requisições HTTP
sem iniciar um servidor web real.

Os testes utilizam a configuração `TESTING=True`, fazendo com que
a aplicação utilize o `HashRepository` como mecanismo de persistência
em memória.

Testes disponíveis:

    - test_create_game: verifica a criação de uma nova partida.
    - test_guess: verifica a avaliação de palpites corretos e incorretos,
        além do tratamento de partidas inexistentes.

Fixtures:

    - client: inicializa a aplicação Flask em modo de teste e disponibiliza
        um cliente HTTP para execução das requisições.

Dependencies:
    pytest: Framework utilizado para definição, organização e execução
        dos testes automatizados.
    guess.create_app: Factory responsável pela inicialização da aplicação
        Flask utilizada nos testes.
"""

import pytest

from guess import create_app


@pytest.fixture
def client():
    """Inicializa a aplicação Flask e disponibiliza um cliente de testes.

    Cria uma instância da aplicação Flask com a configuração `TESTING=True`
    e disponibiliza seu cliente HTTP de testes.

    O cliente permite executar requisições HTTP diretamente na aplicação,
    sem a necessidade de iniciar um servidor web externo.

    Durante a execução dos testes, a aplicação utiliza o `HashRepository`
    para armazenar temporariamente os dados das partidas.

    Yields:
        FlaskClient: Cliente de testes do Flask utilizado para executar
            requisições HTTP e validar as respostas dos endpoints.

    Note:
        A utilização de `yield` permite que o cliente permaneça disponível
        durante a execução do teste. Ao finalizar o teste, o contexto
        da aplicação e o cliente são encerrados automaticamente.

    Example:
        >>> response = client.post(
        ...     '/create',
        ...     json={'password': 'testpassword'}
        ... )
        >>> response.status_code
        200
    """
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client


def test_create_game(client):
    """Verifica a criação de uma nova partida por meio da API.

    Executa uma requisição HTTP POST no endpoint `/create`, enviando
    uma senha no corpo da requisição em formato JSON.

    O teste verifica se a API responde corretamente e se retorna
    um identificador de partida com oito caracteres.

    Args:
        client (FlaskClient): Cliente de testes do Flask fornecido
            pela fixture `client`.

    Returns:
        None: O teste valida o comportamento do endpoint por meio
            de asserções do Pytest.

    Raises:
        AssertionError: Caso o endpoint não retorne HTTP 200, não forneça
            a propriedade `game_id` ou gere um identificador com tamanho
            diferente de oito caracteres.

    Example:
        Requisição:

            POST /create
            Content-Type: application/json

            {
                "password": "testpassword"
            }

        Resultado esperado:

            HTTP 200

            {
                "game_id": "aB12cD34"
            }
    """
    response = client.post(
        '/create',
        json={'password': 'testpassword'}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert 'game_id' in data
    assert len(data['game_id']) == 8


def test_guess(client):
    """Verifica a avaliação de palpites em partidas existentes e inexistentes.

    Executa diferentes cenários de utilização do endpoint `/guess/<game_id>`.

    Inicialmente, cria uma partida para obter um identificador válido.
    Em seguida, realiza três verificações:

        1. Envia a senha correta e verifica se a API retorna `Correct`.
        2. Envia uma senha incorreta e verifica se a resposta informa
           que o palpite está incorreto.
        3. Consulta uma partida inexistente e verifica se a API retorna
           o código HTTP 404.

    Args:
        client (FlaskClient): Cliente de testes do Flask fornecido
            pela fixture `client`.

    Returns:
        None: O teste valida os diferentes cenários por meio
            de asserções do Pytest.

    Raises:
        AssertionError: Caso qualquer um dos cenários apresente
            comportamento diferente do esperado.

    Note:
        Os testes de palpites corretos e incorretos utilizam a mesma
        partida, criada no início da execução.

        O cenário de partida inexistente utiliza um identificador
        diferente daquele gerado pela API.

    Example:
        Palpite correto:

            POST /guess/aB12cD34

            {
                "guess": "test"
            }

        Resultado esperado:

            {
                "result": "Correct"
            }

        Partida inexistente:

            POST /guess/xxxxxx

        Resultado esperado:

            HTTP 404
    """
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
