# Testes da Aplicação

## 1. Introdução

Os testes de software são procedimentos utilizados para verificar se uma aplicação funciona conforme o comportamento esperado, identificar falhas e reduzir o risco de problemas durante o desenvolvimento e a utilização do sistema.

No projeto **Guess Game**, os testes automatizados estão organizados em três áreas:

- **Backend:** desenvolvido em Python com Flask, testado utilizando Pytest.
- **Frontend:** desenvolvido com React e TypeScript, testado utilizando Jest e React Testing Library.
- **Aplicação integrada:** testada utilizando Cypress, por meio de testes end-to-end (E2E).

Cada ferramenta verifica uma parte diferente da aplicação. O Pytest testa o comportamento dos endpoints Flask, o Jest verifica componentes e interações do frontend, e o Cypress automatiza fluxos de utilização no navegador.

É importante diferenciar a estratégia geral de testes das funcionalidades efetivamente cobertas pelos arquivos existentes. O projeto possui uma estrutura inicial de testes automatizados, mas ainda existem componentes, cenários e integrações que não possuem testes específicos.

## 2. Objetivos dos testes

Os testes automatizados têm como principais objetivos:

1. **Verificar funcionalidades:** confirmar que as operações implementadas apresentam os resultados esperados.
2. **Validar regras de negócio:** verificar o processamento das informações recebidas pela aplicação.
3. **Identificar regressões:** detectar alterações que comprometem comportamentos anteriormente funcionais.
4. **Verificar a comunicação:** avaliar se os componentes conseguem trocar informações corretamente.
5. **Validar a interface:** verificar se os componentes React apresentam e atualizam as informações esperadas.
6. **Reduzir falhas:** identificar problemas durante o desenvolvimento.
7. **Facilitar a manutenção:** permitir alterações no código com maior segurança.

No Guess Game, esses objetivos são atendidos parcialmente pelos testes existentes. A cobertura atual concentra-se na criação de partidas, no envio de palpites, na navegação básica e em um fluxo de utilização do jogo.

---

## 3. Estratégia geral de testes

O projeto utiliza três ferramentas principais:

| Camada | Ferramenta | Responsabilidade |
|---|---|---|
| Backend | Pytest | Testar endpoints e comportamentos da aplicação Flask |
| Frontend | Jest + React Testing Library | Testar renderização e interações dos componentes React |
| Aplicação integrada | Cypress | Automatizar fluxos de utilização pelo navegador |

A organização pode ser representada pela seguinte estrutura:

```mermaid
flowchart TD
    A["Estratégia de testes do Guess Game"]
    A --> B["Backend"]
    A --> C["Frontend"]
    A --> D["Aplicação integrada"]

    B --> E["Pytest"]
    E --> F["Cliente de testes Flask"]
    F --> G["Endpoints e persistência em memória"]

    C --> H["Jest"]
    H --> I["React Testing Library"]
    I --> J["Componentes e interações"]
    J --> K["Fetch simulado com jest-fetch-mock"]

    D --> L["Cypress"]
    L --> M["Navegador"]
    M --> N["Frontend + NGINX + Backend"]
```

### 3.1. Relação com a pirâmide de testes

A pirâmide de testes é um modelo conceitual que recomenda diferentes níveis de verificação:

- Testes menores e mais isolados devem formar a maior parte da suíte.
- Testes de integração verificam a comunicação entre componentes.
- Testes end-to-end verificam fluxos completos, geralmente em menor quantidade.

O Guess Game possui testes distribuídos entre esses níveis, mas não implementa uma pirâmide completa.

O Pytest utiliza o cliente de testes Flask para verificar endpoints sem iniciar um servidor externo. O Jest testa componentes React com respostas HTTP simuladas. O Cypress percorre fluxos no navegador.

**Importante:** não se deve afirmar que todas as camadas possuem cobertura abrangente. A existência de ferramentas de teste não significa que todos os módulos, componentes e cenários estejam cobertos.

