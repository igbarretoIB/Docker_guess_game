# Jest — Testes automatizados do Frontend

## 1. Introdução

O **Jest** é um framework de testes automatizados para JavaScript e TypeScript. Ele permite executar testes, verificar resultados esperados, simular dependências externas e medir a cobertura do código.

No Guess Game, o Jest é utilizado para testar componentes do frontend desenvolvido com React e TypeScript.

A estratégia de testes combina o Jest com outras bibliotecas:

| Tecnologia | Responsabilidade |
|---|---|
| Jest | Executar os testes, realizar verificações, gerenciar mocks e medir cobertura. |
| React Testing Library | Renderizar componentes React e consultar elementos da interface. |
| jest-dom | Disponibilizar verificações específicas para elementos do DOM. |
| jest-fetch-mock | Simular requisições realizadas pela função `fetch`. |
| jsdom | Disponibilizar um ambiente DOM simulado para os testes. |

A configuração e os arquivos de teste estão organizados da seguinte forma:

```text
frontend/
│
├── jest.config.ts
│
├── package.json
│
└── src/
    │
    ├── setupTests.ts
    ├── App.tsx
    ├── App.test.tsx
    │
    ├── components/
    │   ├── Home.tsx
    │   ├── Maker.tsx
    │   ├── Breaker.tsx
    │   └── Breaker.test.tsx
    │
    └── mocks/
        └── handlers.ts
```

Atualmente, existem seis testes distribuídos em dois arquivos:

| Arquivo | Quantidade | O que verifica |
|---|---:|---|
| `App.test.tsx` | 3 | Presença dos links Home, Maker e Breaker. |
| `Breaker.test.tsx` | 3 | Renderização do componente, envio de palpite com resposta correta e tratamento de HTTP 404. |
| **Total** | **6** | Testes automatizados do frontend. |

Não existe um arquivo `Maker.test.tsx` nesta versão do projeto. Portanto, o componente Maker ainda não possui testes Jest próprios.

## 2. O que é Jest?

O Jest é um framework que fornece a infraestrutura necessária para executar testes automatizados.

Entre seus principais recursos estão:

- **Test Runner:** identifica e executa os arquivos de teste.
- **Assertions:** compara os resultados obtidos com os resultados esperados.
- **Matchers:** disponibiliza métodos para verificar valores, objetos e elementos.
- **Mocks:** substitui funções e dependências por implementações simuladas.
- **Spies:** permite observar chamadas e argumentos de funções.
- **Setup e teardown:** executa configurações antes e depois dos testes.
- **Testes assíncronos:** permite verificar operações que utilizam Promises.
- **Coverage:** mede quais partes do código foram executadas durante os testes.
- **Watch mode:** monitora alterações e executa novamente os testes quando necessário.

### 2.1. Estrutura básica de um teste

Um teste simples pode ser escrito assim:

```typescript
test('deve somar dois números', () => {
    const resultado = 2 + 3;

    expect(resultado).toBe(5);
});
```

Nesse exemplo:

- `test()` declara um cenário de teste.
- O primeiro argumento descreve o comportamento esperado.
- O segundo argumento contém a função executada pelo Jest.
- `expect()` recebe o resultado que será verificado.
- `toBe()` compara o valor obtido com o valor esperado.

Se a expressão produzir `5`, o teste passa. Caso contrário, o Jest registra uma falha.

### 2.2. `test()`

A função `test()` declara um teste individual.

```typescript
test('deve verificar uma condição', () => {
    expect(true).toBe(true);
});
```

Também é possível utilizar `it()`, que funciona como uma alternativa de nomenclatura:

```typescript
it('deve verificar uma condição', () => {
    expect(true).toBe(true);
});
```

No projeto Guess Game, os arquivos utilizam `test()`.

### 2.3. `expect()`

A função `expect()` inicia uma verificação.

```typescript
expect(10).toBe(10);
```

Ela recebe o valor real e permite encadear um matcher para comparar esse valor com o resultado esperado.

### 2.4. Matchers

Matchers são métodos utilizados para verificar os resultados dos testes.

Alguns exemplos:

| Matcher | Finalidade |
|---|---|
| `toBe()` | Compara valores primitivos. |
| `toEqual()` | Compara estruturas e objetos. |
| `toBeTruthy()` | Verifica se um valor é verdadeiro em contexto booleano. |
| `toBeFalsy()` | Verifica se um valor é falso em contexto booleano. |
| `toContain()` | Verifica se um elemento está presente em uma coleção ou string. |
| `toHaveBeenCalled()` | Verifica se uma função simulada foi chamada. |
| `toHaveBeenCalledWith()` | Verifica os argumentos utilizados em uma chamada. |
| `toThrow()` | Verifica se uma função lança uma exceção. |

O projeto também utiliza matchers fornecidos pelo `@testing-library/jest-dom`, como `toBeInTheDocument()`.

## 3. Jest e React Testing Library

O Jest executa os testes, mas a renderização dos componentes React é realizada pela React Testing Library.

