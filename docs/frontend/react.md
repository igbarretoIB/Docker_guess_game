# React — Guia completo

## 1. O que é React?

**React** é uma biblioteca JavaScript utilizada para construir interfaces de usuário (*User Interfaces — UI*).

Desenvolvida originalmente pelo Facebook, atualmente Meta, permite dividir uma aplicação em partes menores chamadas **componentes**.

Cada componente representa uma parte da interface e pode possuir:

- Estrutura visual.
- Dados e estados próprios.
- Funções.
- Eventos.
- Regras de apresentação.
- Integração com APIs.

O React facilita a construção de interfaces dinâmicas, nas quais o conteúdo apresentado muda conforme as ações do usuário e os dados recebidos pela aplicação.

No Guess Game, o React é utilizado para construir o frontend, permitindo que o jogador crie partidas, informe identificadores e envie palpites. O processamento das operações é realizado pelo backend Flask.

### 1.1. Para que serve o React?

O React pode ser utilizado para desenvolver:

- Sistemas web.
- Dashboards.
- Aplicações administrativas.
- Plataformas de comércio eletrônico.
- Sistemas de gerenciamento.
- Aplicações de página única (*Single Page Applications — SPA*).

No Guess Game, permite organizar a interface em componentes e atualizar as informações exibidas sem recarregar toda a página a cada interação.

### 1.2. React é uma biblioteca ou framework?

O React é uma **biblioteca**, não um framework completo.

Sua responsabilidade principal é a construção da interface. Outras funcionalidades podem ser adicionadas por bibliotecas complementares.

| Tecnologia | Responsabilidade no frontend |
|---|---|
| React | Construção e organização da interface |
| React DOM | Integração do React com o DOM do navegador |
| React Router DOM | Gerenciamento das rotas da aplicação |
| TypeScript | Tipagem estática do JavaScript |
| Fetch API | Comunicação HTTP com o backend |
| Jest | Execução de testes |
| React Testing Library | Testes de componentes e interações |
| Cypress | Testes automatizados de ponta a ponta |
| NGINX | Disponibilização dos arquivos e proxy das requisições |

O Guess Game utiliza React 18.2.0 e React Router DOM 6.22.3, conforme as dependências declaradas em `frontend/package.json`.

---

## 2. Como funciona o React?

O React trabalha com componentes que descrevem a interface.

Em vez de desenvolver toda a aplicação em um único arquivo, o código é dividido em componentes menores, que podem ser organizados e combinados.

No Guess Game, os principais componentes são:

| Componente | Responsabilidade |
|---|---|
| `App.tsx` | Componente principal e configuração da navegação |
| `Home.tsx` | Tela inicial e atalhos para as funcionalidades |
| `Maker.tsx` | Formulário para criação de partidas |
| `Breaker.tsx` | Formulário para envio de palpites |

### 2.1. Fluxo de funcionamento

```mermaid
flowchart TD
    A["Navegador carrega index.html"]
    B["src/index.js"]
    C["React DOM: createRoot"]
    D["React.StrictMode"]
    E["App.tsx"]
    F["React Router"]
    G["Home, Maker ou Breaker"]
    H["Interação do usuário"]
    I["Atualização de estado"]
    J["Nova renderização"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    J --> G
```

O fluxo representa a inicialização e a atualização da interface:

1. O navegador carrega o documento HTML.
2. O arquivo `index.js` inicializa o React.
3. O React DOM conecta a aplicação ao elemento HTML de destino.
4. O componente `App` é renderizado.
5. O React Router identifica a rota atual.
6. O componente correspondente é apresentado.
7. O usuário interage com a interface.
8. Os estados são atualizados quando necessário.
9. O React atualiza a interface.

### 2.2. O que é o DOM?

DOM significa *Document Object Model*.

É a representação estruturada de um documento HTML como uma árvore de objetos que podem ser acessados e modificados por JavaScript.

Exemplo:

```html
<div>
    <h1>Guess Game</h1>
    <p>Bem-vindo ao jogo!</p>
</div>
```

Representação conceitual:

```text
document
└── div
    ├── h1
    │   └── "Guess Game"
    └── p
        └── "Bem-vindo ao jogo!"
```

O React DOM é responsável por conectar a árvore de elementos React ao DOM do navegador e aplicar as atualizações necessárias.

---

## 3. React, JavaScript, TypeScript, JSX e TSX

O React trabalha em conjunto com outras tecnologias.

| Tecnologia | Finalidade |
|---|---|
| HTML | Estrutura do documento |
| CSS | Estilização |
| JavaScript | Lógica de programação |
| TypeScript | Tipagem estática |
| JSX | Sintaxe para descrever interfaces |
| TSX | JSX utilizado em arquivos TypeScript |
| React | Construção e atualização da interface |

### 3.1. JSX

JSX é uma extensão de sintaxe que permite escrever marcação semelhante a HTML dentro do JavaScript.

Exemplo:

```jsx
function Saudacao() {
    return (
        <div>
            <h1>Guess Game</h1>
            <p>Bem-vindo ao jogo!</p>
        </div>
    );
}
```

O conteúdo retornado pela função descreve os elementos que o React deve apresentar.

### 3.2. TSX

TSX é a utilização de JSX em arquivos TypeScript.

No Guess Game, os componentes React estão implementados em arquivos `.tsx`:

```text
frontend/src/
├── App.tsx
└── components/
    ├── Home.tsx
    ├── Maker.tsx
    └── Breaker.tsx
```

Exemplo de componente tipado:

```tsx
function Saudacao(): JSX.Element {
    return <h1>Bem-vindo ao Guess Game!</h1>;
}
```

O tipo `JSX.Element` indica que a função retorna um elemento JSX.

### 3.3. Diferenças entre HTML e JSX

| HTML | JSX |
|---|---|
| `class` | `className` |
| `for` | `htmlFor` |
| `onclick` | `onClick` |
| `onchange` | `onChange` |
| Elementos vazios seguem as regras do HTML | Elementos vazios devem ser fechados, como `<input />` |
| Expressões JavaScript não são inseridas diretamente no texto | Expressões JavaScript são inseridas com `{}` |

Exemplo:

```tsx
function Botao() {
    function iniciarJogo() {
        console.log("Jogo iniciado");
    }

    return (
        <button onClick={iniciarJogo}>
            Jogar
        </button>
    );
}
```

O evento `onClick` recebe uma referência para a função. A função é executada quando o usuário clica no botão.

---

## 4. Componentes React

Os componentes são a principal unidade de organização de uma aplicação React.

Um componente funcional é uma função JavaScript ou TypeScript que retorna elementos React.

### 4.1. Criando um componente

```tsx
function Saudacao(): JSX.Element {
    return (
        <h1>Bem-vindo ao Guess Game!</h1>
    );
}

export default Saudacao;
```

Explicação:

- `function Saudacao()` declara o componente.
- `return` define a estrutura visual.
- `<h1>` é um elemento JSX.
- `export default` permite importar o componente em outro arquivo.

### 4.2. Utilizando um componente

```tsx
import Saudacao from "./Saudacao";

function App(): JSX.Element {
    return (
        <main>
            <Saudacao />
        </main>
    );
}

export default App;
```

O componente `App` utiliza `Saudacao` como parte da interface.

### 4.3. Componentes funcionais no Guess Game

O projeto utiliza componentes funcionais.

Por exemplo, em `Home.tsx`:

```tsx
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
```

O código real importa `React` e `Link` de `react-router-dom`.

O tipo `React.FC` indica que `Home` é um componente funcional React.

O componente apresenta dois links para acessar as funcionalidades de criação e participação em partidas.

### 4.4. Organização dos componentes

O projeto utiliza a seguinte organização:

```text
frontend/
└── src/
    ├── App.tsx
    └── components/
        ├── Home.tsx
        ├── Maker.tsx
        └── Breaker.tsx
```

Essa estrutura separa o componente principal das telas específicas.

Não existem componentes personalizados de botão, formulário ou mensagem nessa estrutura atual. Os elementos HTML são utilizados diretamente nos componentes.

---

## 5. Props: comunicação entre componentes

Props são propriedades utilizadas para transmitir informações de um componente pai para um componente filho.

Exemplo didático:

```tsx
interface JogadorProps {
    nome: string;
}

function JogadorInfo({ nome }: JogadorProps) {
    return <h2>Jogador: {nome}</h2>;
}
```

Utilização:

```tsx
function App() {
    return (
        <main>
            <JogadorInfo nome="Jogador 1" />
            <JogadorInfo nome="Jogador 2" />
        </main>
    );
}
```

O mesmo componente recebe valores diferentes.

### 5.1. Props no Guess Game

Os componentes principais do Guess Game não recebem props personalizadas.

Por exemplo:

```tsx
<Route path="/maker" element={<Maker />} />
<Route path="/breaker" element={<Breaker />} />
<Route path="/" element={<Home />} />
```

Os componentes são instanciados sem propriedades personalizadas.

Isso significa que, na implementação atual, `Maker` e `Breaker` gerenciam seus próprios dados por meio de estados internos e não recebem o identificador da partida ou a senha por props.

Os exemplos com interfaces e props desta seção são didáticos e não representam interfaces existentes no projeto.

---

## 6. State: gerenciamento de estados

O estado representa informações que podem mudar durante a execução de um componente.

Quando um estado é atualizado, o React agenda uma nova renderização para apresentar os valores atualizados.

No Guess Game, os estados são utilizados para armazenar os dados digitados pelo usuário e os resultados das requisições ao backend.

### 6.1. useState

`useState` é um Hook do React utilizado para criar e atualizar estados.

Exemplo:

```tsx
import { useState } from "react";

function Contador() {
    const [contador, setContador] = useState(0);

    return (
        <section>
            <p>Contador: {contador}</p>

            <button onClick={() => setContador(contador + 1)}>
                Incrementar
            </button>
        </section>
    );
}
```

Explicação:

- `useState(0)` inicializa o estado com zero.
- `contador` representa o valor atual.
- `setContador` é a função que solicita a atualização.
- O React renderiza novamente o componente quando o estado muda.

### 6.2. Estados no Maker.tsx

O componente `Maker` utiliza dois estados:

```tsx
const [password, setPassword] = useState<string>('');
const [gameId, setGameId] = useState<string>('');
```

| Estado | Finalidade |
|---|---|
| `password` | Armazena a senha digitada pelo usuário |
| `gameId` | Armazena o identificador devolvido pelo backend |

O tipo `string` indica que ambos armazenam textos.

