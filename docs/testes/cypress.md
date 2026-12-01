# Cypress — Testes End-to-End (E2E)

## 1. Introdução

O **Cypress** é uma ferramenta de automação de testes para aplicações web. Ele permite executar testes em um navegador, simulando ações que um usuário realizaria ao utilizar uma aplicação.

Com Cypress, é possível automatizar operações como:

- Acessar páginas e navegar entre telas.
- Clicar em botões e links.
- Preencher campos de formulários.
- Verificar textos e elementos apresentados na interface.
- Monitorar e interceptar requisições HTTP.
- Simular respostas de APIs.
- Validar o comportamento da aplicação diante de diferentes resultados.
- Capturar screenshots e vídeos das execuções.

No projeto Guess Game, o Cypress é utilizado para executar testes **End-to-End (E2E)**, verificando fluxos que envolvem a interface React, a comunicação HTTP e o backend Flask.

Diferentemente dos testes unitários executados pelo Jest, os testes E2E verificam a aplicação por meio de um navegador, percorrendo operações que representam a utilização real do sistema.

## 2. Testes End-to-End (E2E)

Um teste End-to-End verifica o funcionamento de diferentes partes de uma aplicação trabalhando em conjunto.

No Guess Game, por exemplo, um fluxo E2E pode envolver:

1. O Cypress abre a aplicação no navegador.
2. A página inicial do React é carregada.
3. O usuário acessa a tela de criação de partida.
4. O formulário envia uma requisição HTTP.
5. O NGINX encaminha a requisição ao backend Flask.
6. O Flask processa a operação e utiliza o repositório.
7. A API retorna o identificador da partida.
8. O frontend apresenta o identificador.
9. O usuário acessa a tela de palpites.
10. O frontend envia um palpite e apresenta o resultado.

O Cypress verifica se as operações e os resultados correspondem ao comportamento esperado.

### 2.1. Diferença entre testes unitários e E2E

| Característica | Jest | Cypress |
|---|---|---|
| Objetivo principal | Testar componentes e comportamentos isolados. | Testar fluxos completos da aplicação. |
| Ambiente | Ambiente de testes com DOM simulado. | Navegador controlado pelo Cypress. |
| Interação | Renderização e eventos simulados. | Interação com a interface no navegador. |
| API | Pode utilizar mocks, sem backend real. | Pode utilizar API real ou respostas interceptadas. |
| Exemplo no projeto | Testar a renderização do Breaker. | Criar uma partida e enviar palpites pelo navegador. |

As duas ferramentas são complementares. O Jest verifica componentes e comportamentos específicos, enquanto o Cypress verifica se os principais fluxos funcionam quando as partes da aplicação estão integradas.

## 3. Instalação e dependências

O Cypress já está declarado como dependência de desenvolvimento do projeto.

O arquivo responsável por registrar as dependências é:

```text
frontend/package.json
```

A dependência declarada é:

```json
{
  "devDependencies": {
    "cypress": "^13.16.0"
  }
}
```

Portanto, não é necessário instalar novamente o Cypress se as dependências do projeto já estiverem instaladas.

### 3.1. Instalar as dependências do frontend

No terminal, acesse o diretório `frontend`:

```powershell
cd frontend
```

Instale as dependências registradas no `package-lock.json`:

```powershell
npm ci
```

O comando `npm ci` instala as versões registradas no arquivo de lock, sendo indicado para ambientes de desenvolvimento reproduzíveis e execução automatizada.

### 3.2. Verificar a instalação

Para consultar a versão do Cypress:

```powershell
npx cypress version
```

Para verificar se o executável está instalado corretamente:

```powershell
npx cypress verify
```

### 3.3. Abrir a interface gráfica

Para abrir o Cypress:

```powershell
npx cypress open
```

A interface permite selecionar o tipo de teste, o navegador e os arquivos de teste disponíveis.

O projeto utiliza testes E2E, portanto, a opção correspondente é **E2E Testing**.

Como a configuração atual não define `baseUrl`, recomenda-se informar a URL da aplicação ao iniciar o Cypress:

```powershell
npx cypress open --config baseUrl=http://localhost:8080
```

Essa configuração será explicada nas próximas seções.

### 3.4. Executar pelo terminal

Também é possível executar os testes sem abrir a interface gráfica:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

Esse modo é chamado de *headless*, pois o navegador é executado sem a necessidade de apresentar sua janela ao usuário.

É especialmente útil para:

- Execução automatizada.
- Integração contínua.
- Pipelines de CI/CD.
- Validação de alterações.
- Execução em ambientes de desenvolvimento e servidores.

## 4. Estrutura do Cypress no projeto

A estrutura real do Cypress no Guess Game é:

```text
frontend/
│
├── cypress/
│   │
│   ├── e2e/
│   │   └── fulltest.cy.ts
│   │
│   ├── fixtures/
│   │   └── example.json
│   │
│   ├── support/
│   │   ├── commands.ts
│   │   └── e2e.ts
│   │
│   ├── cypress.config.js
│   └── tsconfig.json
│
├── cypress.config.ts
├── package.json
└── package-lock.json
```

