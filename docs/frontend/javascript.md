# JavaScript — Linguagem de programação do frontend

## 1. O que é JavaScript?

JavaScript é uma linguagem de programação utilizada para implementar comportamento, lógica e interatividade em aplicações.

No desenvolvimento web, ela é executada principalmente no navegador e permite que uma página responda às ações do usuário, processe informações, atualize a interface e se comunique com serviços externos.

As três tecnologias fundamentais do frontend possuem responsabilidades diferentes:

| Tecnologia | Responsabilidade |
|---|---|
| HTML | Define a estrutura e o conteúdo da página |
| CSS | Define a apresentação visual e o layout |
| JavaScript | Implementa comportamentos, lógica e interatividade |

Com JavaScript é possível:

- Capturar eventos de cliques, teclado e formulários.
- Validar informações digitadas pelo usuário.
- Manipular dados e executar cálculos.
- Controlar estados e atualizar interfaces.
- Realizar chamadas HTTP para APIs.
- Processar respostas em JSON.
- Executar operações assíncronas.
- Organizar funcionalidades em módulos.
- Implementar aplicações interativas.

No Guess Game, JavaScript é utilizado em conjunto com React e TypeScript. A lógica dos componentes controla os formulários, os campos digitados, as requisições à API Flask e as informações apresentadas ao jogador.

## 2. JavaScript, ECMAScript e TypeScript

É importante diferenciar três conceitos:

| Tecnologia | Descrição |
|---|---|
| JavaScript | Linguagem de programação utilizada no navegador e também em ambientes como Node.js |
| ECMAScript | Especificação que define os recursos e o comportamento da linguagem JavaScript |
| TypeScript | Superset do JavaScript que adiciona tipagem estática e é transformado em JavaScript para execução |

O JavaScript evolui por meio das versões da especificação ECMAScript, frequentemente identificadas como ES5, ES6/ES2015, ES2020 e versões posteriores.

O TypeScript permite declarar os tipos esperados para variáveis, parâmetros, retornos de funções e estruturas de dados. Isso facilita a manutenção do código e ajuda a identificar determinados erros durante o desenvolvimento.

### 2.1. JavaScript

```javascript
function somar(a, b) {
    return a + b;
}

const resultado = somar(10, 20);

console.log(resultado);
```

### 2.2. TypeScript

```typescript
function somar(a: number, b: number): number {
    return a + b;
}

const resultado: number = somar(10, 20);

console.log(resultado);
```

A lógica é semelhante, mas o TypeScript adiciona informações sobre os tipos esperados.

No Guess Game, os arquivos `.tsx` utilizam TypeScript com JSX. Portanto, a lógica desses componentes utiliza recursos de JavaScript, acrescidos de tipagem estática e da sintaxe de interface React.

## 3. Como o JavaScript funciona no navegador?

O navegador possui um mecanismo JavaScript responsável por interpretar e executar o código.

Alguns exemplos:

- V8: utilizado pelo Google Chrome e pelo Node.js.
- SpiderMonkey: utilizado pelo Firefox.
- JavaScriptCore: utilizado pelo Safari.

O JavaScript pode interagir com o navegador por meio de APIs disponibilizadas pela plataforma web.

Uma das principais é o DOM (*Document Object Model*), que representa a estrutura do documento HTML como uma árvore de objetos.

Com o DOM, o JavaScript pode:

- Consultar elementos HTML.
- Alterar textos e atributos.
- Adicionar e remover elementos.
- Registrar eventos.
- Atualizar partes da página.

Exemplo:

```javascript
const titulo = document.querySelector('#titulo');

titulo.textContent = 'Guess Game';
```

Nesse exemplo, o JavaScript localiza um elemento pelo identificador `titulo` e altera seu conteúdo textual.

Em aplicações React, normalmente não se manipula diretamente o DOM para atualizar a interface. O React administra as atualizações a partir dos componentes e de seus estados.

## 4. Como executar JavaScript?

### 4.1. No navegador

É possível executar JavaScript diretamente em um documento HTML:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>Exemplo JavaScript</title>
</head>
<body>
    <h1 id="titulo">Minha aplicação</h1>

    <script>
        console.log('JavaScript executado!');
    </script>
</body>
</html>
```

### 4.2. Em arquivo externo

O código pode ser armazenado em um arquivo `.js`.

Arquivo `script.js`:

```javascript
console.log('Aplicação iniciada');
```

Inclusão no HTML:

```html
<script src="script.js"></script>
```

A utilização de arquivos externos facilita a organização, a reutilização e a manutenção do código.

### 4.3. No Node.js

JavaScript também pode ser executado fora do navegador utilizando Node.js.

Exemplo:

```javascript
console.log('Executando JavaScript com Node.js');
```

Salve o código como `app.js` e execute:

```bash
node app.js
```

O Node.js é um ambiente de execução JavaScript. No Guess Game, ele participa da instalação das dependências e da compilação do frontend. Na imagem final do Docker, o NGINX serve os arquivos estáticos gerados pelo processo de build.

## 5. Variáveis e constantes

Variáveis armazenam valores que podem ser utilizados durante a execução do programa.

JavaScript possui três formas tradicionais de declaração:

| Palavra-chave | Comportamento |
|---|---|
| `var` | Escopo de função ou global, conforme o contexto; permite redeclaração |
| `let` | Escopo de bloco; permite reatribuição |
| `const` | Escopo de bloco; não permite reatribuição da variável |

Em código moderno, recomenda-se utilizar `const` por padrão e `let` quando for necessário reatribuir o valor. O uso de `var` geralmente é evitado em código novo.

Exemplo:

```javascript
const nome = 'Guess Game';

let tentativas = 0;

tentativas = tentativas + 1;

console.log(nome);
console.log(tentativas);
```

### 5.1. const não significa imutabilidade total

Quando uma variável `const` armazena um objeto ou array, a referência não pode ser substituída, mas o conteúdo ainda pode ser modificado.

```javascript
const jogador = {
    nome: 'Jogador',
    pontos: 0
};

jogador.pontos = 10;
```

Em React, é importante evitar modificar diretamente objetos e arrays utilizados no estado. O padrão é criar uma nova referência e atualizar o estado.

## 6. Tipos de dados

JavaScript possui tipos primitivos e tipos de referência.

### 6.1. Tipos primitivos

| Tipo | Exemplo | Descrição |
|---|---|---|
| `string` | `"Guess Game"` | Texto |
| `number` | `10`, `3.14` | Números |
| `boolean` | `true`, `false` | Valores lógicos |
| `undefined` | `undefined` | Valor não definido |
| `null` | `null` | Ausência intencional de valor |
| `bigint` | `123n` | Inteiros de grande magnitude |
| `symbol` | `Symbol('id')` | Identificadores únicos |

Exemplo:

```javascript
const nome = 'Jogador';
const tentativas = 5;
const jogoAtivo = true;
const resultado = null;