Essa biblioteca permite testar a interface por meio dos elementos que o usuário consegue observar e utilizar.

No projeto, são utilizadas funções como:

| Função | Finalidade |
|---|---|
| `render()` | Renderiza um componente React no ambiente de testes. |
| `screen` | Permite localizar elementos da interface. |
| `getByText()` | Localiza um elemento pelo texto apresentado. |
| `getByLabelText()` | Localiza um campo associado a um rótulo. |
| `getByRole()` | Localiza um elemento por seu papel semântico. |
| `fireEvent` | Simula eventos, como alteração de campos e cliques. |
| `waitFor()` | Aguarda uma condição ser satisfeita em operações assíncronas. |

Exemplo:

```tsx
import { render, screen } from '@testing-library/react';
import React from 'react';

import App from './App';

test('deve renderizar a aplicação', () => {
    render(<App />);

    const elemento = screen.getByText(/Home/i);

    expect(elemento).toBeInTheDocument();
});
```

Nesse exemplo:

1. `render(<App />)` renderiza a aplicação.
2. `screen.getByText(/Home/i)` procura um elemento que contenha o texto Home.
3. `toBeInTheDocument()` verifica se o elemento está presente no DOM.

A expressão `/Home/i` é uma expressão regular. O modificador `i` faz a busca ignorar diferenças entre letras maiúsculas e minúsculas.

## 4. Dependências do projeto

As dependências utilizadas pelos testes estão declaradas em:

```text
frontend/package.json
```

Entre as dependências relevantes estão:

```json
{
    "dependencies": {
        "@testing-library/react": "^13.4.0",
        "jest": "^29.7.0",
        "react": "^18.2.0",
        "react-dom": "^18.2.0",
        "react-scripts": "5.0.1"
    },
    "devDependencies": {
        "@testing-library/jest-dom": "^6.6.3",
        "@types/jest": "^29.5.12",
        "jest-fetch-mock": "^3.0.3",
        "typescript": "^4.4.2"
    }
}
```

O projeto também possui `@testing-library/user-event`, mas os testes atuais utilizam `fireEvent` para simular as interações.

### 4.1. Funções das dependências

**Jest**

Executa os testes e fornece as funções `test()`, `expect()`, os matchers e os recursos de mocking.

**React Testing Library**

Renderiza os componentes React e disponibiliza funções para localizar e interagir com os elementos da interface.

**jest-dom**

Adiciona matchers específicos para elementos HTML, como:

```typescript
expect(element).toBeInTheDocument();
```

**jest-fetch-mock**

Intercepta chamadas realizadas por `fetch` e permite definir respostas simuladas.

**TypeScript**

Permite utilizar tipagem estática nos arquivos `.ts` e `.tsx`.

## 5. Configuração do Jest: `jest.config.ts`

O arquivo:

```text
frontend/jest.config.ts
```

contém uma configuração do Jest escrita em TypeScript.

O trecho principal é:

```typescript
import type { Config } from 'jest';

const config: Config = {
    clearMocks: true,
    collectCoverage: true,
    coverageDirectory: "coverage",
    coverageProvider: "v8",
    resetMocks: false,
    setupFilesAfterEnv: ['./src/setupTests.ts'],
};

export default config;
```

O restante do arquivo contém comentários e exemplos de outras propriedades de configuração que não estão habilitadas.

### 5.1. Importação do tipo `Config`

```typescript
import type { Config } from 'jest';
```

Importa o tipo `Config` do Jest.

Ele permite verificar se as propriedades declaradas no objeto de configuração correspondem às opções reconhecidas pelo framework.

A palavra-chave `type` indica que a importação é utilizada somente para tipagem.

### 5.2. `clearMocks`

```typescript
clearMocks: true,
```

Determina que o Jest limpe automaticamente o histórico das chamadas de funções simuladas antes de cada teste.

Isso inclui informações como:

- Quantidade de chamadas.
- Argumentos utilizados.
- Contextos das chamadas.
- Resultados registrados.

O objetivo é evitar que o histórico de um teste interfira nas verificações de outro.

É importante distinguir `clearMocks` de `resetMocks`:

- `clearMocks` limpa o histórico das chamadas.
- `resetMocks` também redefine as implementações das funções simuladas.

### 5.3. `collectCoverage`

```typescript
collectCoverage: true,
```

Habilita a coleta de informações de cobertura durante a execução dos testes.

A cobertura permite identificar quais partes do código foram executadas.

Entretanto, cobertura não é sinônimo de qualidade: uma linha pode ser executada sem que o teste verifique adequadamente seu comportamento.

### 5.4. `coverageDirectory`

```typescript
coverageDirectory: "coverage",
```

Define o diretório utilizado para armazenar os relatórios de cobertura.

No projeto, o diretório é:

```text
frontend/coverage/
```

### 5.5. `coverageProvider`

```typescript
coverageProvider: "v8",
```

Define o mecanismo utilizado para instrumentar e coletar informações de cobertura.

O valor `v8` utiliza recursos do mecanismo JavaScript V8.

