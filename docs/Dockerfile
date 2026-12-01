
# ============================================================
# Estágio 1: Construção da documentação
# ============================================================

FROM python:3.12-slim AS docs-builder

WORKDIR /app

# Instala o Git necessário para o plugin de datas de revisão.
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

# Copia as dependências da aplicação e da documentação.
COPY requirements.txt .
COPY docs/docs-requirements.txt .

# Instala as dependências Python.
RUN pip install --no-cache-dir \
    -r requirements.txt \
    -r docs-requirements.txt

# Copia a configuração do MkDocs.
COPY docs/mkdocs.yml ./mkdocs.yml

# Copia os arquivos da documentação.
COPY docs/ ./docs/

# Copia os módulos utilizados pela documentação.
COPY guess/ ./guess/
COPY repository/ ./repository/

# Disponibiliza o histórico Git para o plugin de revisão.
COPY .git/ ./.git/

# Gera o site estático.
RUN mkdocs build --clean


# ============================================================
# Estágio 2: Publicação da documentação com NGINX
# ============================================================

FROM nginx:1.28-alpine AS docs-server

# Remove a página padrão do NGINX.
RUN rm -rf /usr/share/nginx/html/*

# Copia o site estático gerado no estágio anterior.
COPY --from=docs-builder /app/site/ /usr/share/nginx/html/

# Copia a configuração personalizada do NGINX.
COPY docs/docs-nginx.conf /etc/nginx/conf.d/default.conf

# Expõe a porta HTTP do container.
EXPOSE 80

# Inicia o NGINX em primeiro plano.
CMD ["nginx", "-g", "daemon off;"]
