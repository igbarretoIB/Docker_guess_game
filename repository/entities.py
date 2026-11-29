
"""Define o contrato abstrato comum aos repositórios de partidas.

Este módulo estabelece a interface `Repository`, que define as operações
mínimas de persistência necessárias para armazenar e recuperar os dados
associados às partidas do jogo.

A implementação utiliza o módulo `abc` (Abstract Base Classes) do Python
para impedir a instanciação direta da interface e exigir que as classes
concretas implementem os métodos abstratos definidos.

Todas as implementações de persistência, independentemente da tecnologia
utilizada, devem seguir este contrato.

Implementações previstas:

    - HashRepository: armazenamento em memória.
    - SQLiteRepository: armazenamento em banco de dados SQLite.
    - DynamoDBRepository: armazenamento no Amazon DynamoDB.
    - PostgresRepository: armazenamento em PostgreSQL.

Classes:
    Repository: Interface abstrata para operações de persistência.
"""

import abc


class Repository(abc.ABC):
    """Define a interface abstrata para os repositórios de partidas.

    Esta classe estabelece o contrato que deve ser implementado por todos
    os mecanismos de persistência utilizados pela aplicação.

    O padrão Repository permite desacoplar as regras de negócio da
    implementação concreta do banco de dados, possibilitando substituir
    o mecanismo de armazenamento sem modificar as operações que dependem
    dessa interface.

    As classes derivadas devem implementar obrigatoriamente os métodos
    `store()` e `retrieve()`.

    Methods:
        store(id, data): Armazena os dados de uma partida.
        retrieve(id): Recupera os dados de uma partida.

    Raises:
        TypeError: Caso uma tentativa de instanciação seja realizada
            sem que todos os métodos abstratos tenham sido implementados.

    Example:
        Uma implementação concreta deve herdar de Repository:

            class CustomRepository(Repository):
                def store(self, id, data):
                    pass

                def retrieve(self, id):
                    pass
    """

    @abc.abstractmethod
    def store(self, id, data):
        """Armazena os dados associados a uma partida.

        Define a operação que todas as implementações concretas devem
        disponibilizar para persistir os dados de uma partida.

        Args:
            id (str): Identificador único da partida utilizado para
                localizar o registro no mecanismo de persistência.
            data (dict): Dados associados à partida que serão armazenados.
                A estrutura interna depende do modelo de dados da aplicação.

        Returns:
            Any: Resultado da operação de persistência. O tipo concreto
                de retorno é definido pela implementação do repositório.

        Raises:
            NotImplementedError: Método abstrato que deve ser implementado
                pelas classes derivadas.
        """
        pass

    @abc.abstractmethod
    def retrieve(self, id):
        """Recupera os dados associados a uma partida.

        Define a operação que todas as implementações concretas devem
        disponibilizar para consultar os dados de uma partida utilizando
        seu identificador.

        Args:
            id (str): Identificador único da partida que será consultada.

        Returns:
            dict: Dados associados à partida recuperada. A estrutura
                concreta depende do modelo de dados da aplicação.

        Raises:
            KeyError: Caso a implementação utilize essa exceção para
                indicar que a partida não foi encontrada.
            NotImplementedError: Método abstrato que deve ser implementado
                pelas classes derivadas.
        """
        pass
