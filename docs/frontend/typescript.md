# TypeScript — Guia completo

## 1. O que é TypeScript?

**TypeScript** é uma linguagem desenvolvida pela Microsoft, baseada em JavaScript, que adiciona um sistema de tipos estáticos.

Seu principal objetivo é permitir que o desenvolvedor declare e verifique os tipos de dados utilizados no código, identificando diversas incompatibilidades durante o desenvolvimento.

O TypeScript é um *superset* do JavaScript. Isso significa que ele mantém os recursos da linguagem JavaScript e adiciona funcionalidades, como:

- Tipagem estática.
- Interfaces e tipos personalizados.
- Verificação de tipos.
- Generics.
- Enums.
- Tipagem de funções e parâmetros.
- Melhor integração com editores de código.
- Autocompletar e identificação antecipada de erros.

O navegador não executa TypeScript diretamente. O código precisa ser transformado em JavaScript antes de ser executado.

No Guess Game, o TypeScript é utilizado principalmente nos componentes React, que possuem a extensão `.tsx`.

## 2. JavaScript versus TypeScript

JavaScript e TypeScript possuem sintaxe semelhante, mas apresentam diferenças importantes.

| Característica | JavaScript | TypeScript |
|---|---|---|
| Tipagem | Dinâmica | Estática |
| Declaração de tipos | Não é obrigatória | Pode ser declarada |
| Interfaces | Não possui nativamente | Possui |
| Generics | Não possui nativamente | Possui |
| Verificação de tipos | Principalmente durante a execução | Durante a análise e compilação |
| Execução no navegador | Diretamente | Após transformação para JavaScript |
| Extensão | `.js` | `.ts` |
| React com JSX | `.jsx` | `.tsx` |

### 2.1. Exemplo em JavaScript

```javascript
function somar(a, b) {
    return a + b;
}

console.log(somar(10, 20));
```

O JavaScript não exige que os parâmetros tenham tipos definidos.

Uma chamada como:

```javascript
somar("10", 20);
```

pode produzir a concatenação `"1020"`, em vez de uma soma numérica.

### 2.2. Exemplo em TypeScript

```typescript
function somar(a: number, b: number): number {
    return a + b;
}

console.log(somar(10, 20));
```

Agora:

- `a: number` indica que o primeiro parâmetro deve ser numérico.
- `b: number` indica que o segundo parâmetro deve ser numérico.
- `: number` define o tipo de retorno da função.

Uma chamada como `somar("10", 20)` produz um erro de tipagem.

## 3. Para que serve o TypeScript?

O TypeScript é utilizado para desenvolver aplicações JavaScript mais organizadas, previsíveis e fáceis de manter.

Em aplicações React, permite definir os tipos de:

- Componentes.
- Propriedades (`props`).
- Estados.
- Eventos.
- Parâmetros de funções.
- Retornos de funções.
- Estruturas de dados.
- Respostas esperadas de APIs.

No Guess Game, por exemplo, o frontend trabalha com informações relacionadas à criação e à execução de partidas:

- Senha informada pelo usuário.
- Identificador da partida.
- Palpite enviado.
- Resultado recebido da API.
- Mensagens de erro.
- Eventos dos formulários.

A tipagem ajuda a estabelecer quais tipos de dados essas informações devem utilizar.

### 3.1. Principais vantagens

**1. Identificação antecipada de erros**

O TypeScript identifica incompatibilidades de tipos durante a análise do código.

**2. Organização**

Interfaces e tipos personalizados documentam a estrutura esperada dos dados.

**3. Autocompletar**

Editores como Visual Studio Code conseguem apresentar sugestões de propriedades, métodos e parâmetros.

**4. Manutenção**

Quando a estrutura de um objeto muda, o compilador ajuda a localizar os pontos do código que precisam ser atualizados.

**5. Integração com React**

É possível tipar componentes, estados, propriedades e eventos.

**6. Colaboração**

Os tipos deixam explícito o formato de dados esperado, facilitando a compreensão do código por outros desenvolvedores.

## 4. Como funciona o TypeScript?

O processo de utilização do TypeScript envolve algumas etapas:

1. O desenvolvedor escreve o código nos arquivos `.ts` ou `.tsx`.
2. O sistema de compilação analisa a sintaxe e os tipos.
3. Os problemas identificados são apresentados durante o desenvolvimento ou build.
4. O código é transformado em JavaScript.
5. O JavaScript gerado é executado pelo navegador.

Fluxo simplificado:

```mermaid
flowchart TD
    A["Código TypeScript (.ts / .tsx)"]
    B["Ferramentas de build e análise"]
    C["Verificação de tipos"]
    D["Transformação para JavaScript"]
    E["Arquivos gerados"]
    F["Execução no navegador"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

É importante compreender que a tipagem do TypeScript não representa uma validação automática dos dados recebidos pela API em tempo de execução.

Por exemplo:

```typescript
interface CriarPartidaResponse {
    game_id: string;
}

const dados: CriarPartidaResponse = await response.json();
```

A declaração informa ao compilador qual estrutura o desenvolvedor espera receber. Ela não garante que o servidor realmente enviou um `game_id` textual.

Para validar dados externos, são necessárias verificações em tempo de execução.

### 4.1. Transpilação

Transpilação é a transformação de código escrito em uma linguagem ou versão de linguagem para outra representação compatível.

Código TypeScript:

```typescript
const nome: string = "Guess Game";

function apresentar(): string {
    return `Bem-vindo ao ${nome}`;
}
```

JavaScript equivalente simplificado:

```javascript
const nome = "Guess Game";

function apresentar() {
    return `Bem-vindo ao ${nome}`;
}
```

A anotação `: string` desaparece no JavaScript gerado.

## 5. TypeScript, React, JSX e TSX

React é uma biblioteca JavaScript utilizada para construir interfaces de usuário.

JSX é uma extensão de sintaxe que permite escrever estruturas semelhantes a HTML dentro do código JavaScript.

Quando essa sintaxe é utilizada com TypeScript, os arquivos normalmente possuem a extensão `.tsx`.

| Extensão | Utilização |
|---|---|
| `.js` | JavaScript |
| `.jsx` | JavaScript com JSX |
| `.ts` | TypeScript sem JSX |
| `.tsx` | TypeScript com JSX |

### 5.1. Estrutura real do frontend

No Guess Game, os arquivos relevantes são:

```text
frontend/
├── src/
│   ├── App.tsx
│   ├── index.js
│   ├── reportWebVitals.js
│   ├── setupTests.ts
│   ├── App.test.tsx
│   ├── components/
│   │   ├── Home.tsx
│   │   ├── Maker.tsx
│   │   ├── Breaker.tsx
│   │   └── Breaker.test.tsx
│   └── mocks/
│       └── handlers.ts
├── tsconfig.json
└── package.json
```

Os arquivos `.tsx` contêm componentes React com TypeScript.

Os arquivos `.ts` contêm código TypeScript sem JSX, como a configuração de testes.

Os arquivos `index.js` e `reportWebVitals.js` continuam sendo JavaScript. Portanto, nem todo o frontend está escrito em TypeScript.

## 6. Tipos básicos do TypeScript

O TypeScript permite declarar o tipo de variáveis, parâmetros, propriedades e retornos de funções.

### 6.1. String

Representa textos.

```typescript
let nome: string = "Guess Game";