### 5.6. `resetMocks`

```typescript
resetMocks: false,
```

Determina que o Jest não redefina automaticamente a implementação dos mocks antes de cada teste.

Essa configuração é importante para interpretar corretamente o comentário existente em `setupTests.ts`.

O comentário desse arquivo diz:

```typescript
// we have `resetMocks` as true, so between each test, it is reset
```

Entretanto, a configuração efetiva declarada em `jest.config.ts` é `false`.

Portanto, o comentário está desatualizado e deveria ser corrigido para não induzir a uma interpretação incorreta.

### 5.7. `setupFilesAfterEnv`

```typescript
setupFilesAfterEnv: ['./src/setupTests.ts'],
```

Indica o arquivo que deve ser executado depois que o ambiente de testes e o framework Jest estiverem inicializados.

No projeto, esse arquivo é:

```text
src/setupTests.ts
```

Ele configura os matchers do jest-dom e o mock global da função `fetch`.

### 5.8. Outras configurações comentadas

O arquivo contém diversas propriedades documentadas, mas comentadas.

Exemplos:

```typescript
// automock: false,

// coverageThreshold: undefined,

// verbose: undefined,

// testEnvironment: "jest-environment-node",
```

Uma propriedade comentada não deve ser interpretada como uma configuração explicitamente habilitada pelo arquivo.

Por exemplo, o projeto não declara um `coverageThreshold`. Portanto, não existe nesse arquivo uma exigência de percentual mínimo de cobertura.

### 5.9. Atenção: configuração do Jest e `react-scripts`

O `package.json` declara o seguinte script:

```json
"test": "react-scripts test"
```

Isso significa que o comando `npm test` é executado por meio do ambiente de testes gerenciado pelo Create React App (`react-scripts`).

O arquivo `jest.config.ts` existe no projeto, mas sua presença não garante que todas as opções nele declaradas sejam utilizadas automaticamente pelo comando `react-scripts test`.

O Create React App gerencia sua própria configuração do Jest e possui regras específicas para personalização.

Por isso, é importante diferenciar:

- **Configuração declarada:** propriedades existentes em `jest.config.ts`.
- **Configuração efetiva:** propriedades realmente utilizadas pelo processo que executa os testes.

Para não assumir que o arquivo personalizado está sendo carregado, verifique o comportamento do comando:

```powershell
npm test -- --watchAll=false
```

Caso seja necessário utilizar diretamente uma configuração personalizada do Jest, deve-se verificar a compatibilidade do formato TypeScript e do ambiente de execução, em vez de presumir que o script do Create React App a carregará.

## 6. Configuração do ambiente: `setupTests.ts`

O arquivo:

```text
frontend/src/setupTests.ts
```

prepara o ambiente utilizado pelos testes.

Seu conteúdo é:

```typescript
import '@testing-library/jest-dom';
import fetchMock from 'jest-fetch-mock';

// jest-dom adds custom jest matchers for asserting on DOM nodes.
// allows you to do things like:
// expect(element).toHaveTextContent(/react/i)
// learn more: https://github.com/testing-library/jest-dom


// Intercepta fetch para que os testes possam definir respostas sem acessar a API real.
fetchMock.enableMocks();
global.fetch = require('jest-fetch-mock');


beforeEach(() => {
  // we have `resetMocks` as true, so between each test, it is reset
  fetchMock.enableMocks();
  // trial and error found that need to do both enable and do before each test
  fetchMock.doMock();
});
```

Esse arquivo contém três responsabilidades principais:

1. Registrar matchers adicionais para testar elementos HTML.
2. Habilitar a simulação de requisições HTTP com `jest-fetch-mock`.
3. Preparar novamente o mock de `fetch` antes de cada teste.

### 6.1. Importação do jest-dom

```typescript
import '@testing-library/jest-dom';
```

Carrega os matchers adicionais da biblioteca `@testing-library/jest-dom`.

Com essa importação, os testes podem utilizar verificações como:

```typescript
expect(element).toBeInTheDocument();
```

Sem essa biblioteca, o Jest não disponibiliza nativamente esse matcher específico.

### 6.2. Importação do jest-fetch-mock

```typescript
import fetchMock from 'jest-fetch-mock';
```

Importa a biblioteca responsável por simular a função `fetch`.

Normalmente, `fetch` realiza requisições HTTP para serviços externos, como o backend Flask.

Durante os testes, não é desejável depender necessariamente de um backend em execução.

Com o mock, é possível definir previamente qual resposta será retornada.

Por exemplo:

```typescript
fetchMock.mockResponseOnce(
    JSON.stringify({ result: 'Correct' })
);
```

Quando o componente executar `fetch`, receberá a resposta simulada em vez de realizar uma requisição real.

### 6.3. `enableMocks()`

```typescript
fetchMock.enableMocks();
```

Habilita a substituição da função `fetch` pela implementação simulada da biblioteca.

Isso permite que os testes controlem as respostas das requisições.

### 6.4. Substituição de `global.fetch`

```typescript
global.fetch = require('jest-fetch-mock');
```