Cada arquivo possui uma responsabilidade específica.

| Arquivo ou diretório | Responsabilidade |
|---|---|
| `cypress/e2e/` | Armazena os testes End-to-End. |
| `fulltest.cy.ts` | Contém os dois cenários E2E existentes. |
| `cypress/fixtures/` | Armazena dados que podem ser reutilizados nos testes. |
| `example.json` | Fixture de exemplo disponibilizada na estrutura do projeto. |
| `cypress/support/e2e.ts` | Arquivo de suporte carregado antes dos arquivos de teste. |
| `cypress/support/commands.ts` | Local destinado à definição de comandos personalizados. |
| `cypress.config.ts` | Configuração principal do Cypress. |
| `cypress/cypress.config.js` | Arquivo de configuração legado localizado dentro da pasta `cypress`. |
| `cypress/tsconfig.json` | Configuração TypeScript específica para os arquivos do Cypress. |

É importante observar que nem todos esses arquivos possuem funcionalidades personalizadas implementadas. Alguns mantêm apenas exemplos ou configurações padrão.

## 5. Configuração principal: `cypress.config.ts`

O arquivo principal de configuração está localizado na raiz do frontend:

```text
frontend/cypress.config.ts
```

Seu conteúdo é:

```typescript
// Configuração TypeScript do Cypress para testes end-to-end.
// setupNodeEvents permite registrar tarefas e eventos no processo Node.
import { defineConfig } from "cypress";

export default defineConfig({
  e2e: {
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
  },
});
```

### 5.1. Importação de `defineConfig`

```typescript
import { defineConfig } from "cypress";
```

Importa a função `defineConfig`, disponibilizada pelo Cypress.

Ela permite declarar as configurações do projeto de maneira organizada e com suporte à tipagem TypeScript.

### 5.2. `defineConfig()`

```typescript
export default defineConfig({
    ...
});
```

Define e exporta a configuração utilizada pelo Cypress.

O `export default` permite que o Cypress carregue esse objeto ao iniciar a execução dos testes.

### 5.3. Propriedade `e2e`

```typescript
e2e: {
    ...
}
```

A propriedade `e2e` agrupa as configurações relacionadas aos testes End-to-End.

Entre as opções que podem ser configuradas estão:

- URL base da aplicação.
- Localização dos arquivos de teste.
- Arquivo de suporte.
- Eventos executados no processo Node.
- Configurações específicas do navegador.
- Comportamentos de execução.

No arquivo atual, a propriedade `e2e` existe, mas não declara essas configurações adicionais.

### 5.4. `setupNodeEvents()`

```typescript
setupNodeEvents(on, config) {
    // implement node event listeners here
}
```

Permite registrar eventos e tarefas executados no processo Node.js do Cypress.

Os parâmetros representam:

- `on`: permite registrar listeners para eventos do Cypress.
- `config`: representa a configuração carregada durante a inicialização.

A função está presente no arquivo, mas não possui listeners ou tarefas personalizados implementados.

Por exemplo, seria possível utilizar esse espaço para registrar tarefas executadas fora do navegador ou integrar o Cypress a outros recursos.

## 6. `baseUrl`: endereço da aplicação

Uma das configurações mais importantes para os testes E2E é `baseUrl`.

Ela define o endereço base utilizado pelo Cypress quando um teste executa:

```typescript
cy.visit('');
```

Quando a URL base está configurada como:

```text
http://localhost:8080
```

a instrução:

```typescript
cy.visit('');
```

acessa:

```text
http://localhost:8080
```

### 6.1. Configuração atual do projeto

O arquivo principal `cypress.config.ts` não declara `baseUrl`.

Entretanto, os testes existentes utilizam:

```typescript
cy.visit('');
```

Por isso, é necessário fornecer a URL base por outro meio.

Uma maneira de fazer isso é utilizar a opção `--config` na inicialização:

```powershell
npx cypress open --config baseUrl=http://localhost:8080
```

Para execução pelo terminal:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

### 6.2. Por que utilizar a porta 8080?

O arquivo `docker-compose.yml` publica o frontend na porta 8080 do computador host:

```yaml
frontend:
  ports:
    - "8080:80"
```

Isso significa:

| Local | Porta |
|---|---:|
| Computador host | 8080 |
| Container frontend | 80 |

O NGINX executa dentro do container na porta 80, enquanto o navegador acessa a aplicação pelo endereço:

```text
http://localhost:8080
```

### 6.3. Configuração antiga em `cypress/cypress.config.js`

O projeto também possui outro arquivo:

```text
frontend/cypress/cypress.config.js
```

Seu conteúdo é:

```javascript
const { defineConfig } = require("cypress");

module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://localhost:30300',
    setupNodeEvents(on, config) {
      // implement node event listeners here
    },
  },
});
```