console.log(typeof nome);
console.log(typeof tentativas);
console.log(typeof jogoAtivo);
```

### 6.2. Objetos

Objetos armazenam dados organizados em propriedades.

```javascript
const jogador = {
    nome: 'Jogador 1',
    tentativas: 3,
    ativo: true
};

console.log(jogador.nome);
console.log(jogador.tentativas);
```

### 6.3. Arrays

Arrays armazenam coleções ordenadas de valores.

```javascript
const tentativas = [12, 25, 31, 44];

console.log(tentativas[0]);
console.log(tentativas.length);
```

Os índices começam em zero. Portanto, o primeiro elemento é acessado por `tentativas[0]`.

## 7. Operadores

Operadores permitem realizar cálculos, comparações e operações lógicas.

### 7.1. Operadores aritméticos

| Operador | Operação |
|---|---|
| `+` | Adição |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `%` | Resto da divisão |
| `**` | Exponenciação |
| `++` | Incremento |
| `--` | Decremento |

Exemplo:

```javascript
let tentativas = 0;

tentativas++;

console.log(tentativas);
```

### 7.2. Operadores de comparação

| Operador | Significado |
|---|---|
| `===` | Igualdade estrita |
| `!==` | Diferença estrita |
| `>` | Maior que |
| `<` | Menor que |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

Exemplo:

```javascript
const tentativas = 5;

console.log(tentativas === 5);
console.log(tentativas > 3);
```

Prefira `===` e `!==` em vez de `==` e `!=`, pois os operadores estritos não realizam conversão automática de tipos para a comparação.

### 7.3. Operadores lógicos

| Operador | Significado |
|---|---|
| `&&` | E lógico |
| `\|\|` | OU lógico |
| `!` | Negação |

Exemplo:

```javascript
const jogoAtivo = true;
const senhaInformada = true;

if (jogoAtivo && senhaInformada) {
    console.log('É possível continuar');
}
```

### 7.4. Operador ternário

O operador ternário permite escrever uma condição de maneira compacta.

```javascript
const tentativas = 3;

const mensagem =
    tentativas > 0
        ? 'Você ainda pode jogar'
        : 'Não há tentativas disponíveis';
```

No React, o operador ternário é frequentemente utilizado para renderização condicional.

## 8. Estruturas condicionais

As estruturas condicionais permitem executar diferentes blocos de código de acordo com determinadas condições.

### 8.1. if, else if e else

```javascript
const tentativas = 3;

if (tentativas > 5) {
    console.log('Muitas tentativas');
} else if (tentativas > 0) {
    console.log('Ainda é possível jogar');
} else {
    console.log('Tentativas esgotadas');
}
```

### 8.2. switch

O `switch` permite selecionar uma ação a partir de diferentes valores.

```javascript
const status = 'playing';

switch (status) {
    case 'waiting':
        console.log('Aguardando início');
        break;

    case 'playing':
        console.log('Jogo em andamento');
        break;

    case 'finished':
        console.log('Jogo finalizado');
        break;

    default:
        console.log('Estado desconhecido');
}
```

## 9. Estruturas de repetição

Estruturas de repetição permitem executar um bloco de código várias vezes.

### 9.1. for

```javascript
for (let i = 0; i < 5; i++) {
    console.log(`Tentativa ${i + 1}`);
}
```

### 9.2. while

```javascript
let tentativas = 0;

while (tentativas < 5) {
    tentativas++;
    console.log(tentativas);
}
```

### 9.3. for...of

Utilizado para percorrer valores iteráveis, como arrays.

```javascript
const tentativas = [10, 20, 30];

for (const tentativa of tentativas) {
    console.log(tentativa);
}
```

### 9.4. forEach

O método `forEach()` executa uma função para cada elemento do array.

```javascript
const tentativas = [10, 20, 30];

tentativas.forEach((tentativa) => {
    console.log(tentativa);
});
```

## 10. Funções

Funções agrupam instruções que executam determinada tarefa. Elas permitem reutilizar código e organizar a lógica da aplicação.

### 10.1. Declaração de função

```javascript
function somar(a, b) {
    return a + b;
}

const resultado = somar(10, 20);
```

### 10.2. Expressão de função

```javascript
const somar = function(a, b) {
    return a + b;
};
```

### 10.3. Arrow functions

Arrow functions são uma forma concisa de declarar funções.

```javascript
const somar = (a, b) => {
    return a + b;
};
```

Quando existe apenas uma expressão de retorno, é possível simplificar:

```javascript
const somar = (a, b) => a + b;
```

As arrow functions não possuem seu próprio `this`, `arguments` ou comportamento de construtor. Por isso, não são equivalentes a todas as funções tradicionais.

### 10.4. Parâmetros e valores padrão

```javascript
function criarMensagem(nome = 'Jogador') {
    return `Bem-vindo, ${nome}!`;
}

console.log(criarMensagem());
console.log(criarMensagem('Ana'));
```

### 10.5. Funções em componentes React

Em React, funções podem responder às ações do usuário.

Exemplo:

```tsx
function GameButton() {
    const handleClick = () => {
        console.log('Botão acionado');
    };

    return (
        <button onClick={handleClick}>
            Iniciar jogo
        </button>
    );
}
```

Nesse exemplo:

- `handleClick` é uma função JavaScript.
- `onClick` é uma propriedade de evento do React.
- Ao clicar no botão, o React executa a função.

## 11. Strings e manipulação de textos

Strings representam sequências de caracteres.

```javascript
const nome = 'Jogador';

console.log(nome.length);
console.log(nome.toUpperCase());
console.log(nome.toLowerCase());
```

Métodos importantes:

| Método | Finalidade |
|---|---|
| `length` | Retorna o tamanho da string |
| `toUpperCase()` | Converte para maiúsculas |
| `toLowerCase()` | Converte para minúsculas |
| `trim()` | Remove espaços nas extremidades |
| `includes()` | Verifica se contém determinado texto |
| `startsWith()` | Verifica o início |
| `endsWith()` | Verifica o final |
| `slice()` | Extrai parte do texto |
| `replace()` | Substitui ocorrências |

### 11.1. Template literals

Template literals permitem incorporar expressões em strings utilizando crases.

```javascript
const nome = 'Jogador';
const pontos = 10;

const mensagem = `${nome} possui ${pontos} pontos`;

console.log(mensagem);
```

No Guess Game, template literals são utilizados para construir as URLs das requisições e as mensagens exibidas ao jogador.

Por exemplo, em `Breaker.tsx`:

```tsx
const response = await fetch(`${backendUrl}/guess/${gameId}`, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({ guess }),
});
```

A expressão `${gameId}` insere o identificador da partida na URL.

## 12. Arrays e métodos de manipulação

Arrays são estruturas fundamentais no desenvolvimento frontend.

### 12.1. push e pop

```javascript
const tentativas = [10, 20];