Atribui a implementação do `jest-fetch-mock` à função global `fetch`.

Dessa maneira, quando os componentes chamarem:

```typescript
fetch(url, options);
```

a chamada poderá ser interceptada e controlada pelo mock.

### 6.5. `beforeEach()`

```typescript
beforeEach(() => {
    fetchMock.enableMocks();
    fetchMock.doMock();
});
```

O `beforeEach()` é uma função disponibilizada pelo Jest.

Ela executa seu conteúdo antes de cada teste.

No projeto, essa etapa:

- Habilita novamente os mocks de `fetch`.
- Solicita que o `jest-fetch-mock` intercepte as chamadas.

Isso ajuda a manter a configuração do mock disponível para os diferentes cenários.

É importante observar que `beforeEach()` não é o mesmo que `resetMocks`.

A configuração `resetMocks: false` continua válida. O comportamento de preparação de `fetch` é realizado explicitamente pelo código do `setupTests.ts`.

### 6.6. Uma observação sobre o comentário do arquivo

O comentário:

```typescript
// we have `resetMocks` as true, so between each test, it is reset
```

não corresponde à configuração encontrada em `jest.config.ts`:

```typescript
resetMocks: false,
```

O comentário deve ser atualizado para descrever o que realmente acontece: o mock de `fetch` é habilitado novamente pelo `beforeEach()`.

## 7. Mocks e simulação de requisições

### 7.1. O que é um mock?

Um mock é uma implementação simulada utilizada durante um teste.

Ele substitui uma dependência real por um comportamento controlado.

Por exemplo, o componente `Breaker` utiliza `fetch` para enviar palpites ao backend.

Em produção, essa chamada acessa uma API Flask.

Nos testes, não é necessário iniciar o Flask para verificar como o componente reage a uma resposta correta ou a um erro HTTP.

O mock permite simular esses resultados.

### 7.2. Simulando uma resposta de sucesso

O `jest-fetch-mock` oferece o método:

```typescript
fetch.mockResponseOnce(
    JSON.stringify({ result: 'Correct' })
);
```

Esse comando prepara uma resposta para a próxima chamada de `fetch`.

A resposta simulada possui o seguinte JSON:

```json
{
    "result": "Correct"
}
```

O componente pode então processar o retorno normalmente.

### 7.3. Simulando um erro HTTP

Também é possível simular uma resposta com status HTTP específico:

```typescript
fetch.mockResponseOnce(
    JSON.stringify({ error: 'Game not found' }),
    { status: 404 }
);
```

Nesse caso, o mock representa uma resposta HTTP 404.

Isso permite verificar se o componente apresenta a mensagem de erro esperada.

### 7.4. Por que utilizar mocks?

Sem mocks, os testes de interface poderiam depender de:

- Backend Flask em execução.
- Endereço correto da API.
- Conectividade de rede.
- Banco de dados disponível.
- Dados previamente cadastrados.
- Estado externo da aplicação.

Com mocks, o teste consegue verificar o comportamento do frontend de maneira controlada.

Isso não substitui testes de integração entre frontend e backend. Apenas permite testar o comportamento do componente sem depender de uma API real.

## 8. MSW: arquivo `handlers.ts`

O projeto também possui:

```text
frontend/src/mocks/handlers.ts
```

Esse arquivo contém exemplos de handlers do MSW (*Mock Service Worker*).

Seu conteúdo está comentado:

```typescript
// Handlers MSW de exemplo. Permanecem comentados e não são ativados nesta versão.
// import { rest } from 'msw';

// export const handlers = [
//   rest.get('/api/game/:id', (req, res, ctx) => {
//     const { id } = req.params;
//     return res(
//       ctx.json({ id, word: 'apple' })
//     );
//   }),
//   // Add more request handlers as needed
// ];
```

### 8.1. O que é MSW?

O MSW é uma biblioteca utilizada para interceptar requisições de rede e fornecer respostas simuladas.

Ele pode ser utilizado para simular APIs sem precisar implementar um backend real durante os testes.

Por exemplo, um handler pode interceptar uma requisição GET e devolver um JSON.

### 8.2. O que existe no projeto?

Apesar da existência do arquivo `handlers.ts`, os exemplos estão comentados.

Além disso, o projeto não apresenta a configuração de inicialização desses handlers na suíte atual.

O `package.json` também não declara o MSW como dependência.

Portanto, o MSW não está sendo utilizado efetivamente nos testes atuais.

O mecanismo de simulação de requisições utilizado pelo `Breaker.test.tsx` é o `jest-fetch-mock`.

Essa distinção é importante para não documentar o MSW como parte ativa da estratégia de testes.

## 9. Testes da aplicação: `App.test.tsx`

O arquivo:

```text
frontend/src/App.test.tsx
```

contém três testes relacionados à renderização dos links de navegação da aplicação.

Seu conteúdo é:

```tsx
// Testes de renderização da aplicação raiz e dos links de navegação.
// React Testing Library consulta a interface como um usuário faria,
// procurando elementos pelo texto apresentado na tela.
import { render, screen } from '@testing-library/react';
import App from './App';
import React from 'react';

// Verifica que o link Home está presente após renderizar a aplicação.
test('renders home link', () => {
  render(
    <App />
  );
  const homeLink = screen.getByText(/Home/i);
  expect(homeLink).toBeInTheDocument();
});

// Verifica que o link Maker direciona visualmente para a área de criação.
test('renders maker link', () => {
  render(
    <App />
  );
  const makerLink = screen.getByText(/Maker/i);
  expect(makerLink).toBeInTheDocument();
});

// Verifica que o link Breaker está presente no menu principal.
test('renders breaker link', () => {
  render(
    <App />
  );
  const breakerLink = screen.getByText(/Breaker/i);
  expect(breakerLink).toBeInTheDocument();
});
```

### 9.1. Importações

```tsx
import { render, screen } from '@testing-library/react';
import App from './App';
import React from 'react';
```

As importações possuem as seguintes funções:

- `render`: renderiza o componente React.
- `screen`: disponibiliza métodos para localizar elementos.
- `App`: componente principal que será testado.
- `React`: biblioteca utilizada pelo frontend.

### 9.2. Teste do link Home

```tsx
test('renders home link', () => {
  render(
    <App />
  );

  const homeLink = screen.getByText(/Home/i);

  expect(homeLink).toBeInTheDocument();
});
```

O teste renderiza o componente principal:

```tsx
render(<App />);
```

Em seguida, procura um elemento que apresente o texto Home:

```tsx
const homeLink = screen.getByText(/Home/i);
```

Por fim, verifica se ele está presente no DOM:

```tsx
expect(homeLink).toBeInTheDocument();
```

Se o elemento não existir, o teste falha.

### 9.3. Teste do link Maker

```tsx
test('renders maker link', () => {
  render(
    <App />
  );

  const makerLink = screen.getByText(/Maker/i);

  expect(makerLink).toBeInTheDocument();
});
```

Esse teste verifica se o texto Maker aparece após a renderização do componente principal.

Ele confirma a presença do elemento na interface, mas não verifica se o clique efetivamente navega para a rota `/maker`.

### 9.4. Teste do link Breaker

```tsx
test('renders breaker link', () => {
  render(
    <App />
  );

  const breakerLink = screen.getByText(/Breaker/i);

  expect(breakerLink).toBeInTheDocument();
});
```

Esse teste verifica a presença do link Breaker na aplicação.

Assim como os demais, não executa uma navegação real nem verifica o destino do link.

### 9.5. O que os testes de App verificam?

| Teste | Verificação |
|---|---|
| `renders home link` | O texto Home aparece no DOM. |
| `renders maker link` | O texto Maker aparece no DOM. |
| `renders breaker link` | O texto Breaker aparece no DOM. |

Portanto, os testes verificam a presença dos elementos, mas não testam:

- Se os links possuem os destinos corretos.
- Se a navegação entre as rotas funciona.
- Se os componentes Home, Maker e Breaker são carregados após o clique.
- Se existe uma rota para páginas inexistentes.

Esses comportamentos podem ser adicionados em testes futuros.

## 10. Testes do componente Breaker: `Breaker.test.tsx`

O arquivo:

```text
frontend/src/components/Breaker.test.tsx
```

contém três testes:

1. Verificação da renderização do componente.
2. Envio de um palpite com resposta correta.
3. Tratamento de uma resposta HTTP 404.

O conteúdo é:

```tsx
// Testes unitários do componente Breaker.
// As respostas HTTP são simuladas com jest-fetch-mock para não depender
// de um backend Flask em execução durante a suíte de testes.
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import Breaker from './Breaker';
import React from 'react';

test('renders Breaker component', () => {
  render(<Breaker />);
  const breakerComponent = screen.getByText(/Guess the Word/i);
  expect(breakerComponent).toBeInTheDocument();
});

// Import FetchMock type
import { FetchMock } from 'jest-fetch-mock';

// Create fetch constant with correct type
const fetch = global.fetch as FetchMock;

// Simula um retorno correto da API e valida a mensagem renderizada.
test('submits guess and displays result', async () => {
  fetch.mockResponseOnce(JSON.stringify({ result: 'Correct' }));

  const { getByLabelText, getByText, getByRole } = render(<Breaker />);

  fireEvent.change(getByLabelText(/game id/i), { target: { value: '1' } });
  fireEvent.change(getByLabelText(/your guess/i), { target: { value: 'apple' } });
  fireEvent.click(getByRole('button', { name: /submit guess/i }));

  await waitFor(() => getByText(/result: correct/i));
});

// Simula o HTTP 404 e verifica a mensagem de jogo inexistente.
test('handles 404 error when game is not found', async () => {
  fetch.mockResponseOnce(JSON.stringify({ error: 'Game not found' }), { status: 404 });

  const { getByLabelText, getByText, getByRole } = render(<Breaker />);
  console.error = jest.fn();
  fireEvent.change(getByLabelText(/game id/i), { target: { value: '1' } });
  fireEvent.change(getByLabelText(/your guess/i), { target: { value: 'apple' } });
  fireEvent.click(getByRole('button', { name: /submit guess/i }));

  await waitFor(() => getByText(/Game not found/i));
});
```