Quando o usuário digita uma senha, o estado é atualizado. Quando a requisição de criação retorna o identificador, `gameId` recebe esse valor.

### 6.3. Estados no Breaker.tsx

O componente `Breaker` utiliza quatro estados:

```tsx
const [gameId, setGameId] = useState<string>('');
const [guess, setGuess] = useState<string>('');
const [result, setResult] = useState<string>('');
const [error, setError] = useState<string>('');
```

| Estado | Finalidade |
|---|---|
| `gameId` | Armazena o identificador da partida |
| `guess` | Armazena o palpite digitado |
| `result` | Armazena o resultado recebido |
| `error` | Armazena a mensagem de erro apresentada |

Esses estados permitem que o componente controle os campos do formulário e apresente os resultados das operações.

### 6.4. Atualização baseada no estado anterior

Quando uma atualização depende do valor anterior, é possível utilizar uma função:

```tsx
setTentativas((atual) => atual - 1);
```

Essa forma permite calcular o novo valor a partir do estado anterior.

### 6.5. Atualização de arrays e objetos

Os estados que armazenam arrays e objetos devem ser atualizados de forma imutável.

Exemplo didático:

```tsx
const [tentativas, setTentativas] = useState<number[]>([]);

function adicionarTentativa(valor: number): void {
    setTentativas((atuais) => [
        ...atuais,
        valor
    ]);
}
```

O operador spread cria um novo array, preservando os elementos anteriores.

---

## 7. Eventos no React

Eventos permitem que a aplicação responda às ações do usuário.

Exemplos:

- Clique em botões.
- Digitação em campos.
- Envio de formulários.
- Alterações de valores.

No React, os eventos são associados diretamente aos elementos JSX.

### 7.1. onClick

```tsx
function BotaoJogar() {
    function iniciarJogo(): void {
        console.log("Iniciando jogo");
    }

    return (
        <button onClick={iniciarJogo}>
            Jogar
        </button>
    );
}
```

### 7.2. onChange

O evento `onChange` permite capturar alterações em campos de entrada.

Exemplo simplificado:

```tsx
<input
    type="text"
    value={nome}
    onChange={(event) => setNome(event.target.value)}
/>
```

No Guess Game, os componentes utilizam funções específicas para atualizar os estados.

Em `Maker.tsx`:

```tsx
const handlePasswordChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setPassword(event.target.value);
};
```

No JSX:

```tsx
<input
    name="passcode"
    type="text"
    value={password}
    onChange={handlePasswordChange}
/>
```

O valor do campo é controlado pelo estado `password`.

Em `Breaker.tsx`, existem duas funções semelhantes:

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

Uma atualiza o identificador da partida e a outra atualiza o palpite.

### 7.3. onSubmit

O evento `onSubmit` permite tratar o envio de formulários.

Exemplo:

```tsx
function Formulario() {
    function enviar(
        event: React.FormEvent<HTMLFormElement>
    ): void {
        event.preventDefault();

        console.log("Formulário enviado");
    }

    return (
        <form onSubmit={enviar}>
            <input type="text" />

            <button type="submit">
                Enviar
            </button>
        </form>
    );
}
```

O método `preventDefault()` impede o comportamento padrão do navegador, permitindo que o React controle a operação.

No Guess Game, tanto `Maker` quanto `Breaker` utilizam `onSubmit`.

### 7.4. Tipos de eventos utilizados no projeto

| Tipo | Finalidade |
|---|---|
| `ChangeEvent<HTMLInputElement>` | Capturar alterações em campos de entrada |
| `FormEvent<HTMLFormElement>` | Tratar o envio de formulários |

Esses tipos são importados do React nos componentes `Maker.tsx` e `Breaker.tsx`.

---

## 8. Renderização condicional

A renderização condicional permite apresentar elementos diferentes conforme uma condição.

O React permite utilizar operadores JavaScript, como o operador ternário e `&&`.

### 8.1. Utilizando &&

```tsx
function Mensagem({ texto }: { texto: string }) {
    return (
        <div>
            {texto && <p>{texto}</p>}
        </div>
    );
}
```

O parágrafo somente será apresentado quando `texto` possuir conteúdo.

### 8.2. Renderização condicional no Maker

O componente `Maker` apresenta o identificador da partida somente quando o estado `gameId` possui conteúdo:

```tsx
{gameId && <p>Game ID: {gameId}</p>}
```

Quando a API retorna um identificador e o estado é atualizado, o React apresenta o parágrafo.

### 8.3. Renderização condicional no Breaker

O componente `Breaker` utiliza duas condições:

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

A primeira apresenta uma mensagem de erro quando `error` possui conteúdo.

A segunda apresenta o resultado quando `result` possui conteúdo.

O operador ternário define a classe CSS utilizada para resultados que começam com `Result: Incorrect`.

---

## 9. Hooks do React

Hooks são funções especiais que permitem utilizar recursos do React dentro de componentes funcionais.

Alguns Hooks disponíveis na biblioteca:

| Hook | Finalidade |
|---|---|
| `useState` | Gerenciar estados |
| `useEffect` | Sincronizar componentes com sistemas externos |
| `useContext` | Consumir informações compartilhadas por contexto |
| `useRef` | Manter referências entre renderizações |
| `useMemo` | Memorizar resultados de cálculos |
| `useCallback` | Memorizar referências de funções |
| `useReducer` | Gerenciar estados com lógica de atualização estruturada |