tentativas.push(30);

tentativas.pop();
```

- `push()` adiciona um elemento ao final.
- `pop()` remove o último elemento.

Esses métodos modificam o array original. Ao trabalhar com estado React, prefira operações que produzam novos arrays.

### 12.2. map()

O método `map()` transforma os elementos de um array e retorna um novo array.

```javascript
const tentativas = [10, 20, 30];

const resultados = tentativas.map((valor) => valor * 2);

console.log(resultados);
```

Em React, `map()` é muito utilizado para renderizar listas.

```tsx
function AttemptList() {
    const tentativas = [10, 20, 30];

    return (
        <ul>
            {tentativas.map((tentativa, index) => (
                <li key={index}>
                    Tentativa: {tentativa}
                </li>
            ))}
        </ul>
    );
}
```

O atributo `key` permite ao React identificar cada item da lista. Em aplicações reais, prefira identificadores estáveis e únicos, em vez de índices quando a lista puder mudar de ordem ou sofrer inserções e remoções.

### 12.3. filter()

O método `filter()` retorna um novo array contendo apenas os elementos que atendem a uma condição.

```javascript
const tentativas = [10, 20, 30, 40];

const maioresQue20 = tentativas.filter(
    (valor) => valor > 20
);
```

### 12.4. find()

O método `find()` retorna o primeiro elemento que atende à condição.

```javascript
const jogadores = [
    { id: 1, nome: 'Ana' },
    { id: 2, nome: 'Pedro' }
];

const jogador = jogadores.find(
    (item) => item.id === 2
);
```

### 12.5. reduce()

O método `reduce()` acumula os elementos de um array em um único resultado.

```javascript
const pontuacoes = [10, 20, 30];

const total = pontuacoes.reduce(
    (acumulador, valor) => acumulador + valor,
    0
);
```

### 12.6. includes()

Verifica se determinado valor está presente no array.

```javascript
const tentativas = [10, 20, 30];

console.log(tentativas.includes(20));
```

## 13. Objetos e desestruturação

Objetos agrupam propriedades relacionadas.

```javascript
const jogo = {
    id: 'abc123',
    status: 'playing',
    tentativas: 3
};
```

As propriedades podem ser acessadas por ponto ou colchetes:

```javascript
console.log(jogo.status);
console.log(jogo['tentativas']);
```

### 13.1. Desestruturação de objetos

A desestruturação permite extrair propriedades de objetos.

```javascript
const { id, status, tentativas } = jogo;

console.log(id);
console.log(status);
console.log(tentativas);
```

### 13.2. Desestruturação de arrays

```javascript
const tentativas = [10, 20, 30];

const [primeira, segunda] = tentativas;
```

### 13.3. Spread operator

O operador spread (`...`) permite expandir propriedades de objetos ou elementos de arrays.

Com arrays:

```javascript
const tentativas = [10, 20];

const novasTentativas = [...tentativas, 30];
```

Com objetos:

```javascript
const jogador = {
    nome: 'Ana',
    pontos: 10
};

const jogadorAtualizado = {
    ...jogador,
    pontos: 20
};
```

Esse padrão é importante no React, pois permite criar novas referências sem modificar diretamente os objetos anteriores.

## 14. Módulos JavaScript: import e export

Módulos permitem dividir a aplicação em arquivos independentes e reutilizáveis.

### 14.1. Exportação nomeada

Arquivo `calculadora.js`:

```javascript
export function somar(a, b) {
    return a + b;
}

export function subtrair(a, b) {
    return a - b;
}
```

Importação:

```javascript
import { somar, subtrair } from './calculadora.js';
```

### 14.2. Exportação padrão

Arquivo `mensagem.js`:

```javascript
export default function mensagem() {
    return 'Bem-vindo ao Guess Game';
}
```

Importação:

```javascript
import mensagem from './mensagem.js';
```

### 14.3. Módulos no frontend do Guess Game

O frontend utiliza importações e exportações para organizar a aplicação.

Por exemplo, `index.js` importa o componente principal e a função de métricas:

```javascript
import App from './App';
import reportWebVitals from './reportWebVitals';
```

O componente `App` é exportado como padrão em `App.tsx`, enquanto `reportWebVitals.js` também utiliza `export default`.

O arquivo `App.tsx`, por sua vez, importa os componentes `Maker`, `Breaker` e `Home`.

Essa organização separa as responsabilidades e permite que cada módulo seja mantido em seu próprio arquivo.

## 15. Eventos e interação com o usuário

Eventos representam ações que ocorrem durante a utilização da aplicação.

Exemplos:

- Clique em botão.
- Digitação em um campo.
- Envio de formulário.
- Alteração de um campo.
- Pressionamento de uma tecla.
- Carregamento de uma página.

### 15.1. Eventos no JavaScript tradicional

```javascript
const botao = document.querySelector('#iniciar');

botao.addEventListener('click', () => {
    console.log('Jogo iniciado');
});
```

O método `addEventListener()` registra uma função que será executada quando o evento ocorrer.

### 15.2. Eventos no React

React utiliza propriedades de eventos com nomes em camelCase.

Exemplo:

```tsx
function StartButton() {
    const handleClick = () => {
        console.log('Jogo iniciado');
    };

    return (
        <button onClick={handleClick}>
            Iniciar
        </button>
    );
}
```

Outros eventos comuns:

| Evento React | Finalidade |
|---|---|
| `onClick` | Clique |
| `onChange` | Alteração de campo |
| `onSubmit` | Envio de formulário |
| `onKeyDown` | Pressionamento de tecla |
| `onFocus` | Campo recebe foco |
| `onBlur` | Campo perde foco |
| `onMouseEnter` | Mouse entra no elemento |

### 15.3. Evento de formulário

```tsx
function GameForm() {
    const handleSubmit = (
        event: React.FormEvent<HTMLFormElement>
    ) => {
        event.preventDefault();

        console.log('Formulário enviado');
    };

    return (
        <form onSubmit={handleSubmit}>
            <input type="text" />
            <button type="submit">Enviar</button>
        </form>
    );
}
```

O método `preventDefault()` impede o comportamento padrão do formulário, que normalmente poderia provocar um envio tradicional e recarregar a página.

## 16. DOM e manipulação da página

DOM significa *Document Object Model*. É a representação estruturada do documento HTML disponibilizada pelo navegador.

O JavaScript pode acessar essa estrutura utilizando objetos como `document` e `window`.

Métodos comuns:

| Método | Finalidade |
|---|---|
| `document.getElementById()` | Busca por identificador |
| `document.querySelector()` | Busca o primeiro elemento correspondente |
| `document.querySelectorAll()` | Busca todos os elementos correspondentes |
| `element.textContent` | Acessa ou modifica texto |
| `element.setAttribute()` | Define um atributo |
| `element.classList.add()` | Adiciona uma classe |
| `element.classList.remove()` | Remove uma classe |
| `element.addEventListener()` | Registra eventos |

Exemplo:

```javascript
const mensagem = document.querySelector('#mensagem');