---

## 4. Testes do backend — Pytest

O backend é desenvolvido com Flask e possui testes automatizados no diretório `tests/`.

Estrutura:

```text
Kubernetes_guess_game/
├── guess/
│   ├── __init__.py
│   ├── game_routes.py
│   └── discover.py
│
├── repository/
│   ├── entities.py
│   ├── hash.py
│   ├── sqlite.py
│   ├── postgres.py
│   └── dynamodb.py
│
└── tests/
    └── test_app.py
```

O arquivo `tests/test_app.py` contém três funções de teste:

| Teste | O que verifica |
|---|---|
| `test_create_game` | Criação de uma partida e retorno do identificador |
| `test_guess` | Palpite correto, palpite incorreto e partida inexistente no `HashRepository` |
| `test_app_does_not_print_database_password` | A senha configurada não é impressa durante a criação da aplicação |

A função `test_guess` reúne três cenários. Não existe teste dedicado ao
retorno `None` do repositório.

### 4.1. Fixture `client`

O arquivo utiliza uma fixture do Pytest para preparar a aplicação Flask:

```python
import pytest
from guess import create_app


@pytest.fixture
def client():
    app = create_app({'TESTING': True})

    with app.test_client() as client:
        yield client
```

A fixture realiza três operações:

1. Cria uma instância da aplicação por meio de `create_app`.
2. Ativa o modo de teste com `TESTING=True`.
3. Disponibiliza o cliente HTTP de testes do Flask.

O `app.test_client()` permite executar requisições HTTP diretamente na aplicação, sem iniciar um servidor web externo.

Como a aplicação utiliza `TESTING=True`, a fábrica `create_app` seleciona o `HashRepository`, que mantém os dados em memória.

Consequentemente, esses testes não verificam a integração real com PostgreSQL, SQLite ou DynamoDB.

### 4.2. Teste de criação de partida

A função `test_create_game` verifica o endpoint:

```http
POST /create
```

Trecho do teste:

```python
def test_create_game(client):
    response = client.post(
        '/create',
        json={'password': 'testpassword'}
    )

    assert response.status_code == 200

    data = response.get_json()

    assert 'game_id' in data
    assert len(data['game_id']) == 8
```

O teste:

1. Envia uma senha em formato JSON.
2. Verifica se a resposta possui status HTTP 200.
3. Converte o corpo da resposta para um objeto Python.
4. Verifica se a propriedade `game_id` existe.
5. Confirma que o identificador possui oito caracteres.

### 4.3. Teste de envio de palpites

A função `test_guess` verifica o endpoint:

```http
POST /guess/<game_id>
```

Ela cria uma partida antes de executar os cenários de verificação.

Os três cenários são:

| Cenário | Requisição | Resultado esperado |
|---|---|---|
| Palpite correto | Senha igual à cadastrada | HTTP 200 e `Correct` |
| Palpite incorreto | Senha diferente | HTTP 200 e mensagem iniciada por `Incorrect` |
| Partida inexistente | Identificador não cadastrado | HTTP 404 |

Trecho do teste:

```python
# Cria uma partida
create_response = client.post(
    '/create',
    json={'password': 'test'}
)

game_id = create_response.get_json()['game_id']

# Palpite correto
guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'test'}
)

assert guess_response.status_code == 200
assert guess_response.get_json()['result'] == "Correct"

# Palpite incorreto
wrong_guess_response = client.post(
    f'/guess/{game_id}',
    json={'guess': 'wrong'}
)

assert wrong_guess_response.status_code == 200
assert wrong_guess_response.get_json()['result'].startswith("Incorrect")

# Partida inexistente
wrong_game_id = client.post(
    '/guess/xxxxxx',
    json={'guess': 'test'}
)

assert wrong_game_id.status_code == 404
```

Os três cenários — palpite correto, palpite incorreto e identificador de partida inexistente — estão agrupados na própria função `test_guess`.