### 9.1. Hooks efetivamente utilizados no Guess Game

Nos componentes principais do projeto, o Hook utilizado é `useState`.

Ele aparece em:

- `Maker.tsx`: dois estados.
- `Breaker.tsx`: quatro estados.

Não há utilização de `useEffect`, `useContext`, `useRef`, `useMemo`, `useCallback` ou `useReducer` nesses componentes.

Isso não significa que esses Hooks não sejam recursos do React. Significa apenas que não fazem parte da implementação atual dos componentes analisados.

### 9.2. Regras dos Hooks

Os Hooks devem seguir algumas regras:

1. Devem ser chamados no nível superior de componentes funcionais ou de Hooks personalizados.
2. Não devem ser chamados dentro de condicionais.
3. Não devem ser chamados dentro de loops.
4. Não devem ser chamados dentro de funções comuns.

Exemplo correto:

```tsx
function Jogo() {
    const [tentativas, setTentativas] = useState(5);

    return <p>{tentativas}</p>;
}
```

Exemplo incorreto:

```tsx
function Jogo({ iniciado }: { iniciado: boolean }) {
    if (iniciado) {
        const [tentativas, setTentativas] = useState(5);
    }

    return <p>Jogo</p>;
}
```

A segunda implementação viola as regras dos Hooks.

### 9.3. Outros Hooks: exemplos didáticos

Os exemplos abaixo apresentam recursos disponíveis no React, mas não devem ser interpretados como código existente no Guess Game.

**useEffect**

Permite sincronizar o componente com sistemas externos.

```tsx
import { useEffect, useState } from "react";

function Relogio() {
    const [hora, setHora] = useState(new Date());

    useEffect(() => {
        const intervalo = setInterval(() => {
            setHora(new Date());
        }, 1000);

        return () => clearInterval(intervalo);
    }, []);

    return <p>{hora.toLocaleTimeString()}</p>;
}
```

**useContext**

Permite compartilhar informações entre componentes sem passar propriedades manualmente por todos os níveis intermediários.

```tsx
import { createContext, useContext } from "react";

const JogadorContext = createContext<string>("");

function ExibirJogador() {
    const jogador = useContext(JogadorContext);

    return <p>{jogador}</p>;
}
```

Para fornecer um valor personalizado, o contexto deve ser disponibilizado por um Provider em um componente superior.

**useRef**

Mantém uma referência entre renderizações sem provocar uma nova renderização quando seu valor é alterado.

```tsx
import { useRef } from "react";

function CampoSenha() {
    const campoRef = useRef<HTMLInputElement>(null);

    function focarCampo(): void {
        campoRef.current?.focus();
    }

    return (
        <section>
            <input ref={campoRef} type="password" />

            <button onClick={focarCampo}>
                Focar campo
            </button>
        </section>
    );
}
```

**useMemo**

Memoriza o resultado de um cálculo enquanto suas dependências não mudarem.

```tsx
import { useMemo } from "react";

function Pontuacao() {
    const tentativas = [10, 20, 30];

    const total = useMemo(() => {
        return tentativas.reduce(
            (soma, valor) => soma + valor,
            0
        );
    }, [tentativas]);

    return <p>Total: {total}</p>;
}
```

**useCallback**

Memoriza a referência de uma função entre renderizações enquanto suas dependências não mudarem.

```tsx
import { useCallback, useState } from "react";

function Contador() {
    const [valor, setValor] = useState(0);

    const incrementar = useCallback(() => {
        setValor((atual) => atual + 1);
    }, []);

    return (
        <button onClick={incrementar}>
            Valor: {valor}
        </button>
    );
}
```

**useReducer**

É uma alternativa ao `useState`, útil quando o estado possui várias transições ou regras de atualização.

```tsx
import { useReducer } from "react";

type Estado = {
    tentativas: number;
};

type Acao =
    | { type: "utilizar" }
    | { type: "reiniciar" };

function reducer(estado: Estado, acao: Acao): Estado {
    switch (acao.type) {
        case "utilizar":
            return {
                tentativas: Math.max(0, estado.tentativas - 1)
            };

        case "reiniciar":
            return { tentativas: 5 };

        default:
            return estado;
    }
}

function Jogo() {
    const [estado, dispatch] = useReducer(
        reducer,
        { tentativas: 5 }
    );

    return (
        <section>
            <p>Tentativas: {estado.tentativas}</p>

            <button onClick={() => dispatch({ type: "utilizar" })}>
                Utilizar
            </button>

            <button onClick={() => dispatch({ type: "reiniciar" })}>
                Reiniciar
            </button>
        </section>
    );
}
```

---

## 10. Formulários controlados

Um componente controlado é um campo de formulário cujo valor é gerenciado pelo estado React.

No Guess Game, os campos de senha, identificador e palpite são controlados dessa forma.

Exemplo:

```tsx
const [senha, setSenha] = useState<string>('');

<input
    type="text"
    value={senha}
    onChange={handlePasswordChange}
/>
```

O estado é a fonte do valor apresentado no campo.

### 10.1. Formulário do Maker

O componente `Maker.tsx` apresenta:

- Um campo de senha.
- Um botão para criar a partida.
- Uma área condicional para apresentar o identificador gerado.

Seu formulário utiliza:

```tsx
<form onSubmit={handleSubmit}>
    <label>
        Password:
        <input
            name="passcode"
            type="text"
            value={password}
            onChange={handlePasswordChange}
        />
    </label>

    <button type="submit">Create Game</button>
</form>
```

O envio do formulário executa `handleSubmit`, que realiza a chamada à API Flask.

### 10.2. Formulário do Breaker

O componente `Breaker.tsx` apresenta dois campos:

- `Game ID`: identificador da partida.
- `Your Guess`: palpite do jogador.

Trecho real:

```tsx
<form onSubmit={handleSubmit}>
    <label>
        Game ID:
        <input
            type="text"
            value={gameId}
            onChange={handleGameIdChange}
        />
    </label>

    <label>
        Your Guess:
        <input
            type="text"
            value={guess}
            onChange={handleGuessChange}
        />
    </label>

    <button type="submit">Submit Guess</button>
</form>
```

Cada campo possui um estado e uma função de atualização próprios.

---

## 11. Comunicação com APIs

O React é responsável pela interface, mas pode se comunicar com outros sistemas por meio de requisições HTTP.

No Guess Game, o frontend realiza chamadas ao backend Flask utilizando a Fetch API.

### 11.1. Fluxo de comunicação

```mermaid
sequenceDiagram
    actor Jogador
    participant React as Frontend React
    participant NGINX
    participant Flask as Backend Flask
    participant DB as Banco de dados

    Jogador->>React: Interage com a interface
    React->>NGINX: Requisição HTTP
    NGINX->>Flask: Encaminha para backend:5000
    Flask->>DB: Consulta ou grava dados
    DB-->>Flask: Resultado
    Flask-->>NGINX: Resposta HTTP
    NGINX-->>React: Resposta HTTP
    React-->>Jogador: Atualiza a interface
```

O NGINX recebe as chamadas feitas pelo navegador e encaminha as rotas da API para o backend.

### 11.2. Fetch API

`fetch` é uma API JavaScript utilizada para realizar requisições HTTP.

Exemplo didático:

```tsx
const response = await fetch("/create", {
    method: "POST",
    headers: {
        "Content-Type": "application/json"
    },
    body: JSON.stringify({
        password: senha
    })
});

const data = await response.json();
```

O método `POST` envia informações ao servidor. O cabeçalho informa que o corpo da requisição está no formato JSON.

`JSON.stringify` converte o objeto JavaScript em texto JSON.

`response.json()` interpreta o corpo da resposta como JSON.

### 11.3. Criando uma partida: Maker.tsx

A função `handleSubmit` do componente Maker realiza uma requisição para criar uma partida.

Trecho real:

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

Explicação:

1. `preventDefault()` impede a submissão tradicional do navegador.
2. `AbortController` permite cancelar a requisição.
3. `setTimeout` configura um limite de cinco segundos.
4. `process.env.REACT_APP_BACKEND_URL` obtém o endereço configurado para o backend durante o build.
5. `fetch` envia uma requisição `POST` para `/create`.
6. `JSON.stringify` converte a senha em JSON.
7. `response.json()` interpreta a resposta.
8. `setGameId` armazena o identificador retornado.

O `AbortController` é utilizado para evitar que a requisição fique aguardando indefinidamente.

**Limitação da implementação atual:** o código não verifica `response.ok` antes de interpretar o corpo JSON. Além disso, o `clearTimeout` está depois do `await fetch`; se a requisição falhar antes dessa linha, o temporizador não será limpo nesse fluxo.

### 11.4. Enviando um palpite: Breaker.tsx

O componente Breaker realiza uma chamada para o endpoint `/guess/`, incluindo o identificador da partida na URL.

Trecho real:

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

Explicação:

1. O formulário impede o envio tradicional.
2. O componente obtém a URL configurada para o backend.
3. A requisição é enviada para `/guess/${gameId}`.
4. O corpo JSON contém o palpite.
5. Se a resposta tiver status 404, é lançado um erro.
6. A resposta é interpretada como JSON.
7. O estado `result` recebe o resultado.
8. O estado `error` é limpo quando a operação é concluída.

**Limitação da implementação atual:** qualquer erro capturado, inclusive problemas de rede, recebe a mensagem `Game not found`. Portanto, a mensagem exibida pode não representar a causa real da falha.

### 11.5. Variável REACT_APP_BACKEND_URL

Os componentes Maker e Breaker utilizam:

```tsx
process.env.REACT_APP_BACKEND_URL
```

Essa variável é disponibilizada pelo processo de build do frontend, conforme a configuração do Dockerfile.

No projeto, o Docker Compose configura o argumento de build do frontend como uma string vazia. Nesse cenário, o navegador utiliza chamadas relativas, que são recebidas pelo NGINX.

O NGINX encaminha `/create` e `/guess/` ao serviço `backend`, na porta interna 5000.

É importante lembrar que variáveis `REACT_APP_*` do Create React App são incorporadas ao JavaScript durante o build. Não são variáveis lidas dinamicamente pelo container NGINX a cada requisição.

---

## 12. Rotas e navegação com React Router

**O Guess Game utiliza efetivamente React Router DOM para controlar a navegação entre as telas.**