mensagem.textContent = 'Tentativa registrada';
```

### 16.1. DOM e React

Em aplicações React, o fluxo recomendado é declarar a interface em componentes e atualizar os dados por meio do estado.

Em vez de alterar diretamente o DOM:

```javascript
document.querySelector('#mensagem').textContent = 'Novo texto';
```

Prefira atualizar o estado React:

```tsx
import { useState } from 'react';

function Message() {
    const [mensagem, setMensagem] = useState('Aguardando');

    return (
        <div>
            <p>{mensagem}</p>

            <button onClick={() => setMensagem('Atualizado')}>
                Atualizar
            </button>
        </div>
    );
}
```

Dessa maneira, o React controla a atualização da interface a partir do estado.

## 17. JSON e comunicação de dados

JSON (*JavaScript Object Notation*) é um formato textual utilizado para representar dados estruturados.

É amplamente utilizado na comunicação entre frontend e backend por meio de APIs.

Exemplo:

```json
{
    "game_id": "abc123",
    "status": "playing",
    "attempts": 3
}
```

### 17.1. Converter objeto JavaScript para JSON

```javascript
const jogo = {
    game_id: 'abc123',
    attempts: 3
};

const json = JSON.stringify(jogo);
```

### 17.2. Converter JSON para objeto JavaScript

```javascript
const json = '{"game_id":"abc123","attempts":3}';

const jogo = JSON.parse(json);

console.log(jogo.game_id);
```

Principais métodos:

- `JSON.stringify()`: transforma um valor JavaScript em texto JSON.
- `JSON.parse()`: interpreta texto JSON e produz um valor JavaScript.

No Guess Game, `JSON.stringify()` é utilizado para transformar os dados dos formulários em corpos JSON enviados à API. O método `response.json()` é utilizado para interpretar as respostas do backend.

## 18. Comunicação com APIs usando Fetch

O JavaScript permite realizar chamadas HTTP para serviços externos utilizando a API Fetch do navegador.

No Guess Game, os componentes `Maker.tsx` e `Breaker.tsx` utilizam `fetch()` para se comunicar com a API Flask.

O fluxo é:

```text
Usuário
   |
   v
Interface React
   |
   v
Componente executa fetch()
   |
   v
NGINX do frontend
   |
   v
API Flask
   |
   v
Resposta HTTP / JSON
   |
   v
React atualiza a interface
```

### 18.1. O que é Fetch?

`fetch()` é uma função que realiza requisições HTTP e retorna uma Promise.

Exemplo:

```javascript
fetch('/health')
    .then((response) => {
        if (!response.ok) {
            throw new Error('Falha na requisição');
        }

        return response.json();
    })
    .then((data) => {
        console.log(data);
    })
    .catch((error) => {
        console.error(error);
    });
```

Nesse exemplo:

1. O navegador solicita o endpoint `/health`.
2. A resposta HTTP é recebida.
3. O código verifica se a resposta foi bem-sucedida.
4. O corpo é interpretado como JSON.
5. Os dados são exibidos no console.
6. Erros de rede ou erros lançados no fluxo são tratados por `catch()`.

**Importante:** `fetch()` não rejeita automaticamente a Promise para respostas HTTP como 404 ou 500. Por isso, é necessário verificar `response.ok` ou `response.status`.

### 18.2. Requisição POST

Para enviar dados ao backend, é possível utilizar o método POST.

Exemplo didático:

```javascript
async function criarJogo(password) {
    const response = await fetch('/create', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ password })
    });

    if (!response.ok) {
        throw new Error('Não foi possível criar o jogo');
    }

    return response.json();
}
```

Esse exemplo demonstra a estrutura de uma requisição POST com JSON. O comportamento efetivo do componente `Maker.tsx` é apresentado na seção de integração com o projeto.

### 18.3. Requisição GET

```javascript
async function consultarSaude() {
    const response = await fetch('/health');

    if (!response.ok) {
        throw new Error('Serviço indisponível');
    }

    return response.json();
}
```

### 18.4. Tratamento de erros

Uma chamada de API pode falhar por diferentes motivos:

- Problemas de conectividade.
- Backend indisponível.
- Timeout.
- Resposta HTTP de erro.
- Resposta em formato inesperado.
- Falha na interpretação do JSON.

É importante tratar esses cenários para evitar que a interface fique em um estado inconsistente.

## 19. Programação assíncrona: Promise, async e await

Operações como chamadas HTTP podem demorar para retornar. O JavaScript oferece mecanismos para trabalhar com essas operações sem bloquear a execução normal da aplicação.

### 19.1. Promise

Uma Promise representa o resultado futuro de uma operação assíncrona.

Ela pode estar em três estados:

- `pending`: pendente.
- `fulfilled`: concluída com sucesso.
- `rejected`: concluída com erro.

Exemplo:

```javascript
const operacao = new Promise((resolve, reject) => {
    const sucesso = true;

    if (sucesso) {
        resolve('Operação concluída');
    } else {
        reject(new Error('Operação falhou'));
    }
});

operacao
    .then((resultado) => console.log(resultado))
    .catch((erro) => console.error(erro));
```

### 19.2. async

A palavra-chave `async` declara uma função assíncrona. Uma função `async` sempre retorna uma Promise.

```javascript
async function consultarJogo() {
    return 'Jogo consultado';
}
```

### 19.3. await

A palavra-chave `await` permite aguardar a resolução de uma Promise dentro de uma função assíncrona.

```javascript
async function consultarAPI() {
    try {
        const response = await fetch('/health');

        if (!response.ok) {
            throw new Error('Erro na API');
        }

        const data = await response.json();

        console.log(data);
    } catch (error) {
        console.error(error);
    }
}
```

### 19.4. Tratamento com try/catch

O bloco `try/catch` permite tratar exceções durante a execução.

```javascript
try {
    const resultado = await criarJogo('senha');
    console.log(resultado);
} catch (error) {
    console.error('Não foi possível criar o jogo', error);
}
```

No Guess Game, os métodos `handleSubmit` dos componentes `Maker.tsx` e `Breaker.tsx` são funções assíncronas e utilizam `await` para aguardar as requisições HTTP.

## 20. React: relação entre JavaScript e componentes

React é uma biblioteca JavaScript utilizada para construir interfaces de usuário.

Ela permite dividir uma aplicação em componentes independentes e reutilizáveis.

No Guess Game, os principais arquivos de componentes são:

- `App.tsx`: componente principal e organização das rotas.
- `Home.tsx`: página inicial.
- `Maker.tsx`: criação de uma partida.
- `Breaker.tsx`: envio de palpites.

Esses arquivos utilizam TypeScript e JSX, mas a lógica de programação segue os fundamentos do JavaScript.

### 20.1. Componentes

Um componente React é normalmente uma função que retorna elementos JSX.

Exemplo:

```tsx
function Welcome() {
    return (
        <section>
            <h1>Guess Game</h1>
            <p>Bem-vindo ao jogo!</p>
        </section>
    );
}
```

### 20.2. Props

Props são propriedades recebidas por um componente.

```tsx
type WelcomeProps = {
    nome: string;
};

