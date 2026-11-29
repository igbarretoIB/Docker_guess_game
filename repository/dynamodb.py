
"""Adaptador de persistência para Amazon DynamoDB utilizando boto3.

Este módulo implementa a integração entre a aplicação e o Amazon DynamoDB,
utilizando a biblioteca boto3 para executar operações de leitura e escrita
em uma tabela DynamoDB.

A classe `DynamoDBRepository` implementa a interface `Repository`,
abstraindo os detalhes de comunicação com o banco de dados e permitindo
que a aplicação utilize o DynamoDB sem depender diretamente de sua API.

Cada partida é armazenada como um item na tabela, utilizando `game_id`
como chave primária e `data` como atributo contendo os dados da partida.

Estrutura dos itens armazenados:

    {
        "game_id": "aB12cD34",
        "data": {
            "password": "c2VuaGExMjM=",
            "attempts": []
        }
    }

Dependencies:
    boto3: Biblioteca AWS SDK para Python, utilizada na comunicação
        com o Amazon DynamoDB.
    flask.current_app: Contexto da aplicação Flask, utilizado para
        registrar mensagens de log durante as operações.
"""

import boto3

from flask import current_app

from .entities import Repository


class DynamoDBRepository(Repository):
    """Implementa as operações de persistência utilizando Amazon DynamoDB.

    Esta classe implementa o contrato definido pela interface `Repository`,
    disponibilizando métodos para armazenar e recuperar os dados das partidas.

    A conexão com o DynamoDB é estabelecida por meio de `boto3.resource()`,
    e a tabela utilizada é definida durante a inicialização da classe.

    Attributes:
        table_name (str): Nome da tabela DynamoDB utilizada para persistência.
        endpoint_url (str | None): Endpoint opcional do serviço DynamoDB.
            Pode ser utilizado para conectar a serviços locais ou ambientes
            alternativos, como DynamoDB Local.
        dynamodb (boto3.resources.base.ServiceResource): Recurso boto3
            responsável pela comunicação com o DynamoDB.
        table (boto3.resources.factory.dynamodb.Table): Referência
            à tabela DynamoDB utilizada nas operações de leitura e escrita.

    Example:
        >>> repository = DynamoDBRepository("GameTable")
        >>> repository.table_name
        'GameTable'
    """

    def __init__(self, table_name, endpoint_url=None):
        """Inicializa o repositório e estabelece a referência à tabela.

        Cria um recurso DynamoDB utilizando boto3 e obtém a referência
        à tabela informada para utilização nas operações de persistência.

        Args:
            table_name (str): Nome da tabela DynamoDB que será utilizada.
            endpoint_url (str | None): URL opcional do endpoint DynamoDB.
                Quando informado, substitui o endpoint padrão do serviço AWS.
                Pode ser utilizado em ambientes locais ou de desenvolvimento.
                O valor padrão é None.

        Returns:
            None: O construtor inicializa os atributos da instância.

        Raises:
            boto3.exceptions.Boto3Error: Caso ocorra uma falha relacionada
                à inicialização do recurso boto3.

        Note:
            A criação do recurso boto3 não garante necessariamente que
            a tabela exista ou que esteja acessível. A comunicação efetiva
            com o serviço ocorre durante as operações de leitura e escrita.
        """
        self.table_name = table_name
        self.endpoint_url = endpoint_url
        self.dynamodb = boto3.resource(
            'dynamodb',
            endpoint_url=self.endpoint_url
        )
        self.table = self.dynamodb.Table(self.table_name)

    def store(self, id, data):
        """Armazena os dados de uma partida na tabela DynamoDB.

        Cria ou substitui um item na tabela utilizando o identificador
        da partida como chave primária.

        O método utiliza a operação `put_item()` do boto3 para persistir
        o identificador e os dados associados à partida.

        Args:
            id (str): Identificador único da partida utilizado como
                chave primária (`game_id`) do item DynamoDB.
            data (dict): Dicionário contendo os dados da partida que
                serão armazenados no atributo `data` do item.

        Returns:
            dict: Resposta retornada pela operação `put_item()` do boto3,
                contendo os metadados da operação realizada.

        Raises:
            Exception: Caso ocorra uma falha durante a comunicação
                ou persistência dos dados no DynamoDB.

        Note:
            A operação `put_item()` substitui integralmente um item
            existente quando a chave primária informada já está presente
            na tabela.

        Example:
            >>> repository.store(
            ...     "aB12cD34",
            ...     {"password": "senha_codificada", "attempts": []}
            ... )
        """
        response = self.table.put_item(
            Item={
                'game_id': id,
                'data': data
            }
        )

        return response

    def retrieve(self, id):
        """Recupera os dados de uma partida armazenada no DynamoDB.

        Consulta a tabela utilizando o identificador da partida como
        chave primária. Quando o item é encontrado, retorna o conteúdo
        do atributo `data`.

        A operação registra uma mensagem de log no nível DEBUG por meio
        do contexto atual da aplicação Flask.

        Args:
            id (str): Identificador único da partida que será consultada,
                correspondente à chave primária `game_id`.

        Returns:
            dict: Dados da partida armazenados no atributo `data`.

        Raises:
            KeyError: Quando nenhum item correspondente ao identificador
                informado é encontrado na tabela.
            Exception: Caso ocorra uma falha durante a comunicação
                com o serviço DynamoDB.

        Note:
            O método depende de um contexto ativo da aplicação Flask
            para acessar `current_app.logger`.

        Example:
            >>> data = repository.retrieve("aB12cD34")
            >>> print(data["attempts"])
            []
        """
        current_app.logger.debug(f"Buscando item {id}")

        response = self.table.get_item(
            Key={'game_id': id}
        )

        if 'Item' not in response:
            raise KeyError(f"Item {id} not found")

        return response.get('Item').get("data")