Esse arquivo declara uma URL base antiga:

```text
http://localhost:30300
```

Entretanto, ele está localizado dentro da pasta `cypress`, e não na raiz do projeto frontend.

O arquivo principal identificado para o projeto é:

```text
frontend/cypress.config.ts
```

Portanto, não se deve assumir que o arquivo JavaScript aninhado seja a configuração utilizada pelo Cypress quando ele é executado a partir da raiz de `frontend`.

Além disso, a porta 30300 não corresponde à porta publicada pelo Docker Compose atual.

**Recomendação:** manter uma única configuração principal na raiz do frontend e remover ou arquivar a configuração antiga depois de confirmar que nenhum processo externo depende dela. A URL base deve corresponder ao endereço realmente utilizado para acessar a aplicação.

## 7. Arquivo de suporte: `cypress/support/e2e.ts`

O arquivo:

```text
frontend/cypress/support/e2e.ts
```

é carregado automaticamente pelo Cypress antes da execução dos arquivos de teste E2E, conforme a configuração padrão.

Seu conteúdo é:

```typescript
// ***********************************************************
// This example support/e2e.ts is processed and
// loaded automatically before your test files.
//
// This is a great place to put global configuration and
// behavior that modifies Cypress.
//
// You can change the location of this file or turn off
// automatically serving support files with the
// 'supportFile' configuration option.
//
// You can read more here:
// https://on.cypress.io/configuration
// ***********************************************************

// Import commands.js using ES2015 syntax:
import './commands'

// Alternatively you can use CommonJS syntax:
// require('./commands')
```

### 7.1. Importação de `commands.ts`

A instrução:

```typescript
import './commands'
```

carrega o arquivo:

```text
frontend/cypress/support/commands.ts
```

Dessa maneira, os comandos personalizados definidos nesse arquivo podem ser disponibilizados aos testes.

O arquivo `e2e.ts` também pode ser utilizado para configurações globais, como:

- Configuração de eventos.
- Preparação de dados.
- Inicialização de comportamentos compartilhados.
- Importação de bibliotecas auxiliares.
- Registro de comandos personalizados.

No projeto atual, sua principal responsabilidade é importar `commands.ts`.

## 8. Comandos personalizados: `commands.ts`

O arquivo:

```text
frontend/cypress/support/commands.ts
```

contém exemplos de como criar comandos personalizados, mas não possui comandos ativos implementados.

Seu conteúdo inclui:

```typescript
/// <reference types="cypress" />
```

Essa diretiva referencia os tipos do Cypress para auxiliar o TypeScript no reconhecimento de comandos e APIs da ferramenta.

O restante do arquivo contém exemplos comentados.

### 8.1. O que são comandos personalizados?

Comandos personalizados são funções que podem ser registradas para reutilizar operações nos testes.

Por exemplo, imagine que vários testes precisem acessar a página inicial.

Em vez de repetir:

```typescript
cy.visit('/');
```

em diferentes arquivos, seria possível criar um comando:

```typescript
Cypress.Commands.add('openHome', () => {
    cy.visit('/');
});
```

E utilizá-lo assim:

```typescript
cy.openHome();
```

Esse exemplo é ilustrativo. O comando `openHome` não está implementado na versão atual do projeto.

### 8.2. Tipos de comandos apresentados nos exemplos

O arquivo comenta três categorias:

| Tipo | Finalidade |
|---|---|
| Parent command | Comando independente de um elemento anterior. |
| Child command | Comando que recebe um elemento anterior como assunto. |
| Dual command | Comando que pode funcionar com ou sem um elemento anterior. |

Também existe um exemplo de sobrescrita de comando, utilizando:

```typescript
Cypress.Commands.overwrite()
```

Essa funcionalidade permite modificar o comportamento de um comando já existente.

### 8.3. Estado atual

Os exemplos presentes em `commands.ts` estão comentados.

Portanto:

- Não existe comando personalizado `login` ativo.
- Não existe comando personalizado `drag` ativo.
- Não existe comando personalizado `dismiss` ativo.
- O projeto utiliza diretamente os comandos nativos do Cypress nos testes.

## 9. Fixtures: `cypress/fixtures`

O diretório:

```text
frontend/cypress/fixtures/
```

armazena dados que podem ser utilizados durante os testes.

O projeto possui o arquivo:

```text
frontend/cypress/fixtures/example.json
```

Seu conteúdo é:

```json
{
  "name": "Using fixtures to represent data",
  "email": "hello@cypress.io",
  "body": "Fixtures are a great way to mock data for responses to routes"
}
```

Esse arquivo é um exemplo padrão de fixture.

Ele não representa dados específicos do Guess Game e não é utilizado pelo arquivo `fulltest.cy.ts` atual.

### 9.1. Como carregar uma fixture

O Cypress disponibiliza o comando:

```typescript
cy.fixture('example.json')
```

Ele permite carregar o conteúdo de um arquivo localizado no diretório de fixtures.

