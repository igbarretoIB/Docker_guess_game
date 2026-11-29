
"""Rotas HTTP para criação de partidas e envio de palpites.

Este módulo implementa o Blueprint `game_bp`, responsável por disponibilizar
os endpoints HTTP utilizados na criação de partidas e na validação de palpites.

As operações de persistência são realizadas por meio de `current_app.db`,
permitindo que as rotas utilizem diferentes mecanismos de armazenamento
sem depender diretamente de uma implementação específica de banco de dados.

Endpoints disponíveis:

    - POST /create: cria uma nova partida e armazena a senha codificada.
    - POST /guess/<game_id>: recebe e valida um palpite de uma partida.

Classes externas utilizadas:

    - Guess: responsável pela avaliação dos palpites.
    - WrongAttempt: exceção lançada quando um palpite está incorreto.

Dependencies:
    hashlib: utilizado para gerar hashes SHA-256 de senhas.
    base64: utilizado para codificar e decodificar senhas.
    random: utilizado na geração de identificadores de partidas.
    string: fornece os caracteres utilizados nos identificadores.
"""

import hashlib
import base64
import random
import string

from flask import Blueprint, jsonify, request, current_app

from .discover import Guess, WrongAttempt


game_bp = Blueprint('game_bp', __name__)


def hash_password(password, salt):
    """Gera um hash SHA-256 de uma senha combinada com um salt.

    Concatena o salt à senha antes de aplicar o algoritmo SHA-256,
    retornando o resultado em representação hexadecimal.

    Args:
        password (str): Senha original que será transformada em hash.
        salt (str): Valor adicional concatenado à senha antes do cálculo
            do hash.

    Returns:
        str: Hash SHA-256 hexadecimal resultante da combinação entre
            o salt e a senha.

    Example:
        >>> hash_password("senha123", "salt")
        '...'
    """
    hasher = hashlib.sha256()
    hasher.update(f"{salt}{password}".encode('utf-8'))
    return hasher.hexdigest()


@game_bp.route('/create', methods=['POST'])
def create_game():
    """Cria uma nova partida e armazena sua senha codificada.

    Recebe uma requisição HTTP POST contendo um objeto JSON com a
    propriedade `password`.

    A senha é codificada em Base64 e armazenada junto com uma lista
    inicialmente vazia de tentativas. Um identificador aleatório de
    oito caracteres é gerado para identificar a partida.

    A persistência é realizada por meio de `current_app.db`, utilizando
    o repositório configurado na inicialização da aplicação.

    Request Body:
        JSON:
            {
                "password": "senha123"
            }

    Returns:
        Response: Resposta JSON contendo o identificador da partida
            criada.

        Exemplo de resposta HTTP 200:

            {
                "game_id": "aB12cD34"
            }

    Raises:
        KeyError: Caso a propriedade `password` não esteja presente
            no JSON recebido.

        AttributeError: Caso o objeto JSON recebido não permita
            a consulta da propriedade esperada.

    Note:
        A codificação Base64 não representa criptografia e não deve
        ser utilizada como mecanismo de proteção de senhas em produção.

    Example:
        Requisição:

            POST /create
            Content-Type: application/json

            {
                "password": "senha123"
            }
    """
    password = request.json['password']
    encoded_password = base64.b64encode(password.encode('utf-8')).decode()
    game_id = ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=8
        )
    )

    data = {
        'password': f"{encoded_password}",
        'attempts': []
    }

    current_app.db.store(game_id, data)

    return jsonify({'game_id': game_id})


@game_bp.route('/guess/<game_id>', methods=['POST'])
def guess(game_id):
    """Avalia um palpite enviado para uma partida existente.

    Recupera os dados da partida pelo identificador informado na URL,
    decodifica a senha armazenada e utiliza a classe `Guess` para avaliar
    o palpite recebido.

    Caso o palpite esteja incorreto, a exceção `WrongAttempt` é capturada
    e sua mensagem é retornada na resposta JSON. Caso esteja correto,
    a API retorna o resultado `Correct`.

    Request Body:
        JSON:
            {
                "guess": "palpite"
            }

    Args:
        game_id (str): Identificador único da partida informado
            como parâmetro na rota HTTP.

    Returns:
        Response: Resposta JSON contendo o resultado da avaliação
            do palpite.

        Possíveis respostas:

            HTTP 200 - Palpite correto:

                {
                    "result": "Correct"
                }

            HTTP 200 - Palpite incorreto:

                {
                    "result": "Mensagem da tentativa incorreta"
                }

            HTTP 404 - Partida não encontrada:

                {
                    "error": "Game not found"
                }

    Raises:
        KeyError: Quando ocorre uma ausência de chave durante a
            recuperação dos dados da partida ou leitura do JSON.

    Note:
        A exceção `WrongAttempt` é tratada internamente e não é propagada
        para o chamador. Sua mensagem é utilizada como resultado da API.

    Example:
        Requisição:

            POST /guess/aB12cD34
            Content-Type: application/json

            {
                "guess": "palpite"
            }
    """
    try:
        data = current_app.db.retrieve(game_id)
        myguess = request.json['guess']
        decoded_password = base64.b64decode(data['password']).decode()
        guess = Guess(decoded_password)

        try:
            guess.attempt(myguess)
        except WrongAttempt as e:
            return jsonify({'result': str(e)})

        return jsonify({'result': 'Correct'})

    except KeyError:
        current_app.logger.error(f"Game {game_id} not found")
        return jsonify({'error': 'Game not found'}), 404