let mensagem: string = "Bem-vindo ao jogo";

let gameId: string = "game-123";
```

No Guess Game, strings representam a senha, o identificador da partida, os palpites e as mensagens exibidas na interface.

### 6.2. Number

Representa números inteiros ou decimais.

```typescript
let tentativas: number = 5;

let pontuacao: number = 100;

let tempo: number = 30.5;
```

### 6.3. Boolean

Representa valores lógicos:

```typescript
let jogoIniciado: boolean = true;

let jogoFinalizado: boolean = false;
```

### 6.4. Array

Representa uma coleção de valores.

```typescript
let numeros: number[] = [1, 2, 3, 4];

let nomes: string[] = [
    "Jogador 1",
    "Jogador 2"
];
```

Outra forma de declarar arrays:

```typescript
let tentativas: Array<number> = [10, 20, 30];
```

### 6.5. Any

O tipo `any` permite que uma variável receba valores de diferentes tipos.

```typescript
let resposta: any;

resposta = "Partida criada";
resposta = 123;
resposta = true;
```

O uso de `any` reduz a proteção oferecida pelo TypeScript, pois desativa parte das verificações de tipo.

Deve ser evitado sempre que possível.

### 6.6. Unknown

O tipo `unknown` também permite receber qualquer valor, mas exige uma verificação antes de utilizá-lo como um tipo específico.

```typescript
let resposta: unknown = "Partida criada";

if (typeof resposta === "string") {
    console.log(resposta.toUpperCase());
}
```

É mais seguro do que `any` quando o tipo do dado ainda não é conhecido.

### 6.7. Null e Undefined

Representam ausência de valor.

```typescript
let gameId: string | null = null;

let mensagem: string | undefined;
```

Uma variável `gameId` poderá conter uma string ou `null`.

### 6.8. Void

É utilizado em funções que não retornam um valor.

```typescript
function iniciarJogo(): void {
    console.log("Jogo iniciado");
}
```

### 6.9. Never

Representa uma função que nunca termina normalmente ou que nunca retorna um valor.

```typescript
function gerarErro(mensagem: string): never {
    throw new Error(mensagem);
}
```

### 6.10. Object

Representa valores que não são tipos primitivos.

Na prática, é preferível declarar a estrutura esperada utilizando uma interface ou um `type`.

## 7. Inferência de tipos

O TypeScript consegue identificar automaticamente o tipo de uma variável com base no valor inicial.

Esse recurso é chamado de **inferência de tipos**.

Exemplo:

```typescript
let nome = "Guess Game";

let tentativas = 5;

let iniciado = true;
```

O compilador infere:

- `nome`: string.
- `tentativas`: number.
- `iniciado`: boolean.

Não é necessário declarar explicitamente todos os tipos.

Esse comportamento também ocorre no React.

Exemplo do projeto:

```tsx
const [password, setPassword] = useState<string>('');
```

Nesse caso, o tipo foi declarado explicitamente como `string`.

Também seria possível utilizar:

```tsx
const [password, setPassword] = useState('');
```

Como o valor inicial é uma string, o TypeScript consegue inferir o tipo.

A declaração explícita é útil para deixar claro o contrato esperado e evitar ambiguidades em estados mais complexos.

## 8. Declaração de variáveis

O TypeScript utiliza as mesmas palavras-chave do JavaScript.

### 8.1. let

Permite declarar uma variável cujo valor pode ser alterado.

```typescript
let tentativas: number = 0;

tentativas = 1;

tentativas = 2;
```

### 8.2. const

Declara uma variável que não pode receber outra atribuição.

```typescript
const nomeJogo: string = "Guess Game";
```

O uso de `const` é recomendado quando a variável não precisa ser reatribuída.

### 8.3. var

É uma forma antiga de declarar variáveis em JavaScript.

```typescript
var jogador: string = "Jogador 1";
```

Em projetos modernos, normalmente se prefere `const` e `let`, devido ao comportamento de escopo mais previsível.

## 9. Operadores

O TypeScript utiliza os operadores do JavaScript.

### 9.1. Operadores aritméticos

| Operador | Operação |
|---|---|
| `+` | Adição |
| `-` | Subtração |
| `*` | Multiplicação |
| `/` | Divisão |
| `%` | Resto da divisão |
| `**` | Potenciação |

### 9.2. Operadores de comparação

| Operador | Significado |
|---|---|
| `===` | Igualdade estrita |
| `!==` | Diferença estrita |
| `>` | Maior |
| `<` | Menor |
| `>=` | Maior ou igual |
| `<=` | Menor ou igual |

Prefira `===` e `!==` para evitar conversões implícitas de tipos.

### 9.3. Operadores lógicos

| Operador | Significado |
|---|---|
| `&&` | E |
| `\|\|` | OU |
| `!` | Negação |

### 9.4. Operador ternário

Permite realizar uma decisão em uma única expressão.

```typescript
const tentativas: number = 3;

const mensagem: string =
    tentativas > 0
        ? "Continue jogando"
        : "Sem tentativas disponíveis";
```

### 9.5. Nullish coalescing

O operador `??` fornece um valor padrão quando a expressão à esquerda é `null` ou `undefined`.

```typescript
const mensagem: string | null = null;

const texto: string = mensagem ?? "Aguardando resposta";
```

Diferentemente de `||`, ele não substitui valores válidos como `0`, `false` ou `""`.

### 9.6. Optional chaining

O operador `?.` permite acessar propriedades sem provocar erro quando um objeto intermediário é `null` ou `undefined`.

```typescript
interface Jogador {
    nome: string;
}

interface Partida {
    jogador?: Jogador;
}

const partida: Partida = {};

const nome = partida.jogador?.nome;
```

Nesse exemplo, `nome` será `undefined` porque a propriedade `jogador` não foi informada.

## 10. Estruturas condicionais e de repetição

O TypeScript utiliza as estruturas de controle do JavaScript.

### 10.1. if e else

```typescript
const tentativas: number = 3;

if (tentativas > 0) {
    console.log("Continue tentando");
} else {
    console.log("Fim de jogo");
}
```

### 10.2. switch

```typescript
type EstadoJogo =
    "aguardando" |
    "ativo" |
    "finalizado";

const estado: EstadoJogo = "ativo";

switch (estado) {
    case "aguardando":
        console.log("Aguardando jogador");
        break;

    case "ativo":
        console.log("Partida em andamento");
        break;

    case "finalizado":
        console.log("Partida encerrada");
        break;

    default:
        console.log("Estado desconhecido");
}
```

### 10.3. for

```typescript
for (let i = 0; i < 5; i++) {
    console.log(`Tentativa ${i + 1}`);
}
```

### 10.4. while

```typescript
let tentativas: number = 3;