### 10.1. Importações

```tsx
import {
  render,
  screen,
  fireEvent,
  waitFor
} from '@testing-library/react';

import Breaker from './Breaker';
import React from 'react';
```

As funções utilizadas são:

- `render()`: renderiza o componente.
- `screen`: permite localizar elementos na interface. É importado, embora não seja utilizado diretamente nos três testes deste arquivo.
- `fireEvent`: simula eventos nos elementos.
- `waitFor()`: aguarda a conclusão de operações assíncronas.
- `Breaker`: componente que será testado.

### 10.2. Teste de renderização

```tsx
test('renders Breaker component', () => {
  render(<Breaker />);

  const breakerComponent = screen.getByText(/Guess the Word/i);

  expect(breakerComponent).toBeInTheDocument();
});
```

Esse teste verifica se o componente Breaker apresenta o texto:

```text
Guess the Word
```

Primeiro, o componente é renderizado:

```tsx
render(<Breaker />);
```

Depois, o texto é procurado:

```tsx
screen.getByText(/Guess the Word/i);
```

Por fim, verifica-se se o elemento está presente no DOM:

```tsx
expect(breakerComponent).toBeInTheDocument();
```

Esse teste valida a renderização inicial do componente, mas não verifica o envio de palpites.

### 10.3. Tipagem do mock de fetch

```tsx
import { FetchMock } from 'jest-fetch-mock';

const fetch = global.fetch as FetchMock;
```

O tipo `FetchMock` é importado da biblioteca `jest-fetch-mock`.

A variável:

```tsx
const fetch = global.fetch as FetchMock;
```

utiliza uma asserção de tipo do TypeScript.

Isso informa ao compilador que `global.fetch` deve ser tratado como uma instância compatível com `FetchMock`.

Assim, o código consegue acessar métodos específicos da biblioteca, como:

```tsx
fetch.mockResponseOnce();
```

A asserção de tipo não cria um mock por conta própria. A configuração que substitui a função global `fetch` é realizada pelo `setupTests.ts`.

### 10.4. Teste de envio de palpite com sucesso

Código:

```tsx
test('submits guess and displays result', async () => {
  fetch.mockResponseOnce(JSON.stringify({ result: 'Correct' }));

  const { getByLabelText, getByText, getByRole } = render(<Breaker />);

  fireEvent.change(getByLabelText(/game id/i), {
    target: { value: '1' }
  });

  fireEvent.change(getByLabelText(/your guess/i), {
    target: { value: 'apple' }
  });

  fireEvent.click(getByRole('button', { name: /submit guess/i }));

  await waitFor(() => getByText(/result: correct/i));
});
```

Esse teste verifica se o componente consegue enviar um palpite e apresentar o resultado retornado pela API.

#### Etapa 1: preparar a resposta simulada

```tsx
fetch.mockResponseOnce(
  JSON.stringify({ result: 'Correct' })
);
```

O mock é configurado para devolver:

```json
{
    "result": "Correct"
}
```

Essa resposta simula o retorno do backend Flask quando um palpite está correto.

O método `mockResponseOnce()` prepara uma resposta para a próxima chamada de `fetch`.

#### Etapa 2: renderizar o componente

```tsx
const { getByLabelText, getByText, getByRole } = render(<Breaker />);
```

O componente Breaker é renderizado.

O retorno de `render()` fornece funções para localizar os elementos:

- `getByLabelText()`: procura campos associados a rótulos.
- `getByText()`: procura elementos pelo conteúdo textual.
- `getByRole()`: procura elementos pelo papel semântico.

#### Etapa 3: preencher o identificador da partida

```tsx
fireEvent.change(
  getByLabelText(/game id/i),
  { target: { value: '1' } }
);
```

O teste localiza o campo identificado por `Game ID:` e simula uma alteração de seu valor.

O identificador utilizado é:

```text
1
```

Ele é um dado fictício utilizado apenas no teste.

#### Etapa 4: preencher o palpite

```tsx
fireEvent.change(
  getByLabelText(/your guess/i),
  { target: { value: 'apple' } }
);
```

O teste localiza o campo `Your Guess:` e insere o valor:

```text
apple
```

#### Etapa 5: clicar no botão

```tsx
fireEvent.click(
  getByRole('button', { name: /submit guess/i })
);
```

O teste localiza o botão pelo papel semântico `button` e pelo texto `Submit Guess`.

Em seguida, simula o clique.

Esse evento aciona o manipulador de envio do formulário do componente Breaker.

O componente executa a chamada `fetch`, que recebe a resposta simulada previamente configurada.

#### Etapa 6: aguardar o resultado

```tsx
await waitFor(
  () => getByText(/result: correct/i)
);
```

O envio do formulário é assíncrono.