Por exemplo:

```typescript
cy.fixture('example.json').then((data) => {
    cy.log(data.name);
});
```

O método `then()` recebe os dados carregados e permite utilizá-los durante o teste.

### 9.2. Fixtures e respostas simuladas

As fixtures também podem ser utilizadas para fornecer respostas a requisições interceptadas.

Por exemplo:

```typescript
cy.intercept('GET', '/api/example', {
    fixture: 'example.json'
});
```

Nesse exemplo, a requisição seria interceptada e o Cypress devolveria o conteúdo da fixture.

Essa técnica é útil para testar o frontend sem depender de uma API real.

Entretanto, o arquivo `fulltest.cy.ts` atual não utiliza fixtures nem simula respostas da API dessa maneira.

## 10. Arquivo de testes: `fulltest.cy.ts`

Os testes E2E estão concentrados no arquivo:

```text
frontend/cypress/e2e/fulltest.cy.ts
```

Atualmente, ele contém dois cenários:

```typescript
describe('TestApp', () => {
    it('Full Program', () => {
        // Fluxo de criação e participação em uma partida.
    });

    it('Same URL Post', () => {
        // Verificação da origem da requisição POST.
    });
});
```

O agrupamento é realizado por:

- `describe()`: organiza testes relacionados.
- `it()`: declara um cenário individual.

O arquivo possui dois testes, não dois arquivos de teste separados.

### 10.1. `describe()`

```typescript
describe('TestApp', () => {
    ...
});
```

O `describe()` agrupa os cenários relacionados à aplicação.

Nesse caso, o grupo recebe o nome `TestApp`.

### 10.2. `it()`

```typescript
it('Full Program', () => {
    ...
});
```

O `it()` declara um cenário de teste.

O primeiro argumento é o nome do cenário, enquanto o segundo contém as operações que serão executadas.

O Cypress também aceita `it()` com uma função assíncrona quando necessário, embora o fluxo de comandos Cypress utilize sua própria fila de execução.

## 11. Primeiro cenário: `Full Program`

O primeiro cenário percorre o fluxo principal de utilização do Guess Game.

Ele verifica:

1. A abertura da página inicial.
2. A navegação para a tela Maker.
3. A criação de uma partida.
4. A obtenção do identificador da partida.
5. A navegação para a tela Breaker.
6. O envio de um palpite correto.
7. O envio de um palpite maior que a senha.
8. A apresentação da mensagem de erro esperada.

### 11.1. Acessar a página inicial

```typescript
cy.visit('');

cy.contains('h1', 'Welcome to the Guess Word Game')
    .should('exist');
```

O comando:

```typescript
cy.visit('');
```

acessa a URL base configurada para o Cypress.

Como o teste não informa uma URL completa, ele depende de `baseUrl`.

A segunda instrução:

```typescript
cy.contains('h1', 'Welcome to the Guess Word Game')
    .should('exist');
```

procura um elemento `h1` que contenha o texto esperado.

O método `should('exist')` verifica se o elemento existe no DOM.

### 11.2. Navegar para Maker

```typescript
cy.contains('Create a Game').click();

cy.url().should('include', '/maker');
```

O primeiro comando localiza o texto `Create a Game` e executa um clique.

O segundo verifica se a URL atual contém:

```text
/maker
```

Essa navegação corresponde à rota do componente Maker definida em `App.tsx`.

### 11.3. Gerar uma senha aleatória

```typescript
const randomString =
    Math.random().toString(36).substring(2, 12);
```

Essa expressão gera uma string pseudoaleatória utilizando caracteres da representação em base 36.

A senha é utilizada como valor de teste para criar a partida.

Como o teste reutiliza essa mesma variável posteriormente, ele consegue enviar um palpite correspondente à senha cadastrada.

O uso de uma senha aleatória reduz a dependência de um valor fixo, embora não substitua uma estratégia de geração de dados controlada e reproduzível.

### 11.4. Preencher o formulário

```typescript
cy.get('input')
    .type(randomString);
```

O comando `cy.get()` localiza elementos por meio de seletores CSS.

Nesse caso:

```typescript
cy.get('input')
```

seleciona um campo de entrada.

O método:

```typescript
.type(randomString)
```

simula a digitação da senha.

O teste utiliza um seletor genérico. Como o formulário Maker possui um campo de senha, ele funciona na estrutura atual, mas seria mais robusto utilizar um seletor específico.

### 11.5. Interceptar a requisição HTTP

```typescript
cy.intercept('POST', '**').as('apiRequest');
```

O comando `cy.intercept()` permite observar ou modificar requisições HTTP.

Nesse caso, ele intercepta requisições POST e atribui o apelido:

```text
apiRequest
```

O padrão `**` é amplo e pode corresponder a diferentes destinos.

O teste utiliza essa interceptação para observar a requisição de criação da partida.

Em seguida:

```typescript
cy.get('button').click();
```

localiza um botão e executa o clique, enviando o formulário.