Essa informação é confirmada pelo código de `App.tsx` e pela dependência `react-router-dom` declarada em `package.json`.

A aplicação utiliza:

- `BrowserRouter`
- `Routes`
- `Route`
- `Link`

O React Router permite mudar a tela apresentada de acordo com a URL, sem realizar uma recarga completa do documento HTML a cada navegação interna.

### 12.1. BrowserRouter

`BrowserRouter` é o componente que fornece o contexto de navegação baseado na URL do navegador.

No projeto, ele é importado com um alias:

```tsx
import {
    BrowserRouter as Router,
    Route,
    Link,
    Routes
} from 'react-router-dom';
```

O alias `Router` permite utilizar o nome `Router` no JSX, mas o componente utilizado continua sendo `BrowserRouter`.

### 12.2. Routes

`Routes` agrupa as rotas disponíveis e permite que o React Router selecione a rota correspondente à URL atual.

### 12.3. Route

`Route` associa um caminho a um componente.

Exemplo real de `App.tsx`:

```tsx
<Routes>
    <Route path="/maker" element={<Maker />} />
    <Route path="/breaker" element={<Breaker />} />
    <Route path="/" element={<Home />} />
</Routes>
```

As rotas implementadas são:

| URL | Componente apresentado | Finalidade |
|---|---|---|
| `/` | `Home` | Tela inicial |
| `/maker` | `Maker` | Criação de partida |
| `/breaker` | `Breaker` | Participação em partida |

### 12.4. Link

`Link` é utilizado para navegar entre rotas sem recarregar toda a página.

No menu de navegação de `App.tsx`:

```tsx
<nav>
    <ul>
        <li>
            <Link to="/">Home</Link>
        </li>
        <li>
            <Link to="/maker">Maker</Link>
        </li>
        <li>
            <Link to="/breaker">Breaker</Link>
        </li>
    </ul>
</nav>
```

O componente `Home.tsx` também utiliza `Link` para apresentar atalhos:

```tsx
<Link to="/maker">Create a Game</Link>

<br />

<Link to="/breaker">Join a Game</Link>
```

Assim, a navegação está presente tanto no menu principal quanto na tela inicial.

### 12.5. Código real do componente App

O componente `App.tsx` reúne a navegação e os componentes principais:

```tsx
import React from 'react';
import './App.css';

import {
    BrowserRouter as Router,
    Route,
    Link,
    Routes
} from 'react-router-dom';

import Maker from './components/Maker';
import Breaker from './components/Breaker';
import Home from './components/Home';

function App(): JSX.Element {
    return (
        <Router>
            <div>
                <nav>
                    <ul>
                        <li>
                            <Link to="/">Home</Link>
                        </li>
                        <li>
                            <Link to="/maker">Maker</Link>
                        </li>
                        <li>
                            <Link to="/breaker">Breaker</Link>
                        </li>
                    </ul>
                </nav>

                <Routes>
                    <Route path="/maker" element={<Maker />} />
                    <Route path="/breaker" element={<Breaker />} />
                    <Route path="/" element={<Home />} />
                </Routes>
            </div>
        </Router>
    );
}

export default App;
```

O componente:

1. Importa os componentes da aplicação.
2. Importa os recursos de navegação do React Router.
3. Cria o contexto de navegação com `Router`.
4. Apresenta um menu compartilhado.
5. Define as três rotas.
6. Exporta `App` para ser utilizado pelo ponto de entrada `index.js`.

**Observação:** não existe uma rota personalizada para páginas não encontradas. Portanto, o projeto não implementa uma tela própria de erro 404 do frontend.

### 12.6. React Router e NGINX

O React Router controla a navegação no frontend, mas o servidor também precisa permitir o carregamento direto de URLs internas.

O NGINX do projeto utiliza:

```nginx
location / {
    try_files $uri $uri/ /index.html;
}
```

Essa configuração faz com que caminhos que não correspondam a arquivos estáticos sejam direcionados para `index.html`.

Assim, ao acessar diretamente `/maker` ou `/breaker`, o navegador recebe a aplicação React, e o React Router identifica a rota correspondente.

É importante diferenciar:

- **Rotas React Router:** `/`, `/maker` e `/breaker`.
- **Endpoints Flask:** `/create`, `/guess/<game_id>` e `/health`.

As primeiras controlam a navegação da interface. Os segundos executam operações no backend.

---

## 13. Inicialização da aplicação: index.js

O arquivo `frontend/src/index.js` é o ponto de entrada da aplicação React.

Trecho real:

```javascript
import React from 'react';
import ReactDOM from 'react-dom/client';
import './index.css';
import App from './App';
import reportWebVitals from './reportWebVitals';

const root = ReactDOM.createRoot(document.getElementById('root'));

root.render(
    <React.StrictMode>
        <App />
    </React.StrictMode>
);

reportWebVitals();
```

### 13.1. Importações

```javascript
import React from 'react';
import ReactDOM from 'react-dom/client';
```

Importam o React e a API do React DOM para criar a raiz da aplicação.

```javascript
import './index.css';
```

Carrega os estilos globais.

```javascript
import App from './App';
```

Importa o componente principal.

```javascript
import reportWebVitals from './reportWebVitals';
```

Importa a função associada às métricas de desempenho.

### 13.2. createRoot