Por isso, o teste utiliza `waitFor()` para aguardar até que o texto esperado apareça na interface.

O `waitFor()` repete a verificação durante um intervalo limitado, até que a condição seja satisfeita ou ocorra timeout.

O resultado esperado é:

```text
Result: Correct
```

Esse teste confirma que o componente consegue processar uma resposta simulada de sucesso e apresentar o resultado na interface.

### 10.5. Teste de erro HTTP 404

Código:

```tsx
test('handles 404 error when game is not found', async () => {
  fetch.mockResponseOnce(
    JSON.stringify({ error: 'Game not found' }),
    { status: 404 }
  );

  const { getByLabelText, getByText, getByRole } = render(<Breaker />);

  console.error = jest.fn();

  fireEvent.change(getByLabelText(/game id/i), {
    target: { value: '1' }
  });

  fireEvent.change(getByLabelText(/your guess/i), {
    target: { value: 'apple' }
  });

  fireEvent.click(
    getByRole('button', { name: /submit guess/i })
  );

  await waitFor(() => getByText(/Game not found/i));
});
```

Esse teste verifica o comportamento do componente quando o backend informa que uma partida não foi encontrada.

#### Etapa 1: preparar uma resposta HTTP 404

```tsx
fetch.mockResponseOnce(
  JSON.stringify({ error: 'Game not found' }),
  { status: 404 }
);
```

O mock retorna um JSON com uma mensagem de erro e o status HTTP 404.

A resposta simulada é equivalente a:

```json
{
    "error": "Game not found"
}
```

O status é definido separadamente:

```tsx
{ status: 404 }
```

#### Etapa 2: renderizar o componente

```tsx
const { getByLabelText, getByText, getByRole } = render(<Breaker />);
```

O componente é renderizado para que os campos e o botão estejam disponíveis para interação.

#### Etapa 3: substituir `console.error`

```tsx
console.error = jest.fn();
```

Essa instrução substitui temporariamente `console.error` por uma função simulada do Jest.

O componente utiliza `console.error` no tratamento de exceções.

A substituição evita que a mensagem de erro seja impressa normalmente durante esse teste.

Entretanto, essa substituição não verifica se `console.error` foi chamado. Ela apenas substitui a função.

#### Etapa 4: preencher os campos

```tsx
fireEvent.change(getByLabelText(/game id/i), {
  target: { value: '1' }
});

fireEvent.change(getByLabelText(/your guess/i), {
  target: { value: 'apple' }
});
```

O teste preenche o identificador da partida e o palpite.

Os valores são fictícios e utilizados para acionar o fluxo de envio.

#### Etapa 5: enviar o formulário

```tsx
fireEvent.click(
  getByRole('button', { name: /submit guess/i })
);
```

O clique aciona o manipulador de envio do formulário.

A chamada `fetch` recebe a resposta simulada com status 404.

No componente Breaker, a resposta 404 provoca uma exceção com a mensagem:

```text
Game not found
```

O bloco `catch` trata essa exceção e atualiza o estado de erro.

#### Etapa 6: verificar a mensagem

```tsx
await waitFor(
  () => getByText(/Game not found/i)
);
```

O teste aguarda até que a mensagem `Game not found` apareça na interface.

Esse cenário confirma que o componente apresenta uma mensagem de erro quando a API retorna HTTP 404.

## 11. Resumo dos testes existentes

A suíte atual possui seis testes:

### 11.1. Testes de App

| Teste | Comportamento verificado |
|---|---|
| `renders home link` | Presença do link Home. |
| `renders maker link` | Presença do link Maker. |
| `renders breaker link` | Presença do link Breaker. |

### 11.2. Testes de Breaker

| Teste | Comportamento verificado |
|---|---|
| `renders Breaker component` | Presença do texto Guess the Word. |
| `submits guess and displays result` | Envio do palpite e apresentação de `Result: Correct`. |
| `handles 404 error when game is not found` | Apresentação de `Game not found` quando a API retorna HTTP 404. |

### 11.3. Funcionalidades ainda sem cobertura específica

A estrutura atual não possui testes Jest próprios para:

- Componente `Maker`.
- Componente `Home`.
- Navegação efetiva entre as rotas.
- Criação de uma partida pelo componente Maker.
- Timeout da requisição de criação de partida.
- Erros de rede durante o envio de palpites.
- Respostas HTTP diferentes de 404.
- Validações de campos vazios.
- Diferentes mensagens de erro retornadas pelo backend.
- Comportamento do frontend integrado a um backend real.

## 12. Como executar os testes

Os comandos devem ser executados no diretório `frontend`.

### 12.1. Acessar o frontend

```powershell
cd frontend
```

### 12.2. Executar os testes

O `package.json` declara:

```json
"scripts": {
    "test": "react-scripts test"
}
```

Portanto, o comando principal é:

```powershell
npm test
```

O Create React App pode iniciar o modo interativo de testes, aguardando alterações nos arquivos.

Para executar uma vez e finalizar:

```powershell
npm test -- --watchAll=false
```