function Welcome({ nome }: WelcomeProps) {
    return <h1>Bem-vindo, {nome}!</h1>;
}
```

Utilização:

```tsx
<Welcome nome="Jogador" />
```

As props permitem transmitir informações de um componente para outro.

### 20.3. Estado com useState

O estado representa informações que podem mudar durante a execução do componente.

```tsx
import { useState } from 'react';

function Attempts() {
    const [tentativas, setTentativas] = useState(0);

    const registrarTentativa = () => {
        setTentativas((valorAtual) => valorAtual + 1);
    };

    return (
        <div>
            <p>Tentativas: {tentativas}</p>

            <button onClick={registrarTentativa}>
                Registrar
            </button>
        </div>
    );
}
```

Nesse exemplo:

- `useState(0)` cria um estado inicial.
- `tentativas` contém o valor atual.
- `setTentativas` atualiza o estado.
- O React renderiza novamente o componente quando o estado é atualizado.

É importante não alterar diretamente a variável de estado.

### 20.4. useEffect

O hook `useEffect` permite sincronizar um componente com sistemas externos, como APIs, assinaturas e eventos do navegador.

Exemplo:

```tsx
import { useEffect, useState } from 'react';

function HealthStatus() {
    const [status, setStatus] = useState('Consultando...');

    useEffect(() => {
        let ativo = true;

        async function consultar() {
            try {
                const response = await fetch('/health');

                if (!response.ok) {
                    throw new Error('Serviço indisponível');
                }

                if (ativo) {
                    setStatus('Serviço disponível');
                }
            } catch {
                if (ativo) {
                    setStatus('Falha ao consultar o serviço');
                }
            }
        }

        consultar();

        return () => {
            ativo = false;
        };
    }, []);

    return <p>{status}</p>;
}
```

O array vazio indica que o efeito não depende de valores reativos. Ele será executado após a montagem do componente, respeitando o comportamento de desenvolvimento do React Strict Mode, quando habilitado.

**Observação:** `useEffect` é apresentado como recurso do React, mas não é utilizado nos componentes atuais do Guess Game.

### 20.5. Renderização condicional

O React permite apresentar elementos diferentes conforme o estado.

```tsx
function GameStatus({ ativo }: { ativo: boolean }) {
    return (
        <div>
            {ativo ? (
                <p>Jogo em andamento</p>
            ) : (
                <p>Jogo encerrado</p>
            )}
        </div>
    );
}
```

Também é possível utilizar o operador `&&`:

```tsx
{ativo && <p>O jogo está ativo</p>}
```

Esse padrão é utilizado no projeto para exibir informações somente quando existem valores disponíveis.

### 20.6. Listas

O método `map()` é utilizado para transformar arrays em elementos JSX.

```tsx
function AttemptsList() {
    const tentativas = [10, 20, 30];

    return (
        <ul>
            {tentativas.map((tentativa, index) => (
                <li key={index}>
                    {tentativa}
                </li>
            ))}
        </ul>
    );
}
```

Para listas dinâmicas, é preferível utilizar identificadores estáveis como `key`.

## 21. JavaScript no frontend do Guess Game

Esta seção apresenta os arquivos efetivamente utilizados pelo projeto e explica como JavaScript participa da inicialização, da navegação, dos componentes e da comunicação com a API.

Estrutura relevante:

```text
frontend/
├── public/
│   └── index.html
└── src/
    ├── App.tsx
    ├── index.js
    ├── reportWebVitals.js
    ├── App.css
    ├── index.css
    └── components/
        ├── Home.tsx
        ├── Maker.tsx
        └── Breaker.tsx
```

### 21.1. public/index.html: elemento raiz

O arquivo `frontend/public/index.html` contém o documento HTML utilizado como base para a aplicação React.

Um trecho importante é:

```html
<body>
    <noscript>You need to enable JavaScript to run this app.</noscript>
    <div id="root"></div>
</body>
```

O elemento `<div id="root"></div>` é o ponto onde a aplicação React será montada.

O arquivo HTML não contém diretamente toda a interface. A interface é criada e renderizada pelo React a partir dos componentes.

### 21.2. index.js: ponto de entrada do React

O arquivo `frontend/src/index.js` é o ponto de entrada da aplicação frontend.

Código utilizado no projeto:

```javascript
import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';

// Cria a raiz React no elemento <div id="root"> de public/index.html.
const root = ReactDOM.createRoot(document.getElementById('root'));

// StrictMode ajuda a identificar práticas potencialmente problemáticas durante o desenvolvimento.
root.render(
    <React.StrictMode>
        <App />
    </React.StrictMode>
);

// Chama a função de métricas sem fornecer callback.
reportWebVitals();
```

#### Explicação das instruções

**1. Importação do React**

```javascript
import React from 'react';
```

Importa o React, necessário para utilizar os recursos da biblioteca e o JSX presente na aplicação.

**2. Importação do ReactDOM**

```javascript
import ReactDOM from 'react-dom/client';
```

Importa a API de integração entre React e DOM do navegador.

O caminho `react-dom/client` disponibiliza a API utilizada pelo React 18 para criar a raiz da aplicação.

**3. Importação do CSS global**

```javascript
import './index.css';
```

Carrega os estilos globais definidos em `index.css`.

**4. Importação do componente principal**

```javascript
import App from './App';
```

Importa o componente principal da aplicação. Esse componente organiza a navegação e utiliza os componentes `Home`, `Maker` e `Breaker`.

**5. Criação da raiz React**

```javascript
const root = ReactDOM.createRoot(
    document.getElementById('root')
);
```

`document.getElementById('root')` localiza o elemento HTML que possui o identificador `root`.

`ReactDOM.createRoot()` cria a raiz React associada a esse elemento.

**6. Renderização da aplicação**

```javascript
root.render(
    <React.StrictMode>
        <App />
    </React.StrictMode>
);
```

O método `render()` inicia a renderização da aplicação.

O componente `App` é envolvido por `React.StrictMode`, um recurso que ajuda a identificar práticas potencialmente problemáticas durante o desenvolvimento.

O Strict Mode pode provocar execuções adicionais de determinados ciclos e funções em ambiente de desenvolvimento para revelar problemas. Isso não significa que a aplicação será executada duas vezes da mesma forma em produção.

**7. Chamada de reportWebVitals**

```javascript
reportWebVitals();
```

Executa a função responsável por disponibilizar a coleta de métricas Web Vitals.

Entretanto, como nenhuma função callback é passada, a implementação atual não realiza a coleta dessas métricas. Esse comportamento é explicado na próxima seção.

### 21.3. reportWebVitals.js: métricas de desempenho

O arquivo `frontend/src/reportWebVitals.js` contém uma função auxiliar para coletar métricas de desempenho da aplicação.

Código utilizado:

```javascript
/** Coleta métricas Web Vitals somente quando recebe uma função callback. */
const reportWebVitals = onPerfEntry => {
    if (onPerfEntry && onPerfEntry instanceof Function) {
        // Importação dinâmica evita carregar o pacote quando as métricas não são usadas.
        import('web-vitals').then(({ getCLS, getFID, getFCP, getLCP, getTTFB }) => {
            getCLS(onPerfEntry);
            getFID(onPerfEntry);
            getFCP(onPerfEntry);
            getLCP(onPerfEntry);
            getTTFB(onPerfEntry);
        });
    }
};

