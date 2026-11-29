"""Repositório em memória baseado em um dicionário Python.

É utilizado pela configuração de testes e mantém os jogos somente durante
a vida do processo. Os dados não são persistidos em disco ou serviço externo.
"""

from .entities import Repository


class HashRepository(Repository):
    """Implementa persistência temporária usando um dicionário Python."""
    def __init__(self):
        self.data = {}

    def store(self, id, data: dict):
        self.data[id] = data

    def retrieve(self, id: str):
        return self.data[id]

"""Repositório em memória baseado em um dicionário Python.

Este módulo implementa uma alternativa simples de persistência utilizando
um dicionário nativo do Python para armazenar e recuperar os dados das
partidas durante a execução da aplicação.

A classe `HashRepository` implementa a interface abstrata `Repository`,
mantendo os dados exclusivamente na memória do processo.

É utilizada principalmente durante a execução de testes, permitindo
simular operações de persistência sem depender de bancos de dados
ou serviços externos.

Características:

    - Armazenamento temporário em memória.
    - Não requer conexão com serviços externos.
    - Não realiza persistência em disco.
    - Os dados são perdidos quando o processo é encerrado.
    - Utiliza o identificador da partida como chave do dicionário.

Dependencies:
    Repository: Interface abstrata que define o contrato das operações
        de armazenamento e recuperação de dados.
"""

from .entities import Repository


class HashRepository(Repository):
    """Implementa o padrão Repository utilizando um dicionário Python.

    Esta classe fornece uma implementação simples de armazenamento
    em memória, utilizando um dicionário para associar os identificadores
    das partidas aos seus respectivos dados.

    Implementa os métodos definidos pela interface abstrata `Repository`,
    permitindo que seja utilizada pela aplicação sem modificar a lógica
    de acesso aos dados.

    É especialmente adequada para testes automatizados e ambientes
    de desenvolvimento que não necessitam de persistência permanente.

    Attributes:
        data (dict): Dicionário que mantém os dados das partidas.
            Cada chave representa o identificador de uma partida,
            e cada valor contém os dados associados a ela.

    Example:
        >>> repository = HashRepository()
        >>> repository.store("game123", {"password": "senha", "attempts": []})
        >>> repository.retrieve("game123")
        {'password': 'senha', 'attempts': []}
    """

    def __init__(self):
        """Inicializa o repositório em memória.

        Cria um dicionário vazio que será utilizado para armazenar
        os dados das partidas durante a execução do processo.

        Returns:
            None: O construtor inicializa o atributo `data` com um
                dicionário vazio.

        Note:
            Os dados armazenados não são persistidos em disco ou em
            qualquer serviço externo. Eles permanecem disponíveis
            somente enquanto a instância do repositório existir.
        """
        self.data = {}

    def store(self, id, data: dict):
        """Armazena ou atualiza os dados de uma partida em memória.

        Associa o identificador informado aos dados da partida no
        dicionário interno do repositório.

        Caso já exista uma entrada com o mesmo identificador, os dados
        anteriores serão substituídos pelos novos valores.

        Args:
            id (str): Identificador único da partida utilizado como
                chave do dicionário.
            data (dict): Dicionário contendo os dados da partida
                que serão armazenados.

        Returns:
            None: A operação atualiza diretamente o dicionário interno,
                sem retornar um resultado.

        Example:
            >>> repository.store(
            ...     "game123",
            ...     {"password": "senha", "attempts": []}
            ... )
        """
        self.data[id] = data

    def retrieve(self, id: str):
        """Recupera os dados de uma partida armazenada em memória.

        Consulta o dicionário interno utilizando o identificador
        informado e retorna os dados associados à partida.

        Args:
            id (str): Identificador único da partida que será consultada.

        Returns:
            dict: Dicionário contendo os dados armazenados para
                a partida solicitada.

        Raises:
            KeyError: Caso não exista uma partida associada ao
                identificador informado.

        Example:
            >>> repository.retrieve("game123")
            {'password': 'senha', 'attempts': []}
        """
        return self.data[id]
