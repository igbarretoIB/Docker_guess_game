# ============================================================
# ESTÁGIO 1 — CONSTRUÇÃO DA APLICAÇÃO REACT
# ============================================================

# Define a imagem base utilizada para construir o frontend.

# node:18.17.0-alpine significa:
# - node: imagem oficial que contém o Node.js.
# - 18.17.0: versão específica do Node.js.
# - alpine: variante baseada no Alpine Linux, uma distribuição
#   Linux compacta e com tamanho reduzido.

# AS builder atribui o nome "builder" a este estágio.
# Esse nome permite referenciar seus arquivos posteriormente
# em outros estágios utilizando a instrução COPY --from.

FROM node:18.17.0-alpine AS builder


# ============================================================
# 1. DIRETÓRIO DE TRABALHO
# ============================================================

# Define /app como diretório de trabalho dentro do container.

# Todos os comandos subsequentes que utilizarem caminhos
# relativos serão executados considerando esse diretório.

# Caso o diretório não exista, o Docker o cria automaticamente.

WORKDIR /app


# ============================================================
# 2. CÓPIA DOS ARQUIVOS DE DEPENDÊNCIAS
# ============================================================

# Copia os arquivos package.json e package-lock.json
# do contexto de build para o diretório /app.

# package.json:
# Contém informações do projeto, scripts disponíveis,
# dependências e dependências de desenvolvimento.

# package-lock.json:
# Registra as versões exatas das dependências instaladas,
# incluindo suas dependências transitivas.

# Copiar esses arquivos separadamente permite aproveitar
# o cache de camadas do Docker.

# Assim, alterações apenas no código-fonte não exigem
# necessariamente uma nova instalação das dependências.

COPY package.json package-lock.json ./


# ============================================================
# 3. INSTALAÇÃO DAS DEPENDÊNCIAS
# ============================================================

# Instala as dependências declaradas no package-lock.json.

# npm ci:
# - Instala exatamente as versões registradas no lockfile.
# - Não atualiza o package-lock.json.
# - Remove previamente a pasta node_modules, se existente.
# - É indicado para builds automatizados e ambientes CI/CD.

# Essa abordagem oferece maior reprodutibilidade do ambiente
# de construção da aplicação.

RUN npm ci


# ============================================================
# 4. CÓPIA DO CÓDIGO-FONTE
# ============================================================

# Copia os arquivos e diretórios do contexto de build
# para dentro do diretório /app.

# Isso inclui o código React, componentes, páginas,
# arquivos de configuração, imagens, estilos e demais
# recursos necessários para compilar o frontend.

# O ponto "." representa o diretório atual do contexto
# de construção da imagem.

COPY . .


# ============================================================
# 5. ARGUMENTO DE CONSTRUÇÃO
# ============================================================

# Declara um argumento que pode receber um valor durante
# a construção da imagem Docker.

# ARG:
# Define uma variável disponível durante o processo de build.

# REACT_APP_BACKEND_URL:
# Representa a URL base do backend que poderá ser utilizada
# pelo código React durante a compilação.

# O valor padrão é uma string vazia.

# O argumento pode ser informado no Docker Compose
# ou diretamente no comando docker build.

ARG REACT_APP_BACKEND_URL=""


# ============================================================
# 6. VARIÁVEL DE AMBIENTE PARA A COMPILAÇÃO
# ============================================================

# Transforma o argumento de construção em uma variável
# de ambiente disponível para o processo de build.

# O React poderá acessar essa variável durante a compilação
# utilizando process.env.REACT_APP_BACKEND_URL.

# IMPORTANTE:
# Em aplicações React tradicionais criadas com Create React App,
# variáveis REACT_APP_* são incorporadas aos arquivos JavaScript
# durante o processo de build.

# Portanto, alterar essa variável no container Nginx depois
# da compilação não modifica automaticamente os arquivos
# JavaScript já gerados.

ENV REACT_APP_BACKEND_URL=${REACT_APP_BACKEND_URL}


# ============================================================
# 7. COMPILAÇÃO DO FRONTEND
# ============================================================

# Executa o script build definido no package.json.

# npm run build:
# - Compila os componentes React.
# - Processa JavaScript e CSS.
# - Resolve os módulos e dependências.
# - Otimiza os arquivos para produção.
# - Gera os arquivos estáticos da aplicação.

