"""Ponto de entrada da aplicação Flask.

Este módulo inicializa a aplicação Guess Game utilizando o padrão
Application Factory e disponibiliza o servidor de desenvolvimento
Flask para execução local.

A aplicação é criada por meio da função ``create_app()``, definida
no pacote ``guess``.

Example:
    Executar a aplicação localmente:

        python run.py

    A aplicação será disponibilizada no endereço padrão
    http://127.0.0.1:5000.
"""

from guess import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
