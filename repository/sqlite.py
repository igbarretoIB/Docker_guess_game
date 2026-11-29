
"""Adaptador de persistência SQLite utilizando a biblioteca sqlite3.

Este módulo implementa a integração entre a aplicação e um banco de dados
SQLite, utilizando a biblioteca nativa `sqlite3` do Python.

A classe `SQLiteRepository` implementa a interface abstrata `Repository`,
abstraindo as operações SQL utilizadas para armazenar e recuperar os dados
das partidas.

O SQLite utiliza um arquivo local para armazenar os registros, dispensando
a necessidade de instalação ou execução de um servidor de banco de dados.

Durante a inicialização, o repositório verifica a existência da tabela
`game`, criando sua estrutura automaticamente quando necessário.

Estrutura da tabela:

    CREATE TABLE game (
        game_id TEXT PRIMARY KEY,
        password TEXT,
        attempts INTEGER
    );

Estrutura dos registros recuperados:

    {
        "password": "senha_codificada",
        "attempts": 0
    }

Characteristics:
    - Banco de dados relacional baseado em arquivo local.
    - Não requer servidor de banco de dados externo.
    - Utiliza SQL parametrizado para executar operações.
    - Cria automaticamente a tabela necessária.
    - Abre e fecha uma conexão para cada operação.

Dependencies:
    sqlite3: Biblioteca nativa do Python utilizada para estabelecer
        conexões e executar operações SQL no banco SQLite.
    Repository: Interface abstrata que define o contrato das operações
        de persistência.
"""

import sqlite3

from .entities import Repository


class SQLiteRepository(Repository):
    """Implementa as operações de persistência utilizando SQLite.

    Esta classe fornece uma implementação concreta da interface
    `Repository`, utilizando SQLite como mecanismo de armazenamento
    dos dados das partidas.

    A persistência é realizada em um arquivo local, cujo caminho
    é informado durante a inicialização do repositório.

    Durante sua inicialização, a classe verifica a existência da tabela
    `game` e executa sua criação caso ainda não esteja disponível.

    Cada operação de leitura ou escrita estabelece uma nova conexão
    com o banco de dados e a encerra após sua execução.

    Attributes:
        db_path (str): Caminho absoluto ou relativo do arquivo SQLite
            utilizado para armazenar os dados das partidas.

    Example:
        >>> repository = SQLiteRepository("database.db")
        >>> repository.db_path
        'database.db'
    """

    def __init__(self, db_path):
        """Inicializa o repositório e prepara a estrutura do banco SQLite.

        Armazena o caminho do arquivo de banco de dados e executa
        o método `_create_game_table()` para garantir a existência
        da tabela utilizada pela aplicação.

        Args:
            db_path (str): Caminho do arquivo SQLite que será utilizado
                para armazenar os dados das partidas.

        Returns:
            None: O construtor inicializa o repositório e prepara
                a estrutura necessária para as operações de persistência.

        Raises:
            sqlite3.Error: Caso ocorra uma falha ao acessar o arquivo,
                estabelecer a conexão ou criar a estrutura da tabela.

        Note:
            Caso o arquivo informado ainda não exista, o SQLite poderá
            criá-lo automaticamente durante a abertura da conexão,
            desde que o diretório de destino exista e permita escrita.
        """
        self.db_path = db_path
        self._create_game_table()

    def _create_game_table(self):
        """Cria a tabela de partidas caso ela ainda não exista.

        Estabelece uma conexão com o banco SQLite e executa uma instrução
        SQL `CREATE TABLE IF NOT EXISTS` para garantir a existência
        da tabela `game`.

        A tabela possui três colunas:

            - game_id: Identificador único da partida e chave primária.
            - password: Senha codificada associada à partida.
            - attempts: Quantidade de tentativas registradas.

        Após executar o comando SQL, confirma a transação e encerra
        a conexão com o banco de dados.

        Returns:
            None: O método cria a estrutura da tabela sem retornar
                informações ao chamador.

        Raises:
            sqlite3.Error: Caso ocorra uma falha durante a conexão,
                execução do comando SQL ou confirmação da transação.

        Note:
            A cláusula `IF NOT EXISTS` impede que a tabela seja recriada
            quando sua estrutura já estiver presente no banco.
        """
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

    def store(self, game_id, data: dict):
        """Armazena os dados de uma partida no banco SQLite.

        Estabelece uma conexão com o banco de dados e insere um novo
        registro na tabela `game`, utilizando o identificador da partida
        como chave primária.

        A operação armazena a senha recebida no dicionário `data`
        e inicializa a quantidade de tentativas com zero.

        A instrução SQL utiliza parâmetros posicionais (`?`) para inserir
        os valores, evitando a concatenação direta de dados na consulta.

        Após a inserção, confirma a transação e encerra a conexão.

        Args:
            game_id (str): Identificador único da partida que será
                armazenada na coluna `game_id`.
            data (dict): Dicionário contendo os dados da partida.
                Deve possuir a propriedade `password`, utilizada
                para preencher a coluna correspondente.

        Returns:
            None: A operação realiza a inserção e confirma a transação,
                sem retornar informações ao chamador.

        Raises:
            KeyError: Caso a propriedade `password` não esteja presente
                no dicionário recebido.
            sqlite3.IntegrityError: Caso ocorra uma violação de integridade,
                como a tentativa de inserir um identificador já existente.
            sqlite3.Error: Caso ocorra uma falha durante a conexão,
                execução da instrução SQL ou confirmação da transação.

        Note:
            A operação utiliza `INSERT`, portanto não atualiza
            automaticamente registros existentes.

            A quantidade de tentativas é inicializada com zero,
            independentemente do conteúdo recebido em `data`.
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO game (game_id, password, attempts)
            VALUES (?, ?, ?)
        ''', (game_id, data["password"], 0))

        conn.commit()
        conn.close()

    def retrieve(self, game_id):
        """Recupera os dados de uma partida armazenada no banco SQLite.

        Estabelece uma conexão com o banco de dados e consulta a tabela
        `game` utilizando o identificador informado.

        Quando o registro é encontrado, os campos recuperados são
        organizados em um dicionário Python. Caso contrário, o método
        retorna None.

        Após executar a consulta e recuperar o resultado, encerra
        a conexão com o banco de dados.

        Args:
            game_id (str): Identificador único da partida que será
                consultada na coluna `game_id`.

        Returns:
            dict | None: Dicionário contendo a senha e a quantidade
                de tentativas da partida encontrada.

                Retorna None quando não existe registro associado
                ao identificador informado.

                Estrutura do retorno:

                    {
                        "password": "senha_codificada",
                        "attempts": 0
                    }

        Raises:
            sqlite3.Error: Caso ocorra uma falha durante a conexão,
                execução da consulta SQL ou recuperação dos resultados.

        Note:
            O campo `game_id` é utilizado para localizar o registro,
            mas não é incluído no dicionário retornado.
        """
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