```javascript
const root = ReactDOM.createRoot(
    document.getElementById('root')
);
```

Localiza o elemento `root` no documento HTML e cria a raiz React.

Esse elemento está definido em `frontend/public/index.html`.

### 13.3. React.StrictMode

```jsx
root.render(
    <React.StrictMode>
        <App />
    </React.StrictMode>
);
```

`StrictMode` habilita verificações adicionais durante o desenvolvimento para ajudar a identificar práticas potencialmente problemáticas.

Não é um componente visual da aplicação.

### 13.4. reportWebVitals

```javascript
reportWebVitals();
```

A função é chamada sem callback. Portanto, o projeto não configura nesse ponto um mecanismo personalizado para receber ou enviar métricas de desempenho.

**Importante:** `index.js` e `reportWebVitals.js` são arquivos JavaScript, não TypeScript.

---

## 14. CSS no React

O React permite importar arquivos CSS diretamente nos módulos JavaScript e TypeScript.

No Guess Game, são utilizados:

```text
frontend/src/
├── App.css
└── index.css
```

Em `App.tsx`:

```tsx
import './App.css';
```

Em `index.js`:

```javascript
import './index.css';
```

O `index.css` é carregado durante a inicialização. O `App.css` é importado pelo componente principal.

No JSX, as classes CSS são associadas por meio de `className`.

Exemplo real de `Breaker.tsx`:

```tsx
{error && <p className="error">{error}</p>}
```

Outro exemplo:

```tsx
<p className={
    result.startsWith('Result: Incorrect')
        ? 'incorrect'
        : ''
}>
    {result}
</p>
```

Essas classes permitem aplicar estilos diferentes para mensagens de erro e resultados incorretos.

---

## 15. Testes no React

O frontend utiliza ferramentas para executar testes automatizados.

As dependências e arquivos de configuração indicam o uso de Jest, React Testing Library e Cypress.

### 15.1. Jest e React Testing Library

O projeto possui:

```text
frontend/src/
├── App.test.tsx
├── components/
│   └── Breaker.test.tsx
└── setupTests.ts
```

O Jest executa os testes, enquanto a React Testing Library permite renderizar componentes e verificar seu comportamento por meio da interface.

O `App.test.tsx` verifica os links de navegação Home, Maker e Breaker.

O `Breaker.test.tsx` possui testes relacionados à renderização do componente, resposta correta e tratamento de resposta 404.

### 15.2. setupTests.ts

O projeto configura o ambiente de testes em `setupTests.ts`.

Entre as configurações reais estão:

- Importação de `@testing-library/jest-dom`.
- Habilitação do `jest-fetch-mock`.
- Substituição global de `fetch` pelo mock.
- Preparação dos mocks antes dos testes.

Isso permite testar componentes que realizam chamadas HTTP sem depender necessariamente de um backend real.

### 15.3. Cypress

O Cypress é utilizado para testes de ponta a ponta (*End-to-End — E2E*).

O projeto possui:

```text
frontend/cypress/
└── e2e/
    └── fulltest.cy.ts
```

O teste realiza um fluxo que envolve:

1. Abertura da página inicial.
2. Criação de uma partida.
3. Captura do identificador gerado.
4. Navegação para Breaker.
5. Envio de um palpite correto.
6. Envio de um palpite com tamanho inadequado.
7. Verificação dos resultados apresentados.

Diferentemente dos testes unitários, o teste E2E verifica o funcionamento de diferentes partes da aplicação em conjunto.

---

## 16. React e Docker no Guess Game

O frontend é empacotado utilizando Docker.

O Dockerfile utiliza duas etapas:

1. Node.js para instalar as dependências e construir o frontend.
2. NGINX para servir os arquivos estáticos gerados.

### 16.1. Etapa Node.js

Trecho real da estrutura do Dockerfile:

```dockerfile
FROM node:18.17.0-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json ./

RUN npm ci

COPY . .

ARG REACT_APP_BACKEND_URL=""

ENV REACT_APP_BACKEND_URL=${REACT_APP_BACKEND_URL}

RUN npm run build
```

Explicação:

- `FROM`: define a imagem Node.js.
- `WORKDIR`: define o diretório de trabalho.
- `COPY`: copia os arquivos necessários.
- `npm ci`: instala as dependências registradas no lockfile.
- `ARG`: declara um argumento de build.
- `ENV`: disponibiliza a variável durante o build.
- `npm run build`: gera os arquivos estáticos da aplicação.

### 16.2. Etapa NGINX