O cenário de partida inexistente utiliza o `HashRepository` selecionado no modo de teste. Ele não simula o comportamento de um repositório que retorna `None`.

### 4.4. Limitações dos testes atuais do backend

A suíte atual não possui testes específicos para:

- Funções internas de `guess/discover.py`.
- Comparação de palavras em diferentes situações.
- Cada implementação de repositório.
- Persistência real no PostgreSQL.
- Persistência no SQLite.
- Integração com DynamoDB.
- Dados JSON ausentes ou inválidos.
- Falhas de conexão com o banco.
- Inicialização com configurações incorretas.
- Endpoint `/health`.
- O caso em que `repository.retrieve()` retorna `None`.

Também não há, na estrutura atual, um arquivo `conftest.py` ou uma suíte separada de testes unitários para a lógica de negócio.

A implementação atual de `/guess/<game_id>` também não trata explicitamente o caso em que `repository.retrieve()` retorna `None`: o código acessa `data['password']` e captura `KeyError`, mas não trata `TypeError`. Portanto, esse caso não deve ser descrito como um comportamento validado nem como um teste existente.

A documentação específica está em:

- [Testes do Backend](backend.md)
- [Pytest](pytest.md)

---

## 5. Testes do frontend — Jest e React Testing Library

O frontend utiliza Jest e React Testing Library para verificar a interface desenvolvida com React.

A estrutura real dos testes é:

```text
frontend/
└── src/
    ├── App.test.tsx
    ├── setupTests.ts
    ├── components/
    │   └── Breaker.test.tsx
    └── mocks/
        └── handlers.ts
```

Existem dois arquivos de teste:

- `App.test.tsx`
- `components/Breaker.test.tsx`

### 5.1. Testes do App.tsx

O arquivo `App.test.tsx` verifica a presença dos links de navegação da aplicação.

Os três testes são:

| Teste | Verificação |
|---|---|
| `renders home link` | Presença do link Home |
| `renders maker link` | Presença do link Maker |
| `renders breaker link` | Presença do link Breaker |

Exemplo:

```tsx
import { render, screen } from '@testing-library/react';
import App from './App';
import React from 'react';

test('renders home link', () => {
    render(<App />);

    const homeLink = screen.getByText(/Home/i);

    expect(homeLink).toBeInTheDocument();
});
```

O `render()` monta o componente para o teste.

O `screen.getByText()` procura um elemento pelo texto apresentado na interface.

O `toBeInTheDocument()` verifica se o elemento está presente no documento.

**Limitação:** esses testes verificam a presença dos links, mas não verificam diretamente se cada link navega para a rota correta.

### 5.2. Testes do Breaker.tsx

O arquivo `Breaker.test.tsx` possui três testes:

| Teste | Verificação |
|---|---|
| `renders Breaker component` | Renderização do componente |
| `submits guess and displays result` | Envio de palpite e apresentação do resultado correto |
| `handles 404 error when game is not found` | Tratamento da resposta HTTP 404 |

O primeiro teste verifica a presença do título:

```tsx
test('renders Breaker component', () => {
    render(<Breaker />);

    const breakerComponent = screen.getByText(/Guess the Word/i);

    expect(breakerComponent).toBeInTheDocument();
});
```

O segundo simula uma resposta bem-sucedida:

```tsx
fetch.mockResponseOnce(
    JSON.stringify({ result: 'Correct' })
);
```

Em seguida, preenche os campos do formulário, envia o palpite e verifica a apresentação do resultado.

O terceiro simula uma resposta HTTP 404:

```tsx
fetch.mockResponseOnce(
    JSON.stringify({ error: 'Game not found' }),
    { status: 404 }
);
```

O teste verifica se a mensagem `Game not found` é apresentada.

### 5.3. Simulação de requisições com jest-fetch-mock

O componente Breaker realiza chamadas HTTP por meio de `fetch`.

