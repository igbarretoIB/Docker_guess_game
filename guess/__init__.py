
"""Factory da aplicação Flask e ponto de integração dos componentes do backend.

Este módulo é responsável por inicializar e configurar a aplicação Flask,
carregar variáveis de ambiente, selecionar o mecanismo de persistência,
registrar a instrumentação OpenTelemetry e disponibilizar as rotas HTTP.

A função `create_app` implementa o padrão Application Factory, permitindo
criar diferentes instâncias da aplicação para execução, testes e outros
ambientes de configuração.

Os mecanismos de persistência disponíveis são:

    - DynamoDB: armazenamento em banco de dados AWS DynamoDB.
    - SQLite: armazenamento em banco de dados relacional local.
    - PostgreSQL: armazenamento em banco de dados relacional PostgreSQL.
    - Hash: repositório em memória utilizado durante os testes.

Attributes:
    app.db: Repositório de persistência associado à instância Flask.
"""

import pathlib

from flask import Flask, jsonify
from flask_cors import CORS
from opentelemetry.instrumentation.flask import FlaskInstrumentor

from repository import dynamodb, hash, sqlite, postgres


def create_app(config=None):
    """Cria e configura uma instância da aplicação Flask.

    Inicializa a aplicação, carrega as variáveis de ambiente com prefixo
    `FLASK_`, configura o CORS, registra a instrumentação OpenTelemetry,
    seleciona o mecanismo de persistência e registra as rotas HTTP.

    O mecanismo de persistência é selecionado de acordo com a configuração
    `DB_TYPE`. Quando a aplicação está em modo de teste (`TESTING=True`),
    utiliza automaticamente o repositório em memória `HashRepository`.

    Args:
        config (dict | None): Dicionário opcional contendo configurações
            adicionais ou sobrescritas para a aplicação. As configurações
            informadas são aplicadas após o carregamento das variáveis
            de ambiente.

    Returns:
        Flask: Instância da aplicação Flask configurada, contendo o
            repositório de persistência, o blueprint de rotas do jogo
            e a rota de healthcheck.

    Raises:
        Exception: Propaga exceções ocorridas durante a inicialização
            do repositório PostgreSQL.

    Note:
        As variáveis de ambiente iniciadas com `FLASK_` são carregadas
        automaticamente pelo método `from_prefixed_env()`, removendo
        o prefixo ao armazená-las em `app.config`.

        Exemplo:
            FLASK_DB_TYPE=postgres

        A configuração correspondente será disponibilizada como:
            app.config["DB_TYPE"] = "postgres"

        Quando `TESTING=True`, a configuração `DB_TYPE` é ignorada
        e o repositório em memória é utilizado.

    Example:
        >>> app = create_app({"TESTING": True})
        >>> app.config["TESTING"]
        True
    """
    app = Flask(__name__)
    app.config.from_prefixed_env()
    print(app.config)
    CORS(app)

    app.config.update(config or {})

    FlaskInstrumentor().instrument_app(app)

    if app.config.get('TESTING'):
        app.db = hash.HashRepository()
    else:
        db_type = app.config.get('DB_TYPE', 'dynamodb')

        if db_type == 'sqlite':
            path = "{}/db/database.db".format(
                pathlib.Path(__file__).parent.parent.absolute()
            )
            app.db = sqlite.SQLiteRepository(
                app.config.get('DB_PATH', path)
            )

        elif db_type == 'dynamodb':
            db_table_name = app.config.get('DB_TABLE_NAME', 'GameTable')
            app.db = dynamodb.DynamoDBRepository(db_table_name)

        elif db_type == 'postgres':
            db_string = (
                f"dbname={app.config.get('DB_NAME')} "
                f"user={app.config.get('DB_USER')} "
                f"password={app.config.get('DB_PASSWORD')} "
                f"host={app.config.get('DB_HOST')}"
            )

            try:
                app.db = postgres.PostgresRepository(db_string)
            except Exception as e:
                app.logger.error(f"Error connecting to database: {e}")
                raise e

    from .game_routes import game_bp

    app.register_blueprint(game_bp)

    @app.route('/health', methods=['GET'])
    def health():
        """Verifica a disponibilidade da aplicação.

        Returns:
            Response: Resposta JSON contendo o status operacional
                da aplicação.

        Example:
            Resposta HTTP 200:

                {
                    "status": "ok"
                }
        """
        return jsonify({'status': 'ok'})

    return app