while (tentativas > 0) {
    console.log(`Tentativas restantes: ${tentativas}`);

    tentativas--;
}
```

### 10.5. for...of

Percorre os valores de uma coleção.

```typescript
const numeros: number[] = [10, 20, 30];

for (const numero of numeros) {
    console.log(numero);
}
```

### 10.6. forEach

Executa uma função para cada elemento do array.

```typescript
const tentativas: number[] = [10, 20, 30];

tentativas.forEach((tentativa) => {
    console.log(tentativa);
});
```

## 11. Funções no TypeScript

Funções representam blocos reutilizáveis de código.

O TypeScript permite definir os tipos dos parâmetros e do retorno.

### 11.1. Função tradicional

```typescript
function somar(a: number, b: number): number {
    return a + b;
}

const resultado: number = somar(10, 20);
```

### 11.2. Função sem retorno

```typescript
function mostrarMensagem(mensagem: string): void {
    console.log(mensagem);
}
```

### 11.3. Parâmetros opcionais

O símbolo `?` indica que um parâmetro é opcional.

```typescript
function criarMensagem(
    nome: string,
    apelido?: string
): string {
    return apelido
        ? `Olá, ${nome} (${apelido})`
        : `Olá, ${nome}`;
}
```

### 11.4. Parâmetros com valor padrão

```typescript
function iniciarPartida(
    tentativas: number = 5
): string {
    return `Partida iniciada com ${tentativas} tentativas`;
}
```

### 11.5. Arrow functions

São funções declaradas utilizando a sintaxe `=>`.

```typescript
const multiplicar = (
    a: number,
    b: number
): number => {
    return a * b;
};
```

Uma versão simplificada:

```typescript
const multiplicar = (a: number, b: number): number => a * b;
```

Essa sintaxe é bastante utilizada em aplicações React.

### 11.6. Callbacks

Uma callback é uma função passada como argumento para outra função.

```typescript
function executarAcao(callback: () => void): void {
    callback();
}

executarAcao(() => {
    console.log("Ação executada");
});
```

No React, callbacks são frequentemente utilizadas em eventos de botões e formulários.

## 12. Interfaces

Uma interface define a estrutura que um objeto deve possuir.

É um recurso importante para representar contratos de dados e propriedades de componentes.

### 12.1. Criando uma interface

Exemplo didático relacionado ao Guess Game:

```typescript
interface Jogador {
    nome: string;
    tentativas: number;
    ativo: boolean;
}
```

Agora é possível declarar objetos que seguem essa estrutura:

```typescript
const jogador: Jogador = {
    nome: "Jogador 1",
    tentativas: 5,
    ativo: true
};
```

Se uma propriedade obrigatória não for informada ou receber um tipo incompatível, o TypeScript apresentará um erro.

### 12.2. Propriedades opcionais

```typescript
interface Jogador {
    nome: string;
    tentativas: number;
    apelido?: string;
}
```

A propriedade `apelido` não é obrigatória.

### 12.3. Propriedades somente leitura

```typescript
interface Partida {
    readonly id: string;
    tentativas: number;
}
```

A propriedade `id` não poderá receber uma nova atribuição depois da inicialização.

Essa proteção é aplicada pelo sistema de tipos e não representa imutabilidade profunda em tempo de execução.

### 12.4. Interfaces para respostas de API

O frontend pode definir a estrutura esperada de uma resposta recebida do backend.

Exemplo:

```typescript
interface CriarPartidaResponse {
    game_id: string;
}
```

A rota Flask `POST /create` retorna um objeto JSON com a propriedade `game_id`.

Portanto, essa interface representa o formato esperado para a resposta de criação de partida.

**Importante:** essa interface é um exemplo de como o contrato poderia ser declarado. Ela não existe atualmente nos componentes do projeto.

### 12.5. Extensão de interfaces

Uma interface pode herdar propriedades de outra interface.

```typescript
interface Pessoa {
    nome: string;
}

interface Jogador extends Pessoa {
    tentativas: number;
}
```

O objeto `Jogador` possui as propriedades `nome` e `tentativas`.

## 13. Type Aliases

O `type` permite criar nomes para tipos existentes ou definir estruturas personalizadas.

```typescript
type Identificador = string;

type EstadoJogo =
    "aguardando" |
    "ativo" |
    "finalizado";
```

Utilização:

```typescript
const gameId: Identificador = "game-123";

const estado: EstadoJogo = "ativo";
```

### 13.1. Union Types

Permitem que uma variável aceite mais de um tipo.

```typescript
type Resposta = string | number;

let resultado: Resposta;

resultado = "Acertou";

resultado = 10;
```

### 13.2. Intersection Types

Permitem combinar tipos.

```typescript
type Pessoa = {
    nome: string;
};

type Jogador = {
    tentativas: number;
};

type JogadorCompleto = Pessoa & Jogador;
```

O tipo `JogadorCompleto` possui as propriedades dos dois tipos.

### 13.3. Interface versus Type

| Recurso | Interface | Type |
|---|---|---|
| Estruturar objetos | Sim | Sim |
| Extensão | `extends` | Interseção `&` |
| Union Types | Não diretamente | Sim |
| Tipos primitivos | Não | Sim |
| Declaração repetida com extensão | Sim | Não funciona da mesma maneira |

Na prática, ambos são úteis. Interfaces são frequentemente utilizadas para contratos de objetos, enquanto `type` oferece flexibilidade para uniões e composições.

**No código atual do Guess Game, não existem declarações próprias de `interface` ou `type` nos componentes principais.** Os exemplos desta seção são recursos complementares da linguagem.

## 14. Enums

Enums permitem representar um conjunto de valores nomeados.

```typescript
enum EstadoPartida {
    Aguardando,
    Ativa,
    Finalizada
}
```

Utilização:

```typescript
const estado: EstadoPartida = EstadoPartida.Ativa;
```

Também é possível utilizar valores textuais:

```typescript
enum EstadoPartida {
    Aguardando = "aguardando",
    Ativa = "ativa",
    Finalizada = "finalizada"
}
```

Em projetos modernos, uma união de strings também pode ser uma alternativa simples:

```typescript
type EstadoPartida =
    "aguardando" |
    "ativa" |
    "finalizada";
```

Enums não são utilizados nos componentes atuais do Guess Game.

## 15. Generics

Generics permitem criar funções, interfaces e tipos reutilizáveis que trabalham com diferentes tipos de dados sem perder a verificação de tipos.

Exemplo:

```typescript
function retornarValor<T>(valor: T): T {
    return valor;
}
```

Utilização:

```typescript
const nome = retornarValor<string>("Guess Game");

const tentativas = retornarValor<number>(5);
```

O tipo `T` funciona como um parâmetro de tipo.

### 15.1. Generics em interfaces

```typescript
interface RespostaAPI<T> {
    sucesso: boolean;
    dados: T;
}
```

Uma resposta que contém informações de jogador:

```typescript
interface Jogador {
    nome: string;
    tentativas: number;
}