Para não depender de um backend Flask em execução durante os testes, o projeto utiliza `jest-fetch-mock`.

A preparação está em `setupTests.ts`:

```tsx
import '@testing-library/jest-dom';
import fetchMock from 'jest-fetch-mock';

fetchMock.enableMocks();

global.fetch = require('jest-fetch-mock');

beforeEach(() => {
    fetchMock.enableMocks();
    fetchMock.doMock();
});
```

O `fetchMock` permite configurar respostas simuladas para as chamadas HTTP.

Isso permite verificar o comportamento do componente diante de respostas específicas sem acessar a API real.

É importante lembrar que uma resposta simulada não comprova que o endpoint Flask esteja funcionando.

### 5.4. Configuração do Jest

O arquivo `frontend/jest.config.ts` configura a execução dos testes.

Entre os parâmetros efetivamente definidos estão:

| Parâmetro | Valor | Finalidade |
|---|---|---|
| `clearMocks` | `true` | Limpa chamadas e resultados de mocks entre testes |
| `collectCoverage` | `true` | Habilita coleta de cobertura |
| `coverageDirectory` | `coverage` | Diretório de saída dos relatórios |
| `coverageProvider` | `v8` | Provedor utilizado para instrumentação |
| `resetMocks` | `false` | Não reinicia automaticamente as implementações dos mocks |
| `setupFilesAfterEnv` | `./src/setupTests.ts` | Carrega a preparação do ambiente de testes |

O projeto habilita a coleta de cobertura, mas não define um limite mínimo de cobertura por meio de `coverageThreshold`.

Também não define `collectCoverageFrom` explicitamente. Portanto, a configuração não estabelece uma lista personalizada de arquivos que devem obrigatoriamente participar da cobertura.

### 5.5. Limitações dos testes atuais do frontend

A suíte atual não possui:

- `Maker.test.tsx`.
- Testes específicos para o componente Home.
- Testes das rotas e da navegação efetiva.
- Testes para todos os estados e eventos dos componentes.
- Testes específicos para falhas de rede.
- Testes para respostas HTTP diferentes de 404.
- Testes específicos para o tratamento do timeout de criação de partidas.

O arquivo `mocks/handlers.ts` existe, mas seus exemplos de handlers MSW estão comentados. Portanto, MSW não está configurado como mecanismo ativo de simulação nas suítes atuais.

A documentação específica está em:

- [Jest — Testes do Frontend](jest.md)

---

## 6. Testes end-to-end — Cypress

O Cypress é utilizado para automatizar interações no navegador e verificar fluxos completos da aplicação.

O projeto possui um arquivo de testes E2E:

```text
frontend/
└── cypress/
    ├── e2e/
    │   └── fulltest.cy.ts
    ├── fixtures/
    │   └── example.json
    └── support/
        ├── commands.ts
        └── e2e.ts
```

O arquivo `fulltest.cy.ts` contém dois cenários de teste, definidos por `it()`.

### 6.1. Cenário Full Program

O teste `Full Program` executa um fluxo que envolve criação de partida e envio de palpites.

As etapas são:

1. Acessa a página inicial.
2. Verifica a presença do título `Welcome to the Guess Word Game`.
3. Clica no link `Create a Game`.
4. Verifica a navegação para `/maker`.
5. Gera uma senha aleatória.
6. Preenche o formulário de criação.
7. Intercepta uma requisição POST.
8. Envia o formulário.
9. Captura o identificador da partida.
10. Navega para `/breaker`.
11. Preenche o identificador da partida.
12. Envia a senha correta.
13. Verifica o resultado `Correct`.
14. Envia um palpite maior que a palavra secreta.
15. Verifica a mensagem `Incorrect. Guess is too long`.

Esse cenário percorre as principais telas e operações do jogo.

### 6.2. Cenário Same URL Post