### 11.6. Aguardar a requisição

```typescript
cy.wait('@apiRequest').then((interception) => {
    ...
});
```

O comando:

```typescript
cy.wait('@apiRequest')
```

aguarda a requisição associada ao alias.

O `then()` recebe os dados da interceptação, permitindo consultar informações da requisição.

O código extrai a origem:

```typescript
const backendUrl =
    new URL(interception.request.url).origin;
```

O atributo `interception.request.url` representa a URL solicitada pelo navegador.

O uso de `new URL()` permite obter sua origem, composta pelo protocolo, host e porta.

### 11.7. Comparar a origem com `baseUrl`

O primeiro cenário executa:

```typescript
try {
    expect(backendUrl).equal(Cypress.config('baseUrl'));
} catch (error) {
    cy.log('A asserção falhou, mas o teste continua.');
}
```

O objetivo é comparar a origem da requisição com o endereço base configurado no Cypress.

Entretanto, existe um problema importante nessa implementação.

Se a comparação falhar, a exceção é capturada pelo `catch`, e o teste continua.

Portanto, essa asserção pode falhar sem reprovar o cenário.

Isso reduz a confiabilidade da verificação.

Uma forma mais adequada de implementar essa validação seria:

```typescript
expect(backendUrl).to.equal(Cypress.config('baseUrl'));
```

Assim, uma divergência realmente provoca a falha do teste.

**Importante:** como o frontend utiliza o NGINX como proxy reverso, a origem observada pelo navegador pode ser a origem pública do frontend, como `http://localhost:8080`. Isso não significa que o Cypress esteja descobrindo o endereço interno do container Flask.

### 11.8. Recuperar o identificador da partida

Depois de enviar o formulário, o teste executa:

```typescript
cy.get('p')
    .invoke('text')
    .then((fullText) => {
        const code = fullText.split(': ')[1].trim();

        expect(code).to.exist;

        cy.wrap(code).as('gameCode');
    });
```

O componente Maker apresenta o identificador da partida em um parágrafo:

```tsx
{gameId && <p>Game ID: {gameId}</p>}
```

O comando:

```typescript
cy.get('p')
```

localiza um parágrafo.

O método:

```typescript
.invoke('text')
```

obtém o texto do elemento.

Em seguida:

```typescript
fullText.split(': ')[1].trim();
```

separa o conteúdo pelo delimitador `: ` e recupera a parte posterior, removendo espaços extras.

Por exemplo:

```text
Game ID: aB12cD34
```

Produz:

```text
aB12cD34
```

A instrução:

```typescript
expect(code).to.exist;
```

verifica se o identificador foi obtido.

Por fim:

```typescript
cy.wrap(code).as('gameCode');
```

armazena o valor em um alias chamado `gameCode`, que poderá ser reutilizado posteriormente no teste.

### 11.9. Navegar para Breaker

```typescript
cy.get('a[href="/breaker"]').click();

cy.url().should('include', '/breaker');
```

O teste localiza o link cujo atributo `href` é `/breaker`.

Em seguida, executa o clique e verifica se a URL contém a rota esperada.

Essa rota está definida em `App.tsx` e renderiza o componente Breaker.

### 11.10. Recuperar o identificador armazenado

```typescript
cy.get('@gameCode').then((code) => {
    cy.contains('label', 'Game ID:')
        .find('input')
        .type(code);
});
```

O alias criado anteriormente é recuperado utilizando:

```typescript
cy.get('@gameCode')
```

O identificador é então inserido no campo `Game ID:`.

O comando:

```typescript
cy.contains('label', 'Game ID:')
```

localiza o rótulo correspondente.

Depois:

```typescript
.find('input')
```

procura o campo de entrada dentro do rótulo.

Por fim:

```typescript
.type(code);
```

simula a digitação do identificador da partida.

### 11.11. Enviar um palpite correto

```typescript
cy.contains('label', 'Your Guess:')
    .find('input')
    .type(randomString);

cy.get('button').click();
```

O teste localiza o campo `Your Guess:` e insere a mesma senha utilizada na criação da partida.

Como os valores são iguais, o backend deve retornar:

```json
{
    "result": "Correct"
}
```

O componente Breaker apresenta o resultado na interface com o prefixo:

```text
Result:
```

O teste recupera o texto do parágrafo:

```typescript
cy.get('p')
    .invoke('text')
    .then((fullText) => {
        const result = fullText.split(': ')[1].trim();

        expect(result).to.equal('Correct');
    });
```

A asserção verifica se o resultado apresentado é exatamente:

```text
Correct
```

### 11.12. Enviar um palpite maior que a senha

O teste executa:

```typescript
cy.contains('label', 'Your Guess:')
    .find('input')
    .type('A');

cy.get('button').click();
```

Um detalhe importante: o campo de palpite não é limpo antes da nova digitação.

Portanto, a letra `A` é acrescentada ao valor anterior.

Se a senha original tiver dez caracteres, por exemplo, o campo passa a conter onze caracteres.