const resposta: RespostaAPI<Jogador> = {
    sucesso: true,
    dados: {
        nome: "Jogador 1",
        tentativas: 5
    }
};
```

Esse recurso é útil quando diferentes endpoints retornam estruturas distintas, mas compartilham um formato geral.

## 16. Arrays e métodos

O TypeScript utiliza os métodos de arrays do JavaScript, mantendo a verificação dos tipos.

```typescript
const tentativas: number[] = [10, 20, 30, 40];
```

### 16.1. map

Transforma os elementos de um array e retorna outro array.

```typescript
const tentativas: number[] = [1, 2, 3];

const mensagens: string[] = tentativas.map(
    (tentativa) => `Tentativa ${tentativa}`
);
```

### 16.2. filter

Filtra elementos conforme uma condição.

```typescript
const tentativas: number[] = [1, 2, 3, 4, 5];

const restantes = tentativas.filter(
    (tentativa) => tentativa > 2
);
```

### 16.3. find

Retorna o primeiro elemento que atende a uma condição.

```typescript
const numeros: number[] = [10, 20, 30];

const encontrado = numeros.find(
    (numero) => numero === 20
);
```

### 16.4. reduce

Reduz os elementos do array a um único resultado.

```typescript
const tentativas: number[] = [1, 2, 3];

const total = tentativas.reduce(
    (acumulador, atual) => acumulador + atual,
    0
);
```

### 16.5. includes

Verifica se determinado valor existe no array.

```typescript
const estados: string[] = [
    "aguardando",
    "ativo",
    "finalizado"
];

const existe = estados.includes("ativo");
```

## 17. Desestruturação e spread

São recursos da linguagem JavaScript também utilizados em TypeScript.

### 17.1. Desestruturação de objetos

```typescript
interface Jogador {
    nome: string;
    tentativas: number;
}

const jogador: Jogador = {
    nome: "Jogador 1",
    tentativas: 5
};

const { nome, tentativas } = jogador;
```

### 17.2. Desestruturação de arrays

```typescript
const numeros: number[] = [10, 20, 30];

const [primeiro, segundo] = numeros;
```

### 17.3. Spread

O operador `...` permite expandir elementos de arrays e propriedades de objetos.

```typescript
const jogador = {
    nome: "Jogador 1",
    tentativas: 5
};

const jogadorAtualizado = {
    ...jogador,
    tentativas: 4
};
```

O spread é bastante utilizado em aplicações React para produzir novos objetos de estado sem alterar diretamente o objeto anterior.

## 18. Módulos: import e export

Módulos permitem dividir o código em arquivos menores e reutilizar funções, interfaces, tipos e componentes.

### 18.1. Export

Arquivo `jogador.ts`:

```typescript
export interface Jogador {
    nome: string;
    tentativas: number;
}

export function criarJogador(nome: string): Jogador {
    return {
        nome,
        tentativas: 5
    };
}
```

### 18.2. Import

Outro arquivo pode importar os elementos:

```typescript
import {
    Jogador,
    criarJogador
} from "./jogador";

const jogador: Jogador = criarJogador("Jogador 1");
```

### 18.3. Export default

Também é possível exportar um elemento principal:

```typescript
export default function iniciarJogo(): void {
    console.log("Jogo iniciado");
}
```

Importação:

```typescript
import iniciarJogo from "./iniciarJogo";
```

No Guess Game, os componentes `Home`, `Maker` e `Breaker` são exportados como padrão e importados em `App.tsx`.

## 19. TypeScript no React

O React permite construir interfaces utilizando componentes.

Quando utilizado com TypeScript, permite definir os tipos dos componentes, propriedades, estados, eventos e dados utilizados na interface.

No Guess Game, os componentes principais são:

- `App.tsx`
- `Home.tsx`
- `Maker.tsx`
- `Breaker.tsx`

### 19.1. Componentes React

Um componente pode ser declarado como uma função que retorna elementos JSX.

Exemplo:

```tsx
function Home(): JSX.Element {
    return (
        <main>
            <h1>Guess Game</h1>
            <p>Bem-vindo!</p>
        </main>
    );
}

export default Home;
```

O tipo `JSX.Element` representa o elemento JSX retornado pela função.

No projeto, `App.tsx` utiliza essa forma de declaração.

### 19.2. React.FC

`React.FC` é um tipo fornecido pelas definições do React para representar componentes funcionais.

Exemplo:

```tsx
const Home: React.FC = () => {
    return (
        <main>
            <h1>Guess Game</h1>
        </main>
    );
};
```

No Guess Game, esse padrão é utilizado nos componentes:

- `Home.tsx`
- `Maker.tsx`
- `Breaker.tsx`

Os três componentes são declarados como `React.FC` sem uma interface própria de propriedades.

**Observação:** `React.FC` não é obrigatório. Também é possível declarar componentes como funções comuns com retorno JSX tipado ou deixar o retorno ser inferido pelo TypeScript.

### 19.3. Props

Props são propriedades recebidas por um componente pai e utilizadas pelo componente filho.

Exemplo didático:

```tsx
interface JogadorProps {
    nome: string;
    tentativas: number;
}

function JogadorInfo({
    nome,
    tentativas
}: JogadorProps) {
    return (
        <section>
            <h2>{nome}</h2>
            <p>Tentativas: {tentativas}</p>
        </section>
    );
}
```

Utilização:

```tsx
<JogadorInfo
    nome="Jogador 1"
    tentativas={5}
/>
```

A interface `JogadorProps` define quais propriedades o componente espera receber.

**No projeto atual, os componentes `Home`, `Maker` e `Breaker` não recebem props personalizadas.** Eles mantêm suas informações por meio de estados locais.

### 19.4. useState

O hook `useState` permite armazenar e atualizar o estado de um componente React.

Exemplo:

```tsx
import { useState } from "react";

function Tentativas() {
    const [tentativas, setTentativas] = useState<number>(5);

    function utilizarTentativa(): void {
        setTentativas((atual) => Math.max(0, atual - 1));
    }

    return (
        <section>
            <p>Tentativas restantes: {tentativas}</p>

            <button
                onClick={utilizarTentativa}
                disabled={tentativas === 0}
            >
                Utilizar tentativa
            </button>
        </section>
    );
}
```

Explicação:

- `useState<number>(5)` cria um estado numérico iniciado em 5.
- `tentativas` representa o valor atual.
- `setTentativas` atualiza o estado.
- `Math.max()` impede que o contador fique negativo.
- `disabled` desabilita o botão quando não existem tentativas.

### 19.5. useState no Guess Game

Os componentes `Maker.tsx` e `Breaker.tsx` utilizam `useState` com tipagem explícita.

No `Maker.tsx`:

```tsx
const [password, setPassword] = useState<string>('');

const [gameId, setGameId] = useState<string>('');
```

| Estado | Tipo | Finalidade |
|---|---|---|
| `password` | `string` | Armazena a senha informada |
| `gameId` | `string` | Armazena o identificador retornado pela API |

No `Breaker.tsx`:

```tsx
const [gameId, setGameId] = useState<string>('');

const [guess, setGuess] = useState<string>('');

const [result, setResult] = useState<string>('');