O segundo cenário verifica a origem da URL utilizada pelo frontend durante uma requisição POST.

O teste:

1. Abre a aplicação.
2. Navega para Maker.
3. Preenche uma senha aleatória.
4. Intercepta a requisição POST.
5. Obtém a origem da URL da requisição.
6. Compara essa origem com `Cypress.config('baseUrl')`.
7. Verifica se o identificador da partida foi apresentado.

O objetivo é verificar se a chamada realizada pelo frontend utiliza a mesma origem configurada como URL-base do Cypress.

### 6.3. Configuração do Cypress

O arquivo principal de configuração está localizado em:

```text
frontend/cypress.config.ts
```

Seu conteúdo é:

```typescript
import { defineConfig } from "cypress";

export default defineConfig({
    e2e: {
        setupNodeEvents(on, config) {
            // implement node event listeners here
        },
    },
});
```

Essa configuração declara a seção `e2e` e disponibiliza o ponto de extensão `setupNodeEvents`.

Entretanto, ela não define `baseUrl`.

Isso é importante porque os testes utilizam:

```typescript
cy.visit('');
```

E também:

```typescript
Cypress.config('baseUrl');
```

O Cypress precisa receber uma URL-base para que `cy.visit('')` consiga acessar a aplicação.

No projeto, a aplicação frontend disponibilizada pelo Docker Compose utiliza:

```text
http://localhost:8080
```

Uma forma de executar os testes informando a URL-base é:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

Também é possível configurar `baseUrl` diretamente no arquivo principal `cypress.config.ts`.

### 6.4. Arquivo de configuração adicional

Existe ainda um arquivo:

```text
frontend/cypress/cypress.config.js
```

Ele contém uma configuração antiga com:

```javascript
baseUrl: 'http://localhost:30300'
```

Esse arquivo está dentro do diretório `cypress/`, enquanto a configuração principal está na raiz de `frontend/`.

O arquivo principal reconhecido pela estrutura atual é `frontend/cypress.config.ts`. O arquivo aninhado não deve ser tratado como se substituísse automaticamente a configuração principal.

A presença dos dois arquivos pode gerar confusão e merece uma revisão futura para evitar configurações obsoletas.

### 6.5. Observação sobre a validação de URL

No cenário `Full Program`, a comparação da origem da requisição com `baseUrl` está dentro de um bloco `try/catch` que captura o erro da asserção.

Isso significa que uma falha nessa comparação pode ser registrada no log sem necessariamente reprovar o teste.

No cenário `Same URL Post`, a comparação é realizada sem esse tratamento, de modo que uma divergência pode reprovar o teste.

Essa diferença deve ser considerada ao interpretar os resultados da suíte.

### 6.6. Limitações dos testes E2E

A suíte atual possui apenas um arquivo e dois cenários.

Ela não possui testes específicos para:

- Acesso direto a todas as rotas.
- Tela de erro ou rota inexistente.
- Falhas de rede.
- Respostas HTTP 500.
- Comportamento do formulário Maker diante de timeout.
- Reinicialização ou indisponibilidade do banco de dados.
- Testes independentes para todos os cenários de criação e participação.
- Testes específicos de responsividade.

Os diretórios `fixtures/` e `support/` existem, mas os arquivos presentes são essencialmente os exemplos padrão do Cypress. O fluxo principal está implementado diretamente em `fulltest.cy.ts`.

A documentação específica está em:

- [Cypress — Testes End-to-End](cypress.md)

---

## 7. Comparação entre as ferramentas

As ferramentas utilizadas possuem responsabilidades diferentes.

| Característica | Pytest | Jest | Cypress |
|---|---|---|---|
| Linguagem | Python | JavaScript/TypeScript | JavaScript/TypeScript |
| Camada principal | Backend | Frontend | Aplicação integrada |
| Ambiente | Python | Ambiente de testes JavaScript | Navegador |
| Testa endpoints Flask | Sim | Não diretamente | Pode verificar pelo fluxo HTTP |
| Testa componentes React | Não | Sim | Pela interação com a interface |
| Simula requisições | Conforme configuração | `jest-fetch-mock` | `cy.intercept()` |
| Interage com navegador real | Não | Não é seu foco | Sim |
| Testa fluxo completo | Não é seu foco | Não é seu foco | Sim |