export default reportWebVitals;
```

#### Como funciona?

**1. Recebimento de um callback**

```javascript
const reportWebVitals = onPerfEntry => {
```

A função recebe um parâmetro chamado `onPerfEntry`.

Esse parâmetro representa uma função que será chamada quando as métricas forem disponibilizadas.

**2. Verificação do callback**

```javascript
if (onPerfEntry && onPerfEntry instanceof Function) {
```

A condição verifica duas coisas:

- Se `onPerfEntry` foi informado.
- Se o valor recebido é uma função.

Se a condição não for verdadeira, o bloco de coleta não será executado.

**3. Importação dinâmica**

```javascript
import('web-vitals').then(({ getCLS, getFID, getFCP, getLCP, getTTFB }) => {
```

O código utiliza importação dinâmica para carregar o pacote `web-vitals` somente quando a função callback é válida.

A utilização de `then()` permite executar o código depois que a importação assíncrona for concluída.

**4. Registro das métricas**

```javascript
getCLS(onPerfEntry);
getFID(onPerfEntry);
getFCP(onPerfEntry);
getLCP(onPerfEntry);
getTTFB(onPerfEntry);
```

As funções registram a coleta das métricas e encaminham os resultados ao callback recebido.

| Métrica | Significado |
|---|---|
| CLS | *Cumulative Layout Shift*: mede mudanças inesperadas no layout |
| FID | *First Input Delay*: mede o atraso da primeira interação do usuário |
| FCP | *First Contentful Paint*: mede o tempo até a primeira renderização de conteúdo |
| LCP | *Largest Contentful Paint*: mede o tempo até a renderização do maior elemento de conteúdo |
| TTFB | *Time to First Byte*: mede o tempo até o recebimento do primeiro byte da resposta |

Essas métricas ajudam a avaliar aspectos da experiência e do desempenho da aplicação.

#### A coleta está ativa no Guess Game?

Não na configuração atual.

O arquivo `index.js` executa:

```javascript
reportWebVitals();
```

Como não fornece um callback, a condição abaixo é falsa:

```javascript
if (onPerfEntry && onPerfEntry instanceof Function)
```

Consequentemente, o pacote `web-vitals` não é importado por essa chamada e nenhuma métrica é encaminhada para registro.

Se fosse desejado exibir as métricas no console, a chamada poderia ser alterada para:

```javascript
reportWebVitals(console.log);
```

Nesse caso, `console.log` seria passado como callback e receberia as métricas coletadas.

**Importante:** essa alteração é apenas um exemplo de configuração possível. Ela não faz parte da implementação atual do projeto.

### 21.4. App.tsx: componente principal

O arquivo `App.tsx` organiza a aplicação e configura a navegação utilizando React Router.

Ele importa:

```tsx
import React from 'react';
import './App.css';
import { BrowserRouter as Router, Route, Link, Routes } from 'react-router-dom';
import Maker from './components/Maker';
import Breaker from './components/Breaker';
import Home from './components/Home';
```

O componente utiliza:

- `BrowserRouter`: fornece o contexto de navegação baseado na URL.
- `Routes`: agrupa as rotas disponíveis.
- `Route`: associa caminhos aos componentes.
- `Link`: permite navegar entre páginas sem recarregar o documento HTML.

As rotas implementadas são:

| Caminho | Componente |
|---|---|
| `/` | `Home` |
| `/maker` | `Maker` |
| `/breaker` | `Breaker` |

A lógica de navegação é implementada em TypeScript com JSX, utilizando bibliotecas JavaScript do ecossistema React.

### 21.5. Home.tsx: navegação inicial

O componente `Home.tsx` apresenta a página inicial e oferece links para as funcionalidades Maker e Breaker.

Trecho real:

```tsx
import React from 'react';
import { Link } from 'react-router-dom';

const Home: React.FC = () => {
    return (
        <div>
            <h1>Welcome to the Guess Word Game</h1>
            <Link to="/maker">Create a Game</Link>
            <br />
            <Link to="/breaker">Join a Game</Link>
        </div>
    );
};

export default Home;
```

Nesse componente:

- `React.FC` declara o tipo do componente funcional.
- `Link` é importado do React Router.
- `to="/maker"` direciona o usuário à página de criação.
- `to="/breaker"` direciona o usuário à página de participação.
- `export default Home` disponibiliza o componente para importação em outros módulos.

O componente não utiliza estado local nem realiza chamadas à API.

### 21.6. Maker.tsx: estado, eventos e requisição HTTP

O componente `Maker.tsx` permite criar uma partida.

Ele utiliza `useState` para armazenar a senha digitada e o identificador da partida retornado pelo backend.

Trecho real da declaração de estados:

```tsx
const [password, setPassword] = useState<string>('');
const [gameId, setGameId] = useState<string>('');
```

- `password`: armazena a senha informada.
- `gameId`: armazena o identificador da partida criada.
- `useState`: cria estados locais do componente.
- `setPassword` e `setGameId`: atualizam esses estados.

#### Captura do campo de senha

```tsx
const handlePasswordChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setPassword(event.target.value);
};
```

O evento `ChangeEvent` representa a alteração do campo de entrada.

`event.target.value` contém o texto digitado pelo usuário.

A função `setPassword()` atualiza o estado com o novo valor.

#### Envio do formulário

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    const controller = new AbortController();
    const signal = controller.signal;

    const timeoutId = setTimeout(
        () => controller.abort(),
        5000
    );

    try {
        const backendUrl = process.env.REACT_APP_BACKEND_URL;

        const response = await fetch(`${backendUrl}/create`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ password }),
            signal: signal,
        });

        clearTimeout(timeoutId);

        const data = await response.json();

        setGameId(data.game_id);
    } catch (error) {
        if (error instanceof Error) {
            console.error('Error creating game:', error.message);

            if (error.name === 'AbortError') {
                console.error('Fetch aborted due to timeout');
            }
        } else {
            console.error('An unexpected error occurred');
        }
    }
};
```

O fluxo é:

1. `preventDefault()` impede o envio tradicional do formulário.
2. `AbortController` cria um mecanismo para cancelar a requisição.
3. `setTimeout()` agenda o cancelamento após cinco segundos.
4. `fetch()` envia uma requisição POST para `/create`.
5. `JSON.stringify()` transforma a senha em JSON.
6. `await` aguarda a resposta HTTP.
7. `response.json()` interpreta o corpo da resposta.
8. `setGameId()` armazena o identificador retornado.
9. `catch` registra erros no console.

O `AbortController` permite cancelar a requisição quando o tempo limite é atingido.

**Observação sobre o código atual:** o timeout é limpo quando o `fetch()` resolve, mas não em todos os caminhos de erro. Uma melhoria possível seria utilizar `finally` para garantir a limpeza do temporizador.

Também não há uma verificação de `response.ok` antes da leitura do JSON. Portanto, a resposta HTTP não é validada explicitamente nesse componente.

#### Renderização condicional do identificador

```tsx
{gameId && <p>Game ID: {gameId}</p>}
```

O identificador só é exibido quando `gameId` possui um valor não vazio.

Esse é um exemplo de renderização condicional utilizando o operador lógico `&&`.

### 21.7. Breaker.tsx: estado, eventos e envio de palpites

O componente `Breaker.tsx` permite informar o identificador de uma partida e enviar um palpite.

Ele utiliza quatro estados:

```tsx
const [gameId, setGameId] = useState<string>('');
const [guess, setGuess] = useState<string>('');
const [result, setResult] = useState<string>('');
const [error, setError] = useState<string>('');
```

| Estado | Responsabilidade |
|---|---|
| `gameId` | Armazena o identificador da partida |
| `guess` | Armazena o palpite digitado |
| `result` | Armazena o resultado retornado pela API |
| `error` | Armazena a mensagem de erro exibida na interface |

#### Atualização dos campos

```tsx
const handleGameIdChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setGameId(event.target.value);
};

const handleGuessChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setGuess(event.target.value);
};
```

Cada função recebe um evento de alteração e atualiza o estado correspondente.

#### Envio do palpite

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    try {
        const backendUrl = process.env.REACT_APP_BACKEND_URL;

        const response = await fetch(
            `${backendUrl}/guess/${gameId}`,
            {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ guess }),
            }
        );

        if (response.status === 404) {
            throw new Error('Game not found');
        }

        const data = await response.json();

        setResult(`Result: ${data.result}`);
        setError('');
    } catch (error) {
        console.error('Error submitting guess:', error);
        setError('Game not found');
    }
};
```

O fluxo é:

1. Impede o envio tradicional do formulário.
2. Obtém a URL base configurada em `REACT_APP_BACKEND_URL`.
3. Monta a URL com o identificador da partida.
4. Envia uma requisição POST com o palpite em JSON.
5. Verifica se a resposta HTTP possui status 404.
6. Interpreta a resposta JSON.
7. Atualiza o estado `result`.
8. Limpa a mensagem de erro quando a operação é processada sem exceção.
9. Se ocorrer uma exceção, registra o erro e atualiza `error`.

A mensagem de resultado é construída utilizando template literal:

```tsx
setResult(`Result: ${data.result}`);
```

#### Renderização condicional

```tsx
{error && <p className="error">{error}</p>}