const [error, setError] = useState<string>('');
```

| Estado | Tipo | Finalidade |
|---|---|---|
| `gameId` | `string` | Identificador da partida |
| `guess` | `string` | Palpite digitado |
| `result` | `string` | Resultado da tentativa |
| `error` | `string` | Mensagem de erro |

Todos esses estados são iniciados com uma string vazia.

Não há estados com interfaces ou union types personalizados nesses componentes.

### 19.6. Eventos tipados

O TypeScript permite tipar eventos do navegador e do React.

Exemplo:

```tsx
import { useState, ChangeEvent } from "react";

function FormularioJogador() {
    const [nome, setNome] = useState<string>("");

    function alterarNome(
        event: ChangeEvent<HTMLInputElement>
    ): void {
        setNome(event.target.value);
    }

    return (
        <input
            type="text"
            value={nome}
            onChange={alterarNome}
        />
    );
}
```

O tipo `ChangeEvent<HTMLInputElement>` indica que o evento está associado à alteração de um elemento HTML de entrada.

Outros tipos comuns:

| Tipo | Utilização |
|---|---|
| `ChangeEvent<HTMLInputElement>` | Alteração de input |
| `ChangeEvent<HTMLTextAreaElement>` | Alteração de textarea |
| `FormEvent<HTMLFormElement>` | Submissão de formulário |
| `MouseEvent<HTMLButtonElement>` | Clique em botão |
| `KeyboardEvent<HTMLInputElement>` | Evento de teclado |

### 19.7. Eventos utilizados no Guess Game

Os componentes importam os tipos `ChangeEvent` e `FormEvent` do React.

No `Maker.tsx`:

```tsx
import React, {
    useState,
    ChangeEvent,
    FormEvent
} from 'react';
```

O evento de alteração do campo de senha é tipado assim:

```tsx
const handlePasswordChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setPassword(event.target.value);
};
```

O tipo `ChangeEvent<HTMLInputElement>` informa ao TypeScript que o evento pertence a um campo de entrada HTML.

O evento de envio do formulário utiliza:

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    // Continuação do envio do formulário.
};
```

O tipo `FormEvent<HTMLFormElement>` representa um evento associado a um formulário HTML.

O mesmo padrão é utilizado em `Breaker.tsx`, que possui dois eventos de alteração e um evento de submissão.

### 19.8. Formulários

Exemplo de formulário tipado:

```tsx
import { useState, FormEvent, ChangeEvent } from "react";

function FormularioSenha() {
    const [senha, setSenha] = useState<string>("");

    function alterarSenha(
        event: ChangeEvent<HTMLInputElement>
    ): void {
        setSenha(event.target.value);
    }

    function enviarFormulario(
        event: FormEvent<HTMLFormElement>
    ): void {
        event.preventDefault();

        console.log("Formulário enviado");
    }

    return (
        <form onSubmit={enviarFormulario}>
            <input
                type="password"
                value={senha}
                onChange={alterarSenha}
                placeholder="Digite sua senha"
            />

            <button type="submit">
                Criar partida
            </button>
        </form>
    );
}
```

O método `preventDefault()` impede o comportamento padrão de submissão do formulário, permitindo que o React controle a ação.

### 19.9. useEffect

O hook `useEffect` permite executar efeitos colaterais em componentes React.

Pode ser utilizado para buscar dados, registrar eventos ou sincronizar o componente com recursos externos.

Exemplo didático:

```tsx
import { useEffect, useState } from "react";

function MensagemInicial() {
    const [mensagem, setMensagem] = useState<string>("Carregando...");

    useEffect(() => {
        setMensagem("Bem-vindo ao Guess Game");
    }, []);

    return <p>{mensagem}</p>;
}
```

O array vazio `[]` indica que o efeito não depende de valores reativos. Ele será executado após a montagem do componente, respeitando o comportamento do React Strict Mode no ambiente de desenvolvimento.

**Observação:** `useEffect` não é utilizado nos componentes atuais do Guess Game.

### 19.10. Renderização condicional

O React permite exibir conteúdos diferentes de acordo com o estado.

```tsx
interface EstadoProps {
    iniciado: boolean;
}

function StatusJogo({ iniciado }: EstadoProps) {
    return (
        <section>
            {iniciado ? (
                <p>Partida em andamento</p>
            ) : (
                <p>Aguardando início da partida</p>
            )}
        </section>
    );
}
```

No Guess Game, os componentes utilizam o operador `&&` para apresentar resultados somente quando os estados possuem valores.

Exemplo real do `Maker.tsx`:

```tsx
{gameId && <p>Game ID: {gameId}</p>}
```

O identificador é exibido quando `gameId` não está vazio.

No `Breaker.tsx`:

```tsx
{error && <p className="error">{error}</p>}
```

A mensagem de erro é exibida quando existe conteúdo no estado `error`.

### 19.11. Renderização de listas

O método `map()` é utilizado para gerar elementos a partir de arrays.

```tsx
interface TentativaProps {
    valores: number[];
}

function ListaTentativas({ valores }: TentativaProps) {
    return (
        <ul>
            {valores.map((valor, indice) => (
                <li key={indice}>
                    Tentativa {indice + 1}: {valor}
                </li>
            ))}
        </ul>
    );
}
```

A propriedade `key` permite ao React identificar os elementos da lista durante atualizações.

Quando existir um identificador estável para cada item, ele deve ser preferido ao índice do array.

**Observação:** os componentes atuais do Guess Game não utilizam `map()` para renderizar listas.

## 20. Funções assíncronas e Promise

O TypeScript utiliza os recursos assíncronos do JavaScript.

Uma função declarada com `async` retorna uma Promise.

Exemplo:

```typescript
async function buscarPartida(): Promise<string> {
    return "Partida encontrada";
}
```

Para consumir o resultado:

```typescript
async function executar(): Promise<void> {
    const resultado = await buscarPartida();

    console.log(resultado);
}
```

O `await` aguarda a resolução da Promise antes de continuar a execução daquela função.

### 20.1. Async e await no Guess Game

Os componentes `Maker.tsx` e `Breaker.tsx` utilizam funções assíncronas para enviar requisições à API Flask.