O backend possui uma validação para palpites maiores que a senha e retorna uma mensagem de erro.

O teste verifica:

```typescript
expect(result).to.equal(
    'Incorrect. Guess is too long'
);
```

O resultado esperado é:

```text
Incorrect. Guess is too long
```

Esse cenário confirma que o backend identifica o palpite com tamanho maior e que o frontend apresenta a mensagem recebida.

O teste depende da preservação do valor anterior no campo. Se o campo fosse limpo antes da nova digitação, o comportamento seria diferente.

## 12. Segundo cenário: `Same URL Post`

O segundo cenário tem um objetivo mais específico: observar a origem da requisição POST utilizada na criação de uma partida.

Ele executa:

1. Abertura da página inicial.
2. Navegação para Maker.
3. Geração de uma senha aleatória.
4. Preenchimento do formulário.
5. Interceptação da requisição POST.
6. Comparação da origem da requisição com `baseUrl`.
7. Verificação da apresentação do identificador da partida.

### 12.1. Abertura da aplicação e navegação

```typescript
cy.visit('');

cy.contains('h1', 'Welcome to the Guess Word Game')
    .should('exist');

cy.contains('Create a Game').click();

cy.url().should('include', '/maker');
```

Esse trecho repete a preparação do primeiro cenário.

A aplicação é aberta, a página inicial é verificada e o teste navega para Maker.

### 12.2. Geração e preenchimento da senha

```typescript
const randomString =
    Math.random().toString(36).substring(2, 12);

cy.get('input').type(randomString);
```

O teste gera uma senha pseudoaleatória e preenche o formulário.

### 12.3. Interceptação do POST

```typescript
cy.intercept('POST', '**').as('apiRequest');

cy.get('button').click();
```

O Cypress registra uma interceptação para requisições POST.

Depois, o clique envia o formulário de criação da partida.

### 12.4. Verificação da origem

```typescript
cy.wait('@apiRequest').then((interception) => {
    const backendUrl =
        new URL(interception.request.url).origin;

    cy.log(`O REACT_APP_BACKEND_URL parece ser: ${backendUrl}`);

    expect(backendUrl).equal(Cypress.config('baseUrl'));
});
```

O teste aguarda a requisição e compara a origem observada com a URL base do Cypress.

Diferentemente do primeiro cenário, essa comparação não está dentro de um `try/catch`.

Portanto, se os valores forem diferentes, a asserção reprova o teste.

É importante interpretar corretamente o resultado: o teste compara a origem da requisição observada no navegador, e não o endereço interno do serviço Flask no Docker.

Como o NGINX recebe as requisições do navegador e as encaminha internamente para o backend, o endereço observado pode ser o do frontend.

### 12.5. Verificação do identificador

```typescript
cy.get('p')
    .invoke('text')
    .then((fullText) => {
        const code = fullText.split(': ')[1].trim();

        expect(code).to.exist;

        cy.wrap(code).as('gameCode');
    });
```

Esse trecho recupera o identificador apresentado na tela Maker.

A existência do identificador confirma que a aplicação recebeu e processou a resposta de criação da partida.

O alias `gameCode` é armazenado, mas não é utilizado posteriormente dentro desse segundo cenário.

## 13. Comandos Cypress utilizados nos testes

Os testes atuais utilizam principalmente comandos nativos do Cypress.

| Comando | Finalidade | Utilização no projeto |
|---|---|---|
| `cy.visit()` | Acessa uma página. | Abre a aplicação. |
| `cy.contains()` | Localiza elementos pelo conteúdo textual. | Encontra títulos, links e labels. |
| `cy.get()` | Localiza elementos por seletor. | Encontra inputs, botões e parágrafos. |
| `cy.click()` | Simula um clique. | Aciona links e formulários. |
| `cy.type()` | Simula digitação. | Preenche senha, ID e palpite. |
| `cy.url()` | Recupera a URL atual. | Verifica as rotas Maker e Breaker. |
| `cy.intercept()` | Intercepta requisições HTTP. | Observa o POST de criação da partida. |
| `cy.wait()` | Aguarda uma operação ou interceptação. | Aguarda a requisição POST. |
| `cy.log()` | Registra mensagens no log do Cypress. | Exibe informações durante a execução. |
| `cy.wrap()` | Insere um valor na cadeia de comandos Cypress. | Permite armazenar o identificador em um alias. |
| `cy.as()` | Cria um alias para reutilizar um valor. | Armazena o identificador como `gameCode`. |
| `cy.get('@alias')` | Recupera um alias. | Recupera o ID da partida. |
| `cy.find()` | Procura elementos descendentes de outro elemento. | Localiza inputs dentro de labels. |
| `cy.invoke()` | Invoca uma propriedade ou método do elemento. | Obtém o texto de parágrafos. |
| `cy.should()` | Executa uma asserção com repetição automática. | Verifica elementos e URLs. |

### 13.1. Asserções

