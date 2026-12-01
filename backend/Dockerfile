# ============================================================
# 1. IMAGEM BASE Backend
# ============================================================

# Define a imagem oficial do Python que será utilizada como
# base para a construção da imagem Docker.

# python:3.12-slim significa:
# - python: imagem oficial que já contém o interpretador Python.
# - 3.12: versão principal e secundária do Python.
# - slim: variante reduzida, contendo menos pacotes e ferramentas
#   do sistema operacional do que a imagem convencional.

# A variante slim reduz o tamanho da imagem final, diminuindo
# o espaço de armazenamento e o tempo de transferência.

FROM python:3.12-slim


# ============================================================
# 2. VARIÁVEIS DE AMBIENTE
# ============================================================

# Impede que o Python gere arquivos .pyc (bytecode compilado)
# durante a execução da aplicação.

# Isso evita a criação de arquivos desnecessários dentro
# do container e mantém a estrutura da aplicação mais limpa.

ENV PYTHONDONTWRITEBYTECODE=1


# Impede que a saída do Python seja armazenada em buffer.

# Com essa configuração, mensagens de print(), logs e erros
# são enviados diretamente para a saída padrão do container.

# Isso facilita o acompanhamento dos logs utilizando:
# docker logs
# docker compose logs

ENV PYTHONUNBUFFERED=1


# ============================================================
# 3. DIRETÓRIO DE TRABALHO
# ============================================================

# Define /app como diretório de trabalho dentro do container.

# Todas as instruções subsequentes que utilizarem caminhos
# relativos serão executadas considerando esse diretório.

# Caso /app ainda não exista, o Docker o cria automaticamente.

# A estrutura interna da aplicação será organizada a partir
# desse diretório.

WORKDIR /app


# ============================================================
# 4. CÓPIA DO ARQUIVO DE DEPENDÊNCIAS
# ============================================================

# Copia o arquivo requirements.txt do contexto de build
# para o diretório /app dentro da imagem.

# Esse arquivo contém as bibliotecas Python necessárias
# para executar o backend, como Flask, Flask-CORS,
# bibliotecas de acesso ao banco de dados e outras dependências.

# O Dockerfile copia esse arquivo separadamente antes
# de copiar o restante do código-fonte.

# Isso permite aproveitar o cache de camadas do Docker:
# se o requirements.txt não mudar, a instalação das
# dependências poderá ser reutilizada em builds posteriores.

COPY requirements.txt .


# ============================================================
# 5. INSTALAÇÃO DAS DEPENDÊNCIAS
# ============================================================

# Atualiza o gerenciador de pacotes pip para uma versão
# mais recente disponível no momento da construção da imagem.

# --no-cache-dir impede que o pip mantenha seu cache local,
# reduzindo o espaço ocupado pela instalação.

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Explicação:
#
# RUN:
# Executa comandos durante a construção da imagem Docker.
#
# pip install --upgrade pip:
# Atualiza o gerenciador de pacotes Python.
#
# &&:
# Executa o segundo comando somente se o primeiro terminar
# com sucesso.
#
# pip install -r requirements.txt:
# Instala todas as bibliotecas e respectivas versões
# declaradas no arquivo requirements.txt.


# ============================================================
# 6. CÓPIA DOS ARQUIVOS DA APLICAÇÃO
# ============================================================

# Copia o arquivo run.py para /app.

# Esse arquivo é utilizado como ponto de entrada da aplicação
# Flask e permite que o Flask identifique e carregue a aplicação.

COPY run.py .


# Copia todo o diretório guess/ para /app/guess/.

# Esse diretório contém os componentes principais da aplicação
# Flask, como inicialização da aplicação, rotas, configurações
# e demais módulos relacionados à lógica do backend.

COPY guess/ ./guess/


# Copia todo o diretório repository/ para /app/repository/.

# Esse diretório contém os componentes responsáveis pelo acesso
# e pela persistência dos dados.

# Pode incluir módulos de conexão com o banco de dados,
# operações CRUD e implementação dos repositórios.

COPY repository/ ./repository/


# ============================================================
# 7. DOCUMENTAÇÃO DA PORTA DA APLICAÇÃO
# ============================================================

# Informa que a aplicação utiliza a porta 5000 dentro
# do container Docker.

# Essa é a porta na qual o servidor Flask ficará disponível.

# IMPORTANTE:
# EXPOSE é uma instrução de documentação da imagem.
# Ela não publica automaticamente a porta no computador host.

# No Docker Compose, a comunicação com outros containers
# ocorre pela rede interna utilizando o nome do serviço
# e a porta configurada.

EXPOSE 5000


# ============================================================
# 8. COMANDO DE INICIALIZAÇÃO
# ============================================================

# Define o comando padrão executado quando o container
# é iniciado.

# O comando utiliza o Flask CLI para carregar e executar
# a aplicação definida em run.py.

# Parâmetros:
#
# flask:
# Executa a interface de linha de comando do Flask.
#
# --app run.py:
# Informa ao Flask qual arquivo deve ser utilizado
# para localizar a aplicação.
#
# run:
# Inicia o servidor de desenvolvimento integrado do Flask.
#
# --host=0.0.0.0:
# Faz o servidor escutar em todas as interfaces de rede
# disponíveis dentro do container.
#
# --port=5000:
# Define a porta TCP 5000 para receber as requisições.

# A notação JSON utiliza um array de argumentos, permitindo
# que o processo Flask seja iniciado diretamente, sem
# a necessidade de um shell intermediário.

CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]