No `Maker.tsx`:

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    try {
        const backendUrl = process.env.REACT_APP_BACKEND_URL;

        const response = await fetch(`${backendUrl}/create`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ password }),
        });

        const data = await response.json();

        setGameId(data.game_id);
    } catch (error) {
        console.error(error);
    }
};
```

Nesse código:

- `async` declara a função como assíncrona.
- `await fetch()` aguarda a resposta HTTP.
- `await response.json()` aguarda a interpretação do corpo da resposta.
- `setGameId()` atualiza o estado com o identificador recebido.

A implementação real também utiliza `AbortController` e um temporizador de cinco segundos para tentar cancelar a requisição caso o tempo limite seja atingido.

### 20.2. Tipagem do retorno assíncrono

Uma função assíncrona pode declarar explicitamente o tipo `Promise`.

Exemplo:

```typescript
async function consultarStatus(): Promise<string> {
    return "Disponível";
}
```

No código atual, as funções `handleSubmit` não declaram explicitamente `Promise<void>`. O TypeScript infere o retorno assíncrono a partir do conteúdo da função.

## 21. Tratamento de erros e unknown

O TypeScript permite utilizar `unknown` para representar valores cujo tipo ainda não foi determinado.

Em blocos `catch`, o tratamento deve considerar que o valor capturado pode não ser uma instância de `Error`.

Exemplo:

```typescript
try {
    throw new Error("Falha na operação");
} catch (error: unknown) {
    if (error instanceof Error) {
        console.error(error.message);
    } else {
        console.error("Erro desconhecido");
    }
}
```

### 21.1. Tratamento de erro no Maker.tsx

O componente `Maker.tsx` utiliza a verificação:

```tsx
catch (error) {
    if (error instanceof Error) {
        console.error('Error creating game:', error.message);

        if (error.name === 'AbortError') {
            console.error('Fetch aborted due to timeout');
        }
    } else {
        console.error('An unexpected error occurred');
    }
}
```

Como o projeto utiliza `strict: true` no `tsconfig.json`, a variável capturada no `catch` é tratada como `unknown` pela configuração de TypeScript 4.4.

A verificação `error instanceof Error` permite acessar propriedades como `message` e `name` com segurança.

### 21.2. Tratamento de erro no Breaker.tsx

O componente `Breaker.tsx` utiliza:

```tsx
catch (error) {
    console.error('Error submitting guess:', error);

    setError('Game not found');
}
```

Nesse caso, o erro é registrado no console e uma mensagem é armazenada no estado `error`.

A mensagem apresentada é genérica e não diferencia uma falha de conexão de um identificador de partida inexistente.

## 22. TypeScript e comunicação com APIs

O frontend do Guess Game se comunica com o backend Flask por meio de requisições HTTP.

Essa comunicação utiliza `fetch()`, que retorna uma Promise.

O TypeScript pode descrever o formato esperado das requisições e respostas.

### 22.1. Formato da resposta de criação

A rota Flask `POST /create` retorna um objeto JSON com a propriedade `game_id`.

Uma interface que representa esse contrato seria:

```typescript
interface CriarPartidaResponse {
    game_id: string;
}
```

Essa interface é um exemplo de tipagem que poderia ser incorporada ao projeto. Ela não está declarada atualmente nos componentes.

### 22.2. Utilizando fetch

Exemplo de implementação com tipagem explícita:

```typescript
interface CriarPartidaResponse {
    game_id: string;
}

async function criarPartida(
    senha: string
): Promise<CriarPartidaResponse> {

    const response = await fetch("/create", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            password: senha
        })
    });

    if (!response.ok) {
        throw new Error("Não foi possível criar a partida");
    }

    const dados = await response.json() as CriarPartidaResponse;

    return dados;
}
```

Explicação:

1. A função recebe uma senha.
2. Executa uma requisição HTTP POST.
3. Informa que o corpo da requisição está no formato JSON.
4. Converte o objeto JavaScript em JSON com `JSON.stringify`.
5. Verifica se a resposta HTTP foi bem-sucedida.
6. Interpreta o corpo da resposta.
7. Informa ao compilador o tipo esperado dos dados.
8. Retorna os dados.

**Atenção:** o uso de `as CriarPartidaResponse` é uma asserção de tipo. Ele não valida o JSON recebido. Para validar dados externos, é necessário utilizar verificações em tempo de execução.

### 22.3. Situação atual no Guess Game

Os componentes utilizam:

```tsx
const data = await response.json();
```

O resultado de `response.json()` não recebe uma interface própria no código atual.

Consequentemente, a estrutura `data.game_id` no Maker e `data.result` no Breaker não possuem um contrato de resposta explicitamente declarado no componente.

Essa é uma oportunidade de melhoria: definir interfaces para as respostas da API e validar os dados recebidos antes de utilizá-los.

## 23. Tipos efetivamente utilizados no Guess Game

Esta seção consolida as tipagens encontradas nos arquivos reais do frontend.

### 23.1. App.tsx

O componente principal utiliza:

```tsx
function App(): JSX.Element {
    return (
        // Estrutura da aplicação
    );
}
```

O tipo `JSX.Element` indica que a função retorna um elemento JSX.

O arquivo também importa os componentes `Maker`, `Breaker` e `Home`.

### 23.2. Home.tsx

O componente inicial utiliza:

```tsx
const Home: React.FC = () => {
    return (
        <div>
            <h1>Welcome to the Guess Word Game</h1>
        </div>
    );
};
```

O tipo `React.FC` representa um componente funcional React.

O componente não declara estados, interfaces próprias ou props personalizadas.

### 23.3. Maker.tsx

Os tipos utilizados são:

```tsx
React.FC
useState<string>
ChangeEvent<HTMLInputElement>
FormEvent<HTMLFormElement>
```

Responsabilidades:

- `React.FC`: tipa o componente.
- `useState<string>`: tipa os estados `password` e `gameId`.
- `ChangeEvent<HTMLInputElement>`: tipa o evento de alteração da senha.
- `FormEvent<HTMLFormElement>`: tipa o evento de submissão do formulário.

### 23.4. Breaker.tsx

Os tipos utilizados são:

```tsx
React.FC
useState<string>
ChangeEvent<HTMLInputElement>
FormEvent<HTMLFormElement>
```

Responsabilidades:

- `React.FC`: tipa o componente.
- `useState<string>`: tipa `gameId`, `guess`, `result` e `error`.
- `ChangeEvent<HTMLInputElement>`: tipa os eventos de alteração dos campos.
- `FormEvent<HTMLFormElement>`: tipa o envio do formulário.

### 23.5. Breaker.test.tsx

O teste utiliza o tipo `FetchMock`:

```tsx
import { FetchMock } from 'jest-fetch-mock';