```dockerfile
FROM nginx:1.28-alpine

RUN rm -rf /usr/share/nginx/html/*

COPY --from=builder /app/build /usr/share/nginx/html

COPY default.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

O NGINX disponibiliza os arquivos HTML, CSS e JavaScript produzidos pelo build.

Ele não executa diretamente os componentes React ou o código TypeScript. A execução dos componentes ocorre no navegador do usuário.

### 16.3. Fluxo completo

```mermaid
flowchart TD
    A["Código React e TypeScript"]
    B["Docker: Node.js"]
    C["Instalação das dependências"]
    D["npm run build"]
    E["Arquivos estáticos"]
    F["Docker: NGINX"]
    G["Navegador"]
    H["React Router e componentes"]
    I["Requisições HTTP"]
    J["Backend Flask"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
```

---

## 17. Principais conceitos do React

| Conceito | Finalidade | Utilizado nos componentes do projeto? |
|---|---|---|
| Componentes funcionais | Organizar a interface | Sim |
| JSX e TSX | Descrever a interface | Sim |
| Props | Transmitir dados entre componentes | Não há props personalizadas nos componentes principais |
| State | Armazenar informações que mudam | Sim |
| `useState` | Criar e atualizar estados | Sim |
| `useEffect` | Sincronizar com sistemas externos | Não |
| `useContext` | Compartilhar dados por contexto | Não |
| `useRef` | Manter referências | Não |
| `useMemo` | Memorizar cálculos | Não |
| `useCallback` | Memorizar funções | Não |
| `useReducer` | Organizar atualizações de estado | Não |
| Eventos | Responder às ações do usuário | Sim |
| Renderização condicional | Exibir conteúdo conforme condições | Sim |
| React Router | Controlar navegação | Sim |
| Fetch API | Realizar chamadas HTTP | Sim |
| React DOM | Integrar React ao navegador | Sim |

A tabela diferencia os recursos existentes no React daqueles que estão efetivamente presentes na implementação atual do Guess Game.

---

## 18. Boas práticas no desenvolvimento React

### 18.1. Criar componentes com responsabilidades claras

Cada componente deve possuir uma responsabilidade bem definida.

No Guess Game, a separação entre Home, Maker e Breaker permite organizar as diferentes telas.

### 18.2. Evitar alterar estados diretamente

Evite modificar diretamente arrays e objetos armazenados em estados.

Prefira criar novas estruturas e utilizar as funções de atualização do React.

### 18.3. Utilizar nomes descritivos

Prefira nomes que representem a finalidade de funções, estados e componentes.

Exemplos do projeto:

- `handlePasswordChange`
- `handleGameIdChange`
- `handleGuessChange`
- `handleSubmit`

### 18.4. Tratar erros de requisições

Operações assíncronas devem tratar falhas de rede, respostas HTTP inválidas e erros de interpretação dos dados.

No Guess Game, esse tratamento existe, mas pode ser aprimorado para distinguir melhor os tipos de falha.

### 18.5. Não confiar somente na validação do frontend

As regras de negócio e a validação das entradas também devem ser realizadas no backend.

### 18.6. Utilizar Hooks quando necessário

Não é necessário utilizar todos os Hooks disponíveis.

O `useState` atende às necessidades atuais de gerenciamento de estado dos componentes Maker e Breaker.

### 18.7. Manter a navegação organizada

As rotas devem estar centralizadas e associadas aos componentes responsáveis por cada tela.

O Guess Game já realiza essa organização em `App.tsx`.

### 18.8. Testar os comportamentos

Os testes devem verificar os comportamentos importantes da interface, incluindo navegação, formulários, respostas da API e tratamento de erros.

---

## 19. Comandos úteis para trabalhar com React

Os comandos abaixo utilizam os scripts definidos no `frontend/package.json`.

### Instalar dependências

```bash
npm ci
```

### Iniciar o servidor de desenvolvimento

```bash
npm start
```

### Executar testes

```bash
npm test
```

### Gerar build

```bash
npm run build
```

### Consultar dependências instaladas

```bash
npm list --depth=0
```

### Consultar versões

```bash
node --version
npm --version
```

---

## 20. Referências oficiais

- [React — Documentação oficial](https://react.dev/)
- [React — Quick Start](https://react.dev/learn)
- [React — Componentes](https://react.dev/learn/your-first-component)
- [React — Adicionando interatividade](https://react.dev/learn/adding-interactivity)
- [React — Gerenciando estados](https://react.dev/learn/managing-state)
- [React — Referência de Hooks](https://react.dev/reference/react)
- [React Router — Documentação oficial](https://reactrouter.com/)
- [React Router — BrowserRouter](https://reactrouter.com/en/main/router-components/browser-router)
- [React Router — Route](https://reactrouter.com/en/main/route/route)
- [React Router — Link](https://reactrouter.com/en/main/components/link)
- [React Testing Library](https://testing-library.com/docs/react-testing-library/intro/)
- [Jest](https://jestjs.io/docs/getting-started)
- [Cypress](https://docs.cypress.io/)

---

## 21. Conclusão

O React é responsável por construir e organizar a interface de usuário do Guess Game.

A aplicação utiliza componentes funcionais, estados, eventos, formulários controlados e chamadas HTTP para permitir a interação com o backend Flask.

A navegação é implementada com React Router DOM, utilizando `BrowserRouter`, `Routes`, `Route` e `Link`.

Os principais arquivos envolvidos são:

1. `index.js`: inicializa o React e conecta a aplicação ao documento HTML.
2. `App.tsx`: organiza os componentes e configura as rotas.
3. `Home.tsx`: apresenta os atalhos de navegação.
4. `Maker.tsx`: permite criar partidas.
5. `Breaker.tsx`: permite enviar palpites.

O projeto utiliza `useState` para gerenciar os dados dos formulários e os resultados das requisições. Outros Hooks, como `useEffect`, `useContext` e `useReducer`, são recursos disponíveis no React, mas não estão presentes nos componentes principais analisados.

A combinação de React, TypeScript, React Router, Fetch API, CSS, Docker e NGINX permite disponibilizar uma interface web organizada, navegável e integrada ao backend.