{result && (
    <p className={
        result.startsWith('Result: Incorrect')
            ? 'incorrect'
            : ''
    }>
        {result}
    </p>
)}
```

O primeiro trecho apresenta a mensagem de erro quando `error` não está vazio.

O segundo apresenta o resultado quando existe uma resposta. A função `startsWith()` verifica se o texto começa com `Result: Incorrect` para aplicar a classe CSS correspondente.

**Observação sobre o código atual:** qualquer exceção capturada é apresentada como `Game not found`, inclusive erros que podem ter outra origem, como falhas de conexão. A mensagem exibida não diferencia todos os tipos de falha.

## 22. Testes do frontend

JavaScript e TypeScript também são utilizados nos testes automatizados do frontend.

A estrutura do projeto inclui:

- `src/App.test.tsx`
- `src/components/Breaker.test.tsx`
- `src/setupTests.ts`
- `cypress/e2e/fulltest.cy.ts`
- `src/mocks/handlers.ts`

### 22.1. Jest e React Testing Library

Jest é utilizado para executar testes automatizados. React Testing Library auxilia na renderização e na interação com componentes React.

Exemplo didático:

```javascript
function somar(a, b) {
    return a + b;
}

test('deve somar dois números', () => {
    expect(somar(2, 3)).toBe(5);
});
```

No projeto, `App.test.tsx` verifica a presença dos links de navegação e `Breaker.test.tsx` contém testes relacionados à renderização, às respostas da API e ao tratamento de erro 404.

### 22.2. Mock de Fetch

O projeto utiliza `jest-fetch-mock` para simular respostas de requisições HTTP nos testes.

O arquivo `src/setupTests.ts` habilita essa integração para os testes.

Mocks permitem testar o comportamento dos componentes sem depender necessariamente de uma API real em execução.

### 22.3. Cypress

Cypress permite executar testes automatizados de ponta a ponta (E2E) no navegador.

O projeto possui o arquivo:

```text
frontend/cypress/e2e/fulltest.cy.ts
```

Ele contém um fluxo de teste que acessa a aplicação, cria uma partida, captura o identificador e realiza tentativas na tela Breaker.

### 22.4. MSW e handlers

O arquivo `src/mocks/handlers.ts` existe no projeto, mas os handlers de exemplo estão comentados.

Portanto, não se deve afirmar que Mock Service Worker está efetivamente interceptando as requisições da aplicação apenas pela presença desse arquivo.

## 23. Tratamento de erros e depuração

Erros podem ocorrer durante a execução do JavaScript por problemas de sintaxe, referências inválidas, operações inesperadas ou falhas em chamadas de API.

### 23.1. try/catch

```javascript
try {
    const resultado = await consultarAPI();

    console.log(resultado);
} catch (error) {
    console.error('Erro na operação:', error);
}
```

### 23.2. Console

O objeto `console` permite registrar informações durante o desenvolvimento.

| Método | Finalidade |
|---|---|
| `console.log()` | Informação geral |
| `console.info()` | Informação |
| `console.warn()` | Aviso |
| `console.error()` | Erro |
| `console.table()` | Exibe dados tabulares |

No Guess Game, `console.error()` é utilizado nos componentes `Maker.tsx` e `Breaker.tsx` para registrar falhas durante as requisições.

### 23.3. DevTools

Para depurar o frontend:

1. Abra a aplicação no navegador.
2. Pressione `F12`.
3. Acesse a aba **Console**.
4. Verifique mensagens e erros.
5. Acesse a aba **Sources** para inspecionar arquivos e definir breakpoints.
6. Utilize a aba **Network** para observar as requisições HTTP.
7. Inspecione o código e os valores durante a execução.

A aba Network é especialmente útil para verificar as chamadas feitas pelo frontend à API Flask.

## 24. Segurança no JavaScript frontend

O código JavaScript executado no navegador está disponível para o usuário. Portanto, informações confidenciais não devem ser armazenadas no código frontend.

Boas práticas:

- Não armazenar senhas ou chaves privadas no código JavaScript.
- Não considerar validações do frontend suficientes para proteger a aplicação.
- Validar dados também no backend.
- Tratar corretamente respostas e erros de API.
- Evitar inserir conteúdo não confiável utilizando `innerHTML`.
- Não confiar em informações enviadas pelo navegador.
- Utilizar HTTPS em ambientes de produção.
- Evitar expor tokens e credenciais em arquivos públicos ou variáveis incorporadas ao build.

No Guess Game, as regras importantes do jogo e a validação das operações devem ser protegidas pelo backend. O frontend pode validar campos e melhorar a experiência, mas não deve ser considerado uma barreira de segurança.

**Atenção:** variáveis com prefixo `REACT_APP_` no Create React App são incorporadas ao bundle durante a compilação. Elas não devem conter segredos, pois seus valores podem ser acessados por quem utiliza a aplicação.

## 25. Build e execução do JavaScript no Docker

No Guess Game, o frontend é compilado antes de ser servido pelo NGINX.

O `frontend/Dockerfile` utiliza duas etapas:

**Etapa 1 — Build**

- Imagem Node.js.
- Instalação de dependências com `npm ci`.
- Cópia dos arquivos do frontend.
- Configuração do argumento `REACT_APP_BACKEND_URL`.
- Execução de `npm run build`.

**Etapa 2 — Servidor web**

- Imagem NGINX.
- Cópia dos arquivos compilados para `/usr/share/nginx/html`.
- Instalação da configuração `default.conf`.
- Exposição da porta interna 80.

Fluxo simplificado:

```text
Código JavaScript / TypeScript / JSX
                 |
                 v
              npm ci
                 |
                 v
            npm run build
                 |
                 v
       Arquivos estáticos gerados
                 |
                 v
            Imagem NGINX
                 |
                 v
        Navegador do usuário
