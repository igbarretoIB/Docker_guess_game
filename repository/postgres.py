
"""Adaptador de persistência para PostgreSQL utilizando psycopg2.

Este módulo implementa a integração entre a aplicação e um banco de dados
PostgreSQL por meio da biblioteca psycopg2.

A classe `PostgresRepository` implementa a interface abstrata `Repository`,
abstraindo as operações SQL utilizadas para armazenar e recuperar os dados
das partidas.

Durante sua inicialização, estabelece uma conexão com o banco de dados
e verifica a existência da tabela `game`, criando-a automaticamente
quando necessário.

As operações de leitura e escrita utilizam instruções SQL parametrizadas,
reduzindo os riscos de SQL Injection.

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

Dependencies:
    psycopg2: Adaptador PostgreSQL para Python, responsável por estabelecer
        conexões e executar comandos SQL.
    Repository: Interface abstrata que define o contrato das operações
        de persistência.
"""

import psycopg2

from .entities import Repository


class PostgresRepository(Repository):
    """Implementa as operações de persistência utilizando PostgreSQL.

    Esta classe fornece uma implementação concreta da interface
    `Repository`, utilizando PostgreSQL como mecanismo de armazenamento
    dos dados das partidas.

    A conexão com o banco é estabelecida durante a inicialização
    da instância. Em seguida, o método `_create_game_table()` verifica
    e cria a estrutura necessária para armazenar os registros.

    Os métodos de armazenamento e recuperação utilizam cursores
    do psycopg2 para executar instruções SQL parametrizadas.

    Attributes:
        db_string (str): String de conexão contendo os parâmetros
            necessários para acessar o banco PostgreSQL.
        conn (psycopg2.extensions.connection): Objeto de conexão
            utilizado para executar operações SQL e controlar transações.

    Example:
        >>> repository = PostgresRepository(
        ...     "dbname=games user=postgres password=secret host=localhost"
        ... )
        >>> repository.db_string
        'dbname=games user=postgres password=secret host=localhost'
    """

    def __init__(self, db_string):
        """Inicializa o repositório e estabelece a conexão PostgreSQL.

        Armazena a string de conexão, estabelece uma conexão com o banco
        PostgreSQL e executa a criação da tabela `game`, caso ela ainda
        não exista.

        Args:
            db_string (str): String de conexão PostgreSQL contendo
                informações como nome do banco, usuário, senha e host.

        Returns:
            None: O construtor inicializa a conexão e prepara a estrutura
                necessária para as operações de persistência.

        Raises:
            psycopg2.OperationalError: Caso ocorra uma falha ao estabelecer
                a conexão com o banco de dados.
            psycopg2.Error: Caso ocorra uma falha durante a inicialização
                da estrutura da tabela.

        Note:
            A conexão permanece aberta durante a vida útil da instância.
            O encerramento deve ser realizado explicitamente por meio
            do fechamento da conexão.
        """
        self.db_string = db_string
        self.conn = psycopg2.connect(self.db_string)
        self._create_game_table()

    def _create_game_table(self):
        """Cria a tabela de partidas caso ela ainda não exista.

        Executa uma instrução SQL `CREATE TABLE IF NOT EXISTS` para
        garantir que a tabela `game` esteja disponível no banco de dados.

        A tabela possui três colunas:

            - game_id: Identificador único da partida e chave primária.
            - password: Senha codificada associada à partida.
            - attempts: Quantidade de tentativas registradas.

        Após a execução do comando SQL, confirma a transação utilizando
        `commit()`.

        Returns:
            None: O método cria a estrutura da tabela sem retornar
                informações ao chamador.

        Raises:
            psycopg2.Error: Caso ocorra uma falha na execução do comando
                SQL ou na confirmação da transação.

        Note:
            O método utiliza a conexão armazenada no atributo `conn`.
            A tabela somente é criada quando ainda não existe no banco.
        """
        conn = self.conn
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS game (
                game_id TEXT PRIMARY KEY,
                password TEXT,
                attempts INTEGER
            )
        ''')

        conn.commit()

    def store(self, game_id, data: dict):
        """Armazena os dados de uma partida no PostgreSQL.

        Insere um novo registro na tabela `game`, utilizando o identificador
        da partida como chave primária e armazenando sua senha e a quantidade
        inicial de tentativas.

        A operação utiliza parâmetros SQL para inserir os valores,
        evitando a concatenação direta de dados na instrução SQL.

        Após a inserção, confirma a transação utilizando `commit()`.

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
            psycopg2.IntegrityError: Caso ocorra uma violação de integridade,
                como a tentativa de inserir um identificador já existente.
            psycopg2.Error: Caso ocorra uma falha durante a execução
                ou confirmação da instrução SQL.

        Note:
            A quantidade de tentativas é inicializada com zero,
            independentemente do conteúdo recebido em `data`.

            O método realiza uma operação INSERT, portanto não atualiza
            automaticamente registros existentes.
        """
        conn = self.conn
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO game (game_id, password, attempts)
            VALUES (%s, %s, %s)
        ''', (game_id, data["password"], 0))

        conn.commit()

    def retrieve(self, game_id):
        """Recupera os dados de uma partida armazenada no PostgreSQL.

        Consulta a tabela `game` utilizando o identificador informado
        e recupera os campos `game_id`, `password` e `attempts`.

        Quando o registro é encontrado, os dados são organizados em
        um dicionário Python. Caso contrário, o método retorna None.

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
            psycopg2.Error: Caso ocorra uma falha durante a execução
                da consulta SQL ou recuperação dos resultados.

        Note:
            A consulta utiliza parâmetros SQL para evitar a inserção
            direta de valores na instrução SQL.

            O campo `game_id` é utilizado somente para localizar
            o registro e não é incluído no dicionário retornado.
        """
        conn = self.conn
        cursor = conn.cursor()

        cursor.execute('''
            SELECT game_id, password, attempts
            FROM game
            WHERE game_id = %s
        ''', (game_id,))

        result = cursor.fetchone()

        if result:
            game_id, password, attempts = result

            return {
                "password": password,
                "attempts": attempts
            }

        return None