# Em projetos Create React App, o resultado normalmente
# é armazenado no diretório /app/build.

# Esse diretório será utilizado no segundo estágio.

RUN npm run build


# ============================================================
# ESTÁGIO 2 — SERVIDOR WEB NGINX
# ============================================================

# Inicia um novo estágio utilizando a imagem oficial Nginx.

# nginx:1.28-alpine significa:
# - nginx: servidor web Nginx.
# - 1.28: versão principal/secundária do Nginx.
# - alpine: variante baseada no Alpine Linux.

# IMPORTANTE:
# Este estágio começa a partir de uma imagem independente.
# Ele não herda automaticamente os arquivos, dependências
# ou ferramentas instalados no estágio builder.

# Apenas os arquivos explicitamente copiados serão
# transferidos entre os estágios.

FROM nginx:1.28-alpine


# ============================================================
# 8. LIMPEZA DO DIRETÓRIO PADRÃO DO NGINX
# ============================================================

# Remove todos os arquivos e diretórios existentes
# no diretório padrão utilizado pelo Nginx para servir
# conteúdo estático.

# /usr/share/nginx/html:
# Diretório padrão onde o Nginx procura os arquivos
# que serão disponibilizados aos usuários.

# A limpeza evita que arquivos da página padrão do Nginx
# sejam exibidos juntamente com a aplicação React.

RUN rm -rf /usr/share/nginx/html/*


# ============================================================
# 9. TRANSFERÊNCIA DOS ARQUIVOS COMPILADOS
# ============================================================

# Copia os arquivos gerados no estágio builder para
# o diretório público do Nginx.

# --from=builder:
# Identifica o estágio de origem dos arquivos.

# /app/build:
# Diretório onde o React gerou os arquivos compilados.

# /usr/share/nginx/html:
# Diretório onde o Nginx disponibilizará os arquivos
# estáticos aos navegadores.

# Dessa forma, apenas os arquivos finais da aplicação
# são transferidos para a imagem de produção.

COPY --from=builder /app/build /usr/share/nginx/html


# ============================================================
# 10. CONFIGURAÇÃO PERSONALIZADA DO NGINX
# ============================================================

# Copia o arquivo default.conf do contexto de build
# para o diretório de configurações do Nginx.

# /etc/nginx/conf.d/default.conf:
# Caminho padrão utilizado pela imagem oficial do Nginx
# para armazenar configurações de servidores virtuais.

# Esse arquivo permite personalizar o comportamento do Nginx,
# incluindo:
# - Porta de escuta.
# - Diretório raiz dos arquivos estáticos.
# - Configuração de rotas do React.
# - Encaminhamento de requisições para o backend Flask.
# - Configurações de proxy reverso.

# Neste projeto, essa configuração é importante para permitir
# a comunicação entre o frontend React e o backend Flask.

COPY default.conf /etc/nginx/conf.d/default.conf


# ============================================================
# 11. DOCUMENTAÇÃO DA PORTA DO NGINX
# ============================================================

# Informa que o Nginx utilizará a porta 80 dentro do container.

# Essa é a porta HTTP padrão utilizada pelo servidor web.

# IMPORTANTE:
# EXPOSE apenas documenta a porta utilizada.
# Não publica automaticamente a porta no computador host.

# A publicação externa é configurada no Docker Compose,
# por exemplo:
#
# ports:
#   - "8080:80"
#
# Nesse caso:
# - 8080: porta acessada no computador host.
# - 80: porta utilizada pelo Nginx dentro do container.

EXPOSE 80


# ============================================================
# 12. COMANDO DE INICIALIZAÇÃO DO NGINX
# ============================================================

# Define o comando executado quando o container é iniciado.

# nginx:
# Executa o servidor web Nginx.

# -g:
# Permite fornecer diretivas globais diretamente pela linha
# de comando.

# daemon off:
# Informa ao Nginx que ele deve executar em primeiro plano,
# sem se transformar em um processo em segundo plano.

# Isso é importante no Docker porque o container permanece
# ativo enquanto seu processo principal estiver executando.

# O formato JSON permite executar o processo diretamente,
# sem utilizar um shell intermediário.

CMD ["nginx", "-g", "daemon off;"]