As três ferramentas se complementam.

Por exemplo:

- Pytest verifica se `/create` retorna um identificador válido.
- Jest verifica se Maker ou Breaker apresentam corretamente informações recebidas.
- Cypress verifica se o usuário consegue criar uma partida, navegar até Breaker e enviar um palpite.

---

## 8. Organização real dos arquivos de teste

A estrutura consolidada é:

```text
Kubernetes_guess_game/
│
├── tests/
│   └── test_app.py
│
├── frontend/
│   ├── src/
│   │   ├── App.test.tsx
│   │   ├── setupTests.ts
│   │   │
│   │   ├── components/
│   │   │   └── Breaker.test.tsx
│   │   │
│   │   └── mocks/
│   │       └── handlers.ts
│   │
│   ├── cypress/
│   │   ├── e2e/
│   │   │   └── fulltest.cy.ts
│   │   ├── fixtures/
│   │   │   └── example.json
│   │   ├── support/
│   │   │   ├── commands.ts
│   │   │   └── e2e.ts
│   │   └── cypress.config.js
│   │
│   ├── jest.config.ts
│   ├── cypress.config.ts
│   └── package.json
│
├── requirements-dev.txt
└── docker-compose.yml
```

### 8.1. Resumo da quantidade de testes

Considerando os arquivos atuais:

| Camada | Arquivos de teste | Funções/casos de teste |
|---|---:|---:|
| Pytest | 1 | 2 |
| Jest | 2 | 6 |
| Cypress | 1 | 2 |
| **Total** | **4** | **10** |

A contagem considera cada função `test()` do Jest e cada `it()` do Cypress como um caso de teste. No backend, considera cada função `test_` como um teste, mesmo quando ela verifica vários cenários internamente.

Essa quantidade não representa a cobertura percentual do código nem a quantidade total de comportamentos verificados.

---

## 9. Fluxo recomendado de execução

Os testes podem ser executados separadamente. Não existe uma sequência obrigatória imposta pela aplicação, mas uma rotina de validação pode seguir esta ordem:

```mermaid
flowchart TD
    A["Alteração no código"] --> B["Executar Pytest"]
    B --> C{"Testes do backend passaram?"}
    C -->|Não| D["Investigar falha no backend"]
    D --> B
    C -->|Sim| E["Executar Jest"]
    E --> F{"Testes do frontend passaram?"}
    F -->|Não| G["Investigar falha no frontend"]
    G --> E
    F -->|Sim| H["Iniciar aplicação integrada"]
    H --> I["Executar Cypress"]
    I --> J{"Fluxos E2E passaram?"}
    J -->|Não| K["Investigar integração"]
    K --> I
    J -->|Sim| L["Validação concluída"]
```

Essa sequência é uma recomendação de trabalho, não uma exigência técnica.

---

## 10. Preparação do ambiente

### 10.1. Dependências do backend

O arquivo `requirements-dev.txt` inclui as dependências de desenvolvimento, entre elas:

```text
pytest
pytest-cov
```

Na raiz do projeto, as dependências podem ser instaladas com:

```powershell
uv pip install -r requirements-dev.txt
```

Se necessário, crie e ative o ambiente virtual:

```powershell
uv venv
```

No Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 10.2. Dependências do frontend

Acesse o diretório:

```powershell
cd frontend
```

Instale as dependências:

```powershell
npm ci
```

O comando utiliza `package-lock.json` para instalar as versões registradas no projeto.

---

## 11. Executando os testes

### 11.1. Pytest

Na raiz do projeto:

```powershell
pytest
```