As asserções verificam se o resultado obtido corresponde ao esperado.

O projeto utiliza exemplos como:

```typescript
cy.url().should('include', '/maker');
```

Verifica se a URL contém `/maker`.

```typescript
expect(result).to.equal('Correct');
```

Verifica se o resultado é exatamente `Correct`.

```typescript
expect(code).to.exist;
```

Verifica se o identificador foi obtido.

O Cypress também realiza repetição automática de determinadas verificações encadeadas com `should()`, aguardando que a condição seja satisfeita dentro do limite de tempo configurado.

## 14. Como executar os testes E2E no Guess Game

Os testes atuais são E2E de verdade: não utilizam respostas simuladas para substituir o backend durante o fluxo principal.

Por isso, é necessário que a aplicação esteja disponível e que os serviços necessários estejam funcionando.

### 14.1. Iniciar a aplicação

Abra um terminal na raiz do projeto, onde está localizado o `docker-compose.yml`.

Execute:

```powershell
docker compose up --build -d
```

Esse comando constrói as imagens necessárias e inicia os serviços em segundo plano.

O frontend é disponibilizado pelo NGINX na porta 8080.

### 14.2. Verificar os containers

Execute:

```powershell
docker compose ps
```

Verifique se os serviços necessários estão em execução.

Os principais serviços envolvidos são:

- `database`: PostgreSQL.
- `backend`: API Flask.
- `frontend`: React servido pelo NGINX.

### 14.3. Verificar a aplicação no navegador

Acesse:

```text
http://localhost:8080
```

A página inicial do Guess Game deve ser apresentada.

É importante confirmar que o backend está acessível por meio do NGINX antes de executar os testes.

### 14.4. Acessar o diretório do frontend

Em outro terminal:

```powershell
cd frontend
```

### 14.5. Abrir o Cypress

```powershell
npx cypress open --config baseUrl=http://localhost:8080
```

Selecione E2E Testing e escolha um navegador disponível.

O arquivo encontrado na estrutura atual é:

```text
cypress/e2e/fulltest.cy.ts
```

Selecione esse arquivo para executar os dois cenários.

### 14.6. Executar pelo terminal

Para executar os testes sem a interface gráfica:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

O Cypress executará os cenários encontrados e apresentará o resultado no terminal.

### 14.7. Encerrar a aplicação

Quando terminar, volte à raiz do projeto e execute:

```powershell
docker compose down
```

Esse comando interrompe e remove os containers e a rede criada pelo Compose.

Os dados armazenados em volumes nomeados, como o volume do PostgreSQL, normalmente são preservados. Para remover também os volumes, seria necessário utilizar `docker compose down -v`, o que apaga os dados persistidos nesses volumes.

## 15. Limitações e melhorias nos testes atuais

Os dois cenários existentes verificam o fluxo principal de criação e participação em uma partida, mas há oportunidades de melhoria.

### 15.1. Problemas identificados

| Situação | Consequência | Melhoria recomendada |
|---|---|---|
| `baseUrl` não está definido na configuração principal. | `cy.visit('')` depende de uma configuração fornecida externamente. | Definir `baseUrl` em `cypress.config.ts` ou manter o parâmetro nos comandos de execução. |
| Existe uma configuração antiga em `cypress/cypress.config.js`. | Pode causar confusão sobre qual configuração está ativa. | Manter uma única configuração principal. |
| A URL antiga aponta para a porta 30300. | Não corresponde à porta 8080 publicada pelo Compose atual. | Atualizar ou remover a configuração antiga. |
| `cy.intercept('POST', '**')` utiliza um padrão amplo. | Pode capturar outra requisição POST caso o fluxo seja ampliado. | Interceptar especificamente a rota `/create`. |
| O primeiro cenário captura a falha da asserção com `try/catch`. | Uma divergência de origem pode não reprovar o teste. | Remover o `try/catch` e deixar a asserção falhar normalmente. |
| Os seletores `cy.get('input')`, `cy.get('button')` e `cy.get('p')` são genéricos. | Podem selecionar elementos incorretos quando a interface mudar. | Utilizar seletores específicos, como atributos `data-cy`. |
| O segundo cenário cria uma partida, mas não utiliza o alias armazenado. | Há código adicional sem benefício para o restante do teste. | Remover o alias ou utilizá-lo em uma verificação posterior. |
| A senha é gerada com `Math.random()`. | Os dados variam entre execuções. | Utilizar dados de teste controlados quando a reprodutibilidade for importante. |
| Os dois cenários repetem parte do fluxo de criação. | Existe duplicação de código. | Criar comandos personalizados ou funções auxiliares. |

### 15.2. Melhorar a interceptação HTTP

Atualmente:

```typescript
cy.intercept('POST', '**').as('apiRequest');
```

Uma alternativa mais específica é:

```typescript
cy.intercept('POST', '/create').as('createGame');
```

Assim, o teste observa especificamente a requisição de criação da partida.

Aguardar a requisição ficaria:

```typescript
cy.wait('@createGame');
```

Essa abordagem torna o teste mais claro e reduz a possibilidade de interceptar uma requisição diferente.

### 15.3. Melhorar os seletores

Atualmente, o teste utiliza:

```typescript
cy.get('input').type(randomString);
```

Uma melhoria seria adicionar um atributo específico ao campo:

```tsx
<input
    data-cy="game-password"
    name="passcode"
    type="text"
    value={password}
    onChange={handlePasswordChange}
/>
```

E no teste:

```typescript
cy.get('[data-cy="game-password"]')
    .type(randomString);
```

O atributo `data-cy` é destinado à identificação dos elementos durante os testes, sem depender da estrutura visual ou dos textos apresentados.

Essa alteração é uma sugestão de melhoria, não uma implementação existente no projeto.

### 15.4. Corrigir a validação de URL

O primeiro cenário possui:

```typescript
try {
    expect(backendUrl).equal(Cypress.config('baseUrl'));
} catch (error) {
    cy.log('A asserção falhou, mas o teste continua.');
}
```

A comparação pode ser simplificada para:

```typescript
expect(backendUrl).to.equal(Cypress.config('baseUrl'));
```

Dessa forma, uma divergência real reprova o cenário e não fica escondida pelo tratamento da exceção.

### 15.5. Melhorar o isolamento dos cenários

Os testes atuais criam partidas reais no backend.

Isso significa que cada execução pode deixar dados armazenados no repositório persistente utilizado pela aplicação.

Uma evolução seria implementar uma rotina de preparação e limpeza de dados de teste, quando suportada pela arquitetura do backend.

Também seria possível separar os cenários em arquivos menores:

```text
cypress/
└── e2e/
    ├── home.cy.ts
    ├── maker.cy.ts
    └── breaker.cy.ts
```

Essa organização é apenas uma sugestão. A versão atual possui somente `fulltest.cy.ts`.

### 15.6. Ampliar a cobertura E2E

Alguns cenários que poderiam ser adicionados:

- Acessar diretamente a rota `/maker`.
- Acessar diretamente a rota `/breaker`.
- Criar uma partida e verificar o identificador.
- Enviar um palpite correto.
- Enviar um palpite incorreto com o mesmo tamanho da senha.
- Enviar um palpite menor que a senha.
- Enviar um palpite maior que a senha.
- Enviar um identificador de partida inexistente.
- Verificar o comportamento quando o backend está indisponível.
- Verificar a navegação entre as páginas.

Esses cenários ampliariam a cobertura dos fluxos utilizados pelos usuários.

## 16. Cypress e integração contínua

O Cypress pode ser executado em pipelines de integração contínua para verificar automaticamente se a aplicação continua funcionando após alterações no código.

Um pipeline pode seguir uma sequência como:

1. Baixar o código do repositório.
2. Instalar as dependências.
3. Construir os containers.
4. Iniciar banco de dados e backend.
5. Iniciar o frontend.
6. Aguardar a aplicação ficar disponível.
7. Executar os testes E2E.
8. Registrar os resultados.
9. Interromper os serviços de teste.

No projeto atual, o `package.json` não declara um script específico para Cypress.

Os testes podem ser executados diretamente com:

```powershell
npx cypress run --config baseUrl=http://localhost:8080
```

Caso a execução seja incorporada ao pipeline, é possível criar um script no `package.json`:

```json
{
    "scripts": {
        "cypress:open": "cypress open",
        "cypress:run": "cypress run"
    }
}
```

Nesse exemplo, a URL base ainda precisaria ser fornecida por configuração ou declarada no arquivo principal do Cypress.

Esses scripts são sugestões de melhoria e não fazem parte do `package.json` atual.

## 17. Conclusão

O Guess Game utiliza Cypress para testar os fluxos principais da aplicação por meio de testes End-to-End.

A estrutura atual possui:

- Uma configuração principal em `cypress.config.ts`.
- Um arquivo de suporte `cypress/support/e2e.ts`.
- Um arquivo `commands.ts` com exemplos comentados de comandos personalizados.
- Uma fixture de exemplo em `cypress/fixtures/example.json`.
- Um arquivo de testes E2E, `cypress/e2e/fulltest.cy.ts`.
- Dois cenários: `Full Program` e `Same URL Post`.

O primeiro cenário verifica o fluxo de criação de uma partida, navegação para Breaker, envio de um palpite correto e envio de um palpite maior que a senha.

O segundo cenário verifica a origem da requisição POST de criação e a apresentação do identificador da partida.

A aplicação deve estar em execução para que os testes sejam realizados, pois os cenários atuais utilizam o frontend e o backend reais, sem substituir as respostas da API por mocks.

Um ponto importante para a manutenção é alinhar a configuração `baseUrl` com a porta publicada pelo Docker Compose, que atualmente é `8080`, e eliminar a ambiguidade causada pelo arquivo de configuração antigo localizado dentro da pasta `cypress`.