const fetch = global.fetch as FetchMock;
```

Nesse exemplo:

- `FetchMock` é um tipo fornecido pela biblioteca `jest-fetch-mock`.
- `global.fetch` representa a função Fetch disponibilizada no ambiente de testes.
- `as FetchMock` é uma asserção de tipo.

A asserção informa ao TypeScript que o valor deve ser tratado como `FetchMock`, permitindo utilizar métodos de simulação, como `mockResponseOnce()`.

### 23.6. Resumo das tipagens reais

| Arquivo | Tipos e recursos encontrados |
|---|---|
| `App.tsx` | `JSX.Element` |
| `Home.tsx` | `React.FC` |
| `Maker.tsx` | `React.FC`, `useState<string>`, `ChangeEvent<HTMLInputElement>`, `FormEvent<HTMLFormElement>` |
| `Breaker.tsx` | `React.FC`, `useState<string>`, `ChangeEvent<HTMLInputElement>`, `FormEvent<HTMLFormElement>` |
| `Breaker.test.tsx` | `FetchMock`, asserção `as FetchMock` |
| `App.test.tsx` | TypeScript com React Testing Library; não declara interfaces próprias |
| `setupTests.ts` | TypeScript, imports e configuração de mocks |
| `handlers.ts` | Arquivo TypeScript com handlers de exemplo comentados |

**Importante:** não foram encontradas interfaces ou tipos personalizados para jogadores, partidas ou respostas da API nos componentes principais. Os exemplos apresentados nas seções anteriores são didáticos e não devem ser confundidos com declarações existentes no projeto.

## 24. Configuração do TypeScript: tsconfig.json

A configuração principal do TypeScript fica no arquivo:

```text
frontend/tsconfig.json
```

Esse arquivo define como o TypeScript deve analisar o código.

Para consultar seu conteúdo:

PowerShell:

```powershell
Get-Content .\frontend\tsconfig.json
```

Linux:

```bash
cat frontend/tsconfig.json
```

### 24.1. Configurações utilizadas no projeto

O arquivo real contém, entre outras opções:

```json
{
    "compilerOptions": {
        "jsx": "react",
        "target": "es2016",
        "module": "commonjs",
        "esModuleInterop": true,
        "forceConsistentCasingInFileNames": true,
        "strict": true,
        "skipLibCheck": true
    }
}
```

Esse trecho apresenta as principais opções, mas não representa necessariamente o arquivo completo.

### 24.2. Principais parâmetros

| Parâmetro | Valor no projeto | Finalidade |
|---|---|---|
| `jsx` | `react` | Define o tratamento do JSX |
| `target` | `es2016` | Define a versão JavaScript de referência para a transformação |
| `module` | `commonjs` | Define o formato de módulos |
| `esModuleInterop` | `true` | Facilita a interoperabilidade entre módulos |
| `forceConsistentCasingInFileNames` | `true` | Verifica consistência de maiúsculas e minúsculas nos nomes de arquivos |
| `strict` | `true` | Habilita verificações rigorosas de tipos |
| `skipLibCheck` | `true` | Ignora a verificação de arquivos de declaração de tipos de dependências |

### 24.3. Strict

A opção `strict` ativa um conjunto de verificações mais rigorosas.

Entre elas:

- `noImplicitAny`: evita que parâmetros e variáveis fiquem implicitamente tipados como `any`.
- `strictNullChecks`: trata `null` e `undefined` de forma mais rigorosa.
- `strictFunctionTypes`: aplica verificações mais rigorosas em tipos de funções.
- `strictPropertyInitialization`: verifica inicialização de propriedades de classes.
- `useUnknownInCatchVariables`: utiliza `unknown` como tipo padrão das variáveis capturadas em `catch`.

No projeto, essas opções individuais aparecem comentadas no `tsconfig.json`, mas são ativadas pelo conjunto de verificações habilitado com `strict: true`.

### 24.4. Exclusões

O `tsconfig.json` também exclui:

```json
{
    "exclude": [
        "cypress.config.ts",
        "cypress",
        "node_modules"
    ]
}
```

Isso significa que os arquivos e diretórios indicados não fazem parte da análise normal desse projeto TypeScript.

Os testes E2E do Cypress possuem configuração própria e não devem ser confundidos com a compilação dos componentes da aplicação.

## 25. TypeScript e package.json

O arquivo `package.json` registra informações e dependências do projeto frontend.

Para consultar as dependências:

PowerShell:

```powershell
Get-Content .\frontend\package.json
```

Linux:

```bash
cat frontend/package.json
```

No projeto, a dependência relacionada ao compilador é:

```json
"typescript": "^4.4.2"
```

Outras dependências importantes:

| Dependência | Finalidade |
|---|---|
| `typescript` | Compilador e sistema de tipos |
| `react` | Biblioteca de interface |
| `react-dom` | Integração React com o DOM |
| `react-scripts` | Ferramentas de desenvolvimento e build do Create React App |
| `@types/jest` | Tipagens para Jest |
| `@types/mocha` | Tipagens para Mocha |

As definições de tipos utilizadas pelo React também são disponibilizadas pelas dependências do ecossistema React instalado no projeto.

## 26. Comandos úteis do TypeScript

### 26.1. Verificar a versão

```bash
npx tsc --version
```

### 26.2. Criar um tsconfig

```bash
npx tsc --init
```

Esse comando cria um arquivo de configuração inicial.

### 26.3. Verificar os tipos

```bash
npx tsc --noEmit
```

O comando verifica os tipos sem gerar arquivos JavaScript.

A execução deve ocorrer no diretório do frontend:

```powershell
cd frontend
npx tsc --noEmit
```

### 26.4. Executar o frontend

O `package.json` define os comandos:

```json
{
    "scripts": {
        "start": "react-scripts start",
        "build": "react-scripts build",
        "test": "react-scripts test",
        "eject": "react-scripts eject"
    }
}
```

Para iniciar:

```bash
npm start
```

Para gerar o build:

```bash
npm run build
```

Para executar os testes:

```bash
npm test
```

O processo de build utiliza o conjunto de ferramentas do Create React App, que transforma o código TypeScript e JSX para os arquivos que serão servidos pelo NGINX.

## 27. TypeScript e testes

O TypeScript também é utilizado nos testes automatizados do frontend.

A estrutura inclui:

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

### 27.1. App.test.tsx

O arquivo testa a renderização da aplicação e a presença dos links de navegação.

Ele utiliza:

- React Testing Library.
- Jest.
- JSX.
- TypeScript.

### 27.2. Breaker.test.tsx

O arquivo testa o componente `Breaker`.

Um dos recursos utilizados é:

```tsx
import { FetchMock } from 'jest-fetch-mock';