Executar o arquivo específico:

```powershell
pytest tests/test_app.py
```

Executar com informações detalhadas:

```powershell
pytest -v
```

Interromper na primeira falha:

```powershell
pytest -x
```

Para gerar um relatório de cobertura com pytest-cov:

```powershell
pytest --cov=guess --cov=repository
```

O relatório permite identificar quais partes dos módulos foram executadas durante os testes. A cobertura, por si só, não comprova a qualidade das verificações.

### 11.2. Jest

Dentro do diretório `frontend`:

```powershell
npm test
```

O comando utiliza o script declarado no `package.json`:

```json
"test": "react-scripts test"
```

Para executar sem o modo de observação:

```powershell
npm test -- --watchAll=false
```

A configuração do Jest habilita a coleta de cobertura.

### 11.3. Cypress

Antes de executar os testes E2E, é necessário iniciar a aplicação.

Na raiz do projeto:

```powershell
docker compose up --build -d
```

A aplicação frontend é disponibilizada em:

```text
http://localhost:8080
```

Depois, em outro terminal, acesse o frontend:

```powershell
cd frontend
```

Abra a interface gráfica do Cypress:

```powershell
npx cypress open --config baseUrl=http://localhost:8080
```

Ou execute os testes em modo headless:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

O parâmetro `--config baseUrl=...` fornece a URL-base que não está declarada no arquivo principal `cypress.config.ts`.

Para verificar os serviços:

```powershell
docker compose ps
```

Para consultar os logs:

```powershell
docker compose logs backend
docker compose logs frontend
```

---

## 12. Testes isolados e testes integrados

É importante entender a diferença entre testar componentes isolados e testar a aplicação integrada.

### 12.1. Testes isolados

Nos testes do backend, o cliente Flask executa as requisições diretamente na aplicação.

Nos testes do frontend, o `jest-fetch-mock` simula as respostas HTTP.

Esses testes permitem verificar comportamentos específicos sem depender de toda a infraestrutura.

### 12.2. Testes integrados

O Cypress utiliza o navegador para executar as operações da aplicação.

O fluxo E2E depende de que os serviços necessários estejam disponíveis, incluindo frontend e backend.

No ambiente Docker Compose, a comunicação é realizada pela seguinte arquitetura:

```mermaid
flowchart TD
    A["Cypress no computador host"]
    B["Frontend: localhost:8080"]
    C["NGINX"]
    D["Backend Flask: backend:5000"]
    E["PostgreSQL"]
    
    A --> B
    B --> C
    C --> D
    D --> E
```

O Cypress não substitui os testes isolados. Ele verifica se as partes da aplicação conseguem funcionar juntas no fluxo testado.

---

## 13. Interpretação dos resultados

Os resultados dos testes indicam se as verificações foram executadas conforme esperado.

| Resultado | Significado |
|---|---|
| Passed | Todas as verificações do teste passaram |
| Failed | Uma ou mais verificações não apresentaram o resultado esperado |
| Error | O teste não conseguiu ser executado corretamente devido a um erro |
| Skipped | O teste foi ignorado intencionalmente ou por uma condição de execução |

Uma falha pode estar relacionada a:

- Erro na implementação.
- Mudança no comportamento esperado.
- Dados de entrada inadequados.
- Dependências ausentes ou incompatíveis.
- Serviços indisponíveis.
- Problemas de comunicação entre containers.
- Configuração incorreta do ambiente.
- Mocks que não representam corretamente o comportamento esperado.

É importante analisar a mensagem de erro, o cenário executado e as asserções antes de modificar o código.

---

## 14. Pontos de melhoria na estratégia atual

A análise dos arquivos existentes permite identificar oportunidades de evolução.