### 12.3. Executar testes em modo de observação

```powershell
npm test
```

No modo interativo, o Jest pode monitorar alterações nos arquivos e executar novamente os testes relacionados.

### 12.4. Executar testes com cobertura

Como a configuração declarada contém:

```typescript
collectCoverage: true
```

o ambiente que efetivamente utilizar essa configuração deverá coletar informações de cobertura.

Também é possível solicitar a cobertura explicitamente pelo comando:

```powershell
npm test -- --coverage --watchAll=false
```

O relatório pode ser disponibilizado no diretório:

```text
frontend/coverage/
```

A geração e o formato exato do relatório dependem da configuração efetivamente utilizada pelo `react-scripts`.

### 12.5. Executar os testes e o container do frontend

Execute os testes no diretório `frontend`, com as dependências de
desenvolvimento instaladas:

```powershell
cd frontend
npm ci
npm test -- --watchAll=false
```

O container final do frontend usa a imagem NGINX e recebe apenas o build
estático, não o Node.js, as dependências ou os fontes de teste. Por isso,
`docker compose exec frontend npm test` não é um comando válido para essa
imagem. O mesmo limite vale para o container frontend do Kubernetes.

## 13. Boas práticas e melhorias

A suíte atual já verifica comportamentos importantes, mas pode ser ampliada.

| Melhoria | Benefício |
|---|---|
| Criar `Maker.test.tsx` | Verificar a criação de partidas e o tratamento de falhas. |
| Criar testes para Home | Verificar a renderização da página inicial. |
| Testar navegação do App | Verificar se os links realmente levam às rotas esperadas. |
| Testar falhas de rede | Verificar como os componentes reagem quando `fetch` rejeita a Promise. |
| Testar outros status HTTP | Verificar respostas diferentes de 404. |
| Verificar chamadas de fetch | Conferir URL, método HTTP e corpo enviados ao backend. |
| Melhorar o isolamento dos mocks | Evitar que configurações de um teste afetem outro. |
| Configurar limite de cobertura | Estabelecer um percentual mínimo de cobertura, caso seja necessário. |

### 13.1. Melhorar o teste de navegação

Atualmente, o teste do link Maker verifica somente se o texto aparece.

Uma evolução seria verificar seu destino:

```tsx
import { render, screen } from '@testing-library/react';
import App from './App';
import React from 'react';

test('Maker deve apontar para a rota correta', () => {
    render(<App />);

    const makerLink = screen.getByRole('link', {
        name: /maker/i
    });

    expect(makerLink).toHaveAttribute('href', '/maker');
});
```

Esse teste verifica se o elemento possui o atributo `href` esperado.

Ele ainda não comprova sozinho que a navegação funciona; para isso, seria necessário testar a interação e a renderização da rota de destino.

### 13.2. Melhorar a verificação das requisições

Além de verificar a mensagem exibida, é possível conferir os parâmetros enviados ao backend.

Por exemplo:

```tsx
expect(fetch).toHaveBeenCalledWith(
    expect.stringContaining('/guess/1'),
    expect.objectContaining({
        method: 'POST'
    })
);
```

Essa verificação confirma que o componente chamou `fetch` com uma URL contendo o identificador da partida e com o método HTTP POST.

### 13.3. Melhorar o isolamento dos mocks

No teste de erro HTTP 404, o código substitui:

```tsx
console.error = jest.fn();
```

Uma melhoria seria utilizar o mecanismo de spy do Jest:

```tsx
const consoleErrorSpy = jest
    .spyOn(console, 'error')
    .mockImplementation(() => {});
```

Depois do teste, a implementação original deve ser restaurada:

```tsx
consoleErrorSpy.mockRestore();
```

Isso evita deixar a função global `console.error` substituída para outros testes.

Também é importante avaliar o ciclo de vida dos mocks de `fetch`, garantindo que cada teste configure explicitamente a resposta necessária.

## 14. Conclusão

O frontend do Guess Game utiliza Jest em conjunto com React Testing Library, jest-dom e jest-fetch-mock.

A configuração é organizada em três partes principais:

- `jest.config.ts`: declara opções de configuração do Jest, incluindo coleta de cobertura e o arquivo de preparação.
- `setupTests.ts`: registra matchers do jest-dom e prepara a simulação global de `fetch`.
- Arquivos `.test.tsx`: implementam os cenários de teste dos componentes.

A suíte atual possui seis testes:

- Três testes em `App.test.tsx`, que verificam a presença dos links de navegação.
- Três testes em `Breaker.test.tsx`, que verificam a renderização do componente, uma resposta correta e o tratamento de HTTP 404.

O projeto também possui um arquivo `handlers.ts` com exemplos de MSW, mas os handlers estão comentados e não fazem parte da execução atual.

Dessa forma, os testes Jest verificam principalmente a renderização e alguns comportamentos do componente Breaker, utilizando respostas simuladas para não depender de um backend Flask em execução.

A estratégia pode evoluir com testes para Maker, navegação, falhas de rede, validações e integração entre frontend e backend.