const fetch = global.fetch as FetchMock;
```

A tipagem `FetchMock` permite acessar os métodos de simulação de respostas HTTP.

Exemplo utilizado no teste:

```tsx
fetch.mockResponseOnce(
    JSON.stringify({ result: 'Correct' })
);
```

Isso permite simular uma resposta da API sem depender de um backend Flask em execução.

### 27.3. setupTests.ts

O arquivo configura o ambiente de testes e habilita `jest-fetch-mock`.

Ele também utiliza TypeScript e importações de módulos.

### 27.4. handlers.ts

O arquivo `src/mocks/handlers.ts` contém exemplos de handlers MSW, mas eles estão comentados.

Portanto, não se deve afirmar que o Mock Service Worker está interceptando as requisições da aplicação na configuração atual.

## 28. TypeScript e Docker

No Guess Game, o frontend utiliza um Dockerfile com múltiplas etapas.

A primeira etapa utiliza Node.js para instalar dependências e gerar a aplicação React.

A etapa final utiliza NGINX para servir os arquivos estáticos gerados.

Fluxo simplificado:

```mermaid
flowchart TD
    A["Código React e TypeScript"]
    B["Imagem Node.js"]
    C["Instalação de dependências"]
    D["Build do frontend"]
    E["Arquivos JavaScript, CSS e HTML"]
    F["Imagem NGINX"]
    G["Aplicação disponibilizada ao navegador"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

O processo utiliza:

```dockerfile
FROM node:18.17.0-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN npm ci

COPY . .

RUN npm run build
```

Essa etapa prepara o ambiente Node.js e executa o build da aplicação.

A etapa final utiliza NGINX:

```dockerfile
FROM nginx:1.28-alpine

COPY --from=builder /app/build /usr/share/nginx/html
```

O NGINX não precisa executar TypeScript. Ele serve os arquivos estáticos produzidos durante o build.

## 29. Boas práticas de desenvolvimento com TypeScript

### 29.1. Evitar o uso excessivo de any

Evite:

```typescript
function processar(dados: any): any {
    return dados;
}
```

Prefira definir tipos específicos:

```typescript
interface DadosJogador {
    nome: string;
    tentativas: number;
}

function processar(
    dados: DadosJogador
): DadosJogador {
    return dados;
}
```

### 29.2. Criar interfaces para estruturas reutilizadas

Quando vários componentes utilizam a mesma estrutura de dados, centralize a definição do tipo.

```typescript
interface Partida {
    gameId: string;
    tentativas: number;
}
```

### 29.3. Tipar os parâmetros das funções

```typescript
function validarSenha(senha: string): boolean {
    return senha.length >= 4;
}
```

### 29.4. Utilizar tipos de retorno

```typescript
function obterMensagem(): string {
    return "Partida criada";
}
```

### 29.5. Tratar null e undefined

```typescript
const gameId: string | null = null;

if (gameId !== null) {
    console.log(gameId.toUpperCase());
}
```

### 29.6. Evitar modificar estados diretamente no React

Em estados React, prefira criar uma nova coleção:

```tsx
setTentativas((atuais) => [
    ...atuais,
    4
]);
```

### 29.7. Utilizar nomes descritivos

Prefira:

```typescript
const tentativasRestantes: number = 5;
```

Em vez de:

```typescript
const x: number = 5;
```

### 29.8. Separar responsabilidades

Uma organização possível:

```text
src/
├── components/
│   ├── Home.tsx
│   ├── Maker.tsx
│   └── Breaker.tsx
├── types/
│   └── game.ts
├── services/
│   └── gameService.ts
└── App.tsx
```

Essa é uma sugestão de organização, não uma descrição da estrutura atual do projeto.

## 30. Erros comuns em TypeScript

### 30.1. Tipo incompatível

```typescript
let tentativas: number = 5;

tentativas = "cinco";
```

Problema: uma string foi atribuída a uma variável numérica.

Correção:

```typescript
let tentativas: number = 5;

tentativas = 4;
```

### 30.2. Propriedade inexistente

```typescript
interface Jogador {
    nome: string;
}

const jogador: Jogador = {
    nome: "Jogador 1"
};

console.log(jogador.id);
```

Problema: a interface não declara a propriedade `id`.

### 30.3. Parâmetro incorreto

```typescript
function somar(a: number, b: number): number {
    return a + b;
}

somar("10", 20);
```

Problema: o primeiro argumento não corresponde ao tipo esperado.

### 30.4. Possibilidade de null

```typescript
let gameId: string | null = null;

console.log(gameId.toUpperCase());
```

Problema: `gameId` pode ser `null`.

Correção:

```typescript
if (gameId !== null) {
    console.log(gameId.toUpperCase());
}
```

### 30.5. Resposta de API sem validação

```typescript
const dados = await response.json() as CriarPartidaResponse;
```

Problema: o TypeScript não verifica automaticamente se o servidor realmente enviou a estrutura declarada.

A solução é validar os dados recebidos antes de utilizá-los.

## 31. Diferença entre TypeScript, JavaScript, React e JSX

Essas tecnologias possuem responsabilidades diferentes e trabalham em conjunto.

| Tecnologia | Responsabilidade |
|---|---|
| JavaScript | Linguagem de programação executada no navegador |
| TypeScript | Adiciona tipagem estática e recursos ao JavaScript |
| React | Biblioteca para construção de interfaces |
| JSX | Sintaxe para descrever estruturas de interface |
| TSX | Utilização de JSX em arquivos TypeScript |
| HTML | Linguagem de marcação utilizada para estruturar documentos |
| CSS | Linguagem utilizada para estilizar interfaces |

No Guess Game, o TypeScript permite tipar os componentes React, enquanto o JSX descreve a interface e o CSS controla a apresentação visual.

## 32. Resumo dos principais recursos

| Recurso | Finalidade |
|---|---|
| `string` | Representar textos |
| `number` | Representar números |
| `boolean` | Representar valores lógicos |
| `Array<T>` | Representar coleções |
| `interface` | Definir contratos de objetos |
| `type` | Criar tipos personalizados |
| `enum` | Definir conjuntos de valores nomeados |
| `union` | Permitir diferentes tipos |
| `intersection` | Combinar tipos |
| `generics` | Criar estruturas reutilizáveis |
| `any` | Desabilitar verificações de tipo para um valor |
| `unknown` | Representar valores desconhecidos com segurança |
| `void` | Indicar ausência de retorno |
| `never` | Indicar ausência de retorno normal |
| `import` | Importar módulos |
| `export` | Exportar módulos |
| `Promise<T>` | Representar operações assíncronas |
| `async/await` | Trabalhar com operações assíncronas |
| `useState` | Gerenciar estados React |
| `useEffect` | Executar efeitos React |
| `props` | Compartilhar dados entre componentes |

## 33. Referências oficiais

- [TypeScript — Documentação oficial](https://www.typescriptlang.org/docs/)
- [TypeScript — Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- [TypeScript — Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html)
- [TypeScript — Interfaces](https://www.typescriptlang.org/docs/handbook/2/objects.html)
- [TypeScript — Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html)
- [TypeScript — TSConfig Reference](https://www.typescriptlang.org/tsconfig/)
- [React — Documentação oficial](https://react.dev/)
- [React — TypeScript](https://react.dev/learn/typescript)
- [React — Respondendo a eventos](https://react.dev/learn/responding-to-events)
- [React — Gerenciando estado](https://react.dev/learn/managing-state)

## 34. Conclusão

TypeScript amplia o JavaScript ao adicionar tipagem estática, interfaces, tipos personalizados, generics e mecanismos de verificação de código.

No Guess Game, o TypeScript é utilizado principalmente nos componentes React e nos arquivos de testes.

As tipagens efetivamente utilizadas incluem:

- `React.FC` para os componentes funcionais.
- `JSX.Element` para o retorno do componente principal.
- `useState<string>` para os estados dos formulários.
- `ChangeEvent<HTMLInputElement>` para alterações nos campos.
- `FormEvent<HTMLFormElement>` para submissões de formulários.
- `FetchMock` para simular requisições nos testes.

O projeto também possui configuração rigorosa de tipos por meio de `strict: true` no `tsconfig.json`.

Embora o TypeScript ofereça recursos para definir interfaces e contratos de dados, os componentes atuais ainda não possuem interfaces próprias para as respostas da API. A inclusão dessas definições seria uma melhoria possível para tornar a comunicação entre frontend e backend mais explícita e segura.

Para manter a documentação fiel à implementação, é importante distinguir os recursos efetivamente utilizados daqueles apresentados apenas como exemplos de aprendizado.