| Área | Situação atual | Melhoria recomendada |
|---|---|---|
| Backend | Duas funções de teste: `test_create_game` e `test_guess`; esta última cobre três cenários | Criar testes unitários para `discover.py`, testar o caso `retrieve() -> None` e implementar testes de integração real com PostgreSQL |
| Backend | Repositório em memória nos testes | Criar testes específicos para cada mecanismo de persistência |
| Backend | Sem teste para `/health` | Verificar o endpoint de saúde |
| Frontend | Sem teste para Maker | Criar testes de criação de partida e tratamento de falhas |
| Frontend | Testes de App verificam presença dos links | Verificar destinos e navegação efetiva |
| Frontend | Breaker possui poucos cenários | Testar falhas de rede, respostas inesperadas e demais estados |
| MSW | Handlers comentados | Ativar MSW somente se houver necessidade de padronizar simulações |
| Cypress | Apenas dois cenários | Separar fluxos de criação, participação e falhas |
| Cypress | `baseUrl` ausente na configuração principal | Definir a URL-base no arquivo ou no comando de execução |
| Cypress | Configuração adicional antiga | Remover ou atualizar o arquivo aninhado para evitar confusão |
| Cobertura | Sem limites mínimos definidos | Avaliar metas de cobertura por módulo |
| Automação | Não há script de teste unificado no `package.json` | Criar scripts de conveniência quando fizer sentido |

Essas melhorias são recomendações. Não devem ser documentadas como funcionalidades já implementadas.

---

## 15. Boas práticas

### 15.1. Isolar os testes

Sempre que possível, cada teste deve verificar um comportamento específico e evitar depender da execução de outros testes.

### 15.2. Utilizar dados controlados

Dados previsíveis facilitam a reprodução de falhas e tornam os resultados mais confiáveis.

### 15.3. Testar cenários positivos e negativos

Além dos cenários de sucesso, é importante testar:

- Dados inválidos.
- Campos ausentes.
- Identificadores inexistentes.
- Erros de comunicação.
- Respostas HTTP inesperadas.
- Falhas de persistência.

### 15.4. Evitar mocks desnecessários

Mocks são úteis para isolar componentes, mas não substituem testes de integração real.

### 15.5. Manter os testes atualizados

Quando uma funcionalidade muda, os testes correspondentes devem ser revisados.

### 15.6. Diferenciar cobertura de qualidade

Uma cobertura elevada não garante que os testes verificam corretamente os comportamentos importantes.

É necessário avaliar também a qualidade das asserções e a variedade dos cenários.

### 15.7. Automatizar a execução

Em uma evolução futura, os testes podem ser integrados a um pipeline de CI/CD para execução automática a cada alteração no repositório.

---

## 16. Documentação específica

A documentação dos testes está dividida em arquivos específicos:

| Documento | Conteúdo |
|---|---|
| [Visão geral dos testes](testes.md) | Estratégia, organização e ferramentas |
| [Testes do Backend](backend.md) | Testes Flask, fixture e endpoints |
| [Testes do Frontend — Jest](jest.md) | Jest, React Testing Library e mocks |
| [Testes End-to-End — Cypress](cypress.md) | Navegador, cenários E2E e execução |
| [Pytest](pytest.md) | Recursos e funcionalidades do framework |

---

## 17. Considerações finais

A estratégia de testes do Guess Game combina Pytest, Jest e Cypress para verificar diferentes partes da aplicação.

O Pytest verifica o comportamento dos endpoints Flask utilizando o cliente de testes e o repositório em memória.

O Jest verifica a renderização e as interações de componentes React, utilizando respostas HTTP simuladas.

O Cypress automatiza fluxos no navegador, verificando a criação de partidas, a navegação e o envio de palpites.

A estrutura atual oferece uma base de testes automatizados, mas ainda possui oportunidades de melhoria, especialmente na cobertura do backend, nos testes do componente Maker, na navegação do frontend e na configuração dos testes E2E.

A documentação deve refletir essa realidade: apresentar o que existe, explicar como funciona e identificar separadamente o que pode ser implementado futuramente.