```

O navegador recebe os arquivos compilados e executa o JavaScript da aplicação.

O Node.js participa do processo de desenvolvimento e build, mas não é necessário manter um servidor Node.js executando para servir a aplicação final nessa arquitetura.

### 25.1. Configuração da URL do backend

Os componentes utilizam:

```tsx
const backendUrl = process.env.REACT_APP_BACKEND_URL;
```

No Docker Compose do projeto, o valor de `REACT_APP_BACKEND_URL` é configurado como uma string vazia durante o build.

Assim, as chamadas como:

```tsx
fetch(`${backendUrl}/create`, ...)
```

resultam em caminhos relativos, como `/create`.

O NGINX recebe essas requisições e encaminha os caminhos da API ao serviço backend, conforme a configuração de `frontend/default.conf`.

É importante entender que `REACT_APP_BACKEND_URL` é incorporada ao bundle durante a compilação. Alterar uma variável de ambiente no container NGINX depois do build não modifica automaticamente o JavaScript já compilado.

## 26. Boas práticas de desenvolvimento JavaScript

- Utilizar `const` por padrão e `let` quando houver necessidade de reatribuição.
- Evitar o uso de `var` em código novo.
- Preferir comparações estritas com `===` e `!==`.
- Criar funções pequenas e com responsabilidades bem definidas.
- Utilizar nomes descritivos para variáveis e funções.
- Dividir a aplicação em módulos e componentes.
- Evitar duplicação de código.
- Tratar erros de operações assíncronas.
- Validar respostas HTTP.
- Evitar manipulação direta do DOM em componentes React.
- Não modificar diretamente o estado do React.
- Utilizar identificadores estáveis nas listas renderizadas.
- Manter regras de negócio críticas no backend.
- Separar código de produção e código de testes.
- Utilizar TypeScript para melhorar a segurança de tipos.
- Testar o comportamento dos componentes e das integrações.

## 27. Resumo

JavaScript é a linguagem responsável por implementar a lógica e a interatividade do frontend.

No Guess Game, seus recursos são utilizados em conjunto com React e TypeScript para construir os componentes da aplicação, tratar eventos, controlar informações da interface e realizar a comunicação com o backend.

Os arquivos JavaScript `.js` de destaque são:

| Arquivo | Responsabilidade |
|---|---|
| `src/index.js` | Inicializa e renderiza a aplicação React |
| `src/reportWebVitals.js` | Disponibiliza a função auxiliar de coleta de métricas Web Vitals |

Os componentes `.tsx` utilizam recursos de JavaScript e TypeScript para implementar a interface e a comunicação com a API.

Um detalhe importante da implementação atual é que `reportWebVitals()` é chamado sem callback. Portanto, a função está disponível, mas a coleta de métricas não é ativada nessa configuração.

## 28. Referências

- [MDN — JavaScript](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)
- [MDN — Guia JavaScript](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Guide)
- [MDN — Fetch API](https://developer.mozilla.org/pt-BR/docs/Web/API/Fetch_API)
- [MDN — Promises](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Guide/Using_promises)
- [MDN — async function](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Reference/Statements/async_function)
- [MDN — DOM](https://developer.mozilla.org/pt-BR/docs/Web/API/Document_Object_Model)
- [React — Documentação oficial](https://react.dev/)
- [React — Respondendo a eventos](https://react.dev/learn/responding-to-events)
- [React — Gerenciando estado](https://react.dev/learn/managing-state)
- [React — StrictMode](https://react.dev/reference/react/StrictMode)
- [web-vitals — Biblioteca](https://github.com/GoogleChrome/web-vitals)
- [TypeScript — Documentação oficial](https://www.typescriptlang.org/docs/)
- [Jest — Documentação oficial](https://jestjs.io/docs/getting-started)
- [Cypress — Documentação oficial](https://docs.cypress.io/)
- [Node.js — Documentação oficial](https://nodejs.org/docs/)