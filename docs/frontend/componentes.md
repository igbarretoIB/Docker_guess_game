# Componentes do Frontend — React

## 1. O que são componentes React?

Componentes são unidades independentes que permitem dividir uma interface em partes menores e organizadas.

Em React, um componente normalmente é uma função JavaScript ou TypeScript que retorna elementos JSX. Esses elementos descrevem o que deve ser apresentado na interface.

Uma aplicação pode ser organizada em componentes responsáveis por diferentes funcionalidades, como:

- Navegação.
- Formulários.
- Telas.
- Campos de entrada.
- Botões.
- Apresentação de resultados.

No Guess Game, os componentes principais são `Home`, `Maker` e `Breaker`. Cada um representa uma página com uma responsabilidade específica:

| Componente | Responsabilidade |
|---|---|
| `Home` | Apresentar a tela inicial e os atalhos de navegação |
| `Maker` | Permitir a criação de uma nova partida |
| `Breaker` | Permitir que o usuário participe de uma partida existente e envie palpites |

Os componentes são utilizados pelo componente principal `App.tsx`, que controla a navegação entre essas páginas.

## 2. Organização dos componentes no projeto

Os componentes estão localizados em `frontend/src/components/`.

```text
frontend/
└── src/
    ├── components/
    │   ├── Home.tsx
    │   ├── Maker.tsx
    │   ├── Breaker.tsx
    │   └── Breaker.test.tsx
    │
    ├── App.tsx
    ├── App.css
    ├── index.css
    └── index.js
```

### 2.1. Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
|---|---|
| `index.js` | Inicializar e renderizar a aplicação React |
| `App.tsx` | Organizar a navegação e apresentar o componente correspondente à rota |
| `Home.tsx` | Apresentar a página inicial |
| `Maker.tsx` | Implementar o formulário de criação de partidas |
| `Breaker.tsx` | Implementar o formulário de envio de palpites |
| `Breaker.test.tsx` | Testar o comportamento do componente Breaker |
| `App.css` | Definir estilos da aplicação |
| `index.css` | Definir estilos globais |

## 3. Hierarquia e relacionamento entre componentes

O fluxo de renderização começa no arquivo `index.js`, que monta o componente `App`.

O `App` utiliza o React Router para identificar a rota acessada e renderizar a página correspondente.

```mermaid
flowchart TD
    A["index.js"] --> B["App.tsx"]
    B --> C["BrowserRouter"]
    C --> D["Routes"]
    D --> E["/"]
    D --> F["/maker"]
    D --> G["/breaker"]
    E --> H["Home.tsx"]
    F --> I["Maker.tsx"]
    G --> J["Breaker.tsx"]
```

As rotas implementadas são:

| URL | Componente renderizado | Funcionalidade |
|---|---|---|
| `/` | `Home` | Tela inicial |
| `/maker` | `Maker` | Criação de partida |
| `/breaker` | `Breaker` | Participação em partida |

O componente `App` também apresenta um menu de navegação compartilhado entre as páginas.

**Importante:** `Home`, `Maker` e `Breaker` não são renderizados simultaneamente. O React Router apresenta o componente correspondente à rota atual.

## 4. Componente Home

Arquivo: `frontend/src/components/Home.tsx`

O componente `Home` representa a página inicial do Guess Game.

Sua função é apresentar uma mensagem de boas-vindas e disponibilizar links para as duas funcionalidades principais: criar uma partida ou participar de uma partida existente.

### 4.1. Código-fonte

```tsx
import React from 'react';
import { Link } from 'react-router-dom';

/** Página inicial com atalhos para criar ou participar de uma partida. */
const Home: React.FC = () => {
    return (
        <div>
            <h1>Welcome to the Guess Word Game</h1>

            {/* Navegação interna: não recarrega o documento HTML. */}
            <Link to="/maker">Create a Game</Link>
            <br />

            {/* Abre a tela em que o jogador informa game_id e palpite. */}
            <Link to="/breaker">Join a Game</Link>
        </div>
    );
};

export default Home;
```

### 4.2. Importações

```tsx
import React from 'react';
import { Link } from 'react-router-dom';
```

- `React`: disponibiliza os recursos da biblioteca React utilizados pelo componente.
- `Link`: componente do React Router utilizado para navegar entre rotas internas.

O `Link` permite alterar a rota sem realizar uma navegação tradicional que recarregue todo o documento HTML.

### 4.3. Declaração do componente

```tsx
const Home: React.FC = () => {
```

Essa declaração cria um componente funcional chamado `Home`.

`React.FC` é um tipo do React utilizado para tipar componentes funcionais.

A função não recebe propriedades personalizadas e não utiliza estados locais.

### 4.4. Estrutura JSX

```tsx
return (
    <div>
        <h1>Welcome to the Guess Word Game</h1>

        <Link to="/maker">Create a Game</Link>

        <br />

        <Link to="/breaker">Join a Game</Link>
    </div>
);
```

Os elementos apresentados são:

| Elemento | Função |
|---|---|
| `div` | Agrupar o conteúdo da página |
| `h1` | Apresentar o título principal |
| `Link` | Navegar para outra rota |
| `br` | Inserir uma quebra de linha |

### 4.5. Navegação com Link

O primeiro link é:

```tsx
<Link to="/maker">Create a Game</Link>
```

Quando o usuário clica nele, o React Router direciona a aplicação para `/maker`, onde o componente `Maker` será renderizado.

O segundo link:

```tsx
<Link to="/breaker">Join a Game</Link>
```

Direciona o usuário para `/breaker`, onde será apresentado o componente `Breaker`.

### 4.6. Propriedades, estados e eventos do Home

O componente `Home` possui uma implementação simples.

| Recurso | Utilização no Home |
|---|---|
| Props personalizadas | Não utiliza |
| `useState` | Não utiliza |
| `useEffect` | Não utiliza |
| `useContext` | Não utiliza |
| Eventos personalizados | Não declara |
| API `fetch` | Não utiliza |
| React Router `Link` | Utiliza para navegação |

Os links possuem comportamento de navegação, mas o componente não declara funções próprias para tratar eventos.

### 4.7. Exportação

```tsx
export default Home;
```

Permite que o componente seja importado por outros arquivos.

No projeto, ele é importado pelo `App.tsx`.

## 5. Componente Maker

Arquivo: `frontend/src/components/Maker.tsx`

O componente `Maker` implementa a interface de criação de uma nova partida.

O usuário informa uma senha e envia o formulário. O componente realiza uma requisição HTTP para o endpoint `POST /create` da API Flask.

Quando a operação retorna uma resposta JSON, o componente armazena o identificador da partida (`game_id`) e apresenta esse identificador na tela.

### 5.1. Código-fonte

```tsx
import React, { useState, ChangeEvent, FormEvent } from 'react';

const Maker: React.FC = () => {
    const [password, setPassword] = useState<string>('');
    const [gameId, setGameId] = useState<string>('');

    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();

        const controller = new AbortController();
        const signal = controller.signal;

        const timeoutId = setTimeout(() => controller.abort(), 5000);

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

    const handlePasswordChange = (event: ChangeEvent<HTMLInputElement>) => {
        setPassword(event.target.value);
    };

    return (
        <div>
            <h1>Create a New Game</h1>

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

            {gameId && <p>Game ID: {gameId}</p>}
        </div>
    );
};

export default Maker;
```

O trecho acima foi organizado para facilitar a leitura. A implementação correspondente está no arquivo `Maker.tsx`.

### 5.2. Importações

```tsx
import React, {
    useState,
    ChangeEvent,
    FormEvent
} from 'react';
```

O componente utiliza os seguintes recursos:

| Importação | Finalidade |
|---|---|
| `React` | Biblioteca utilizada para construir a interface |
| `useState` | Gerenciar estados locais |
| `ChangeEvent` | Tipar eventos de alteração de campos |
| `FormEvent` | Tipar o evento de envio do formulário |

`ChangeEvent` e `FormEvent` são tipos do React utilizados pelo TypeScript. Eles não são hooks.

### 5.3. Estados do componente

O componente Maker declara dois estados:

```tsx
const [password, setPassword] = useState<string>('');
const [gameId, setGameId] = useState<string>('');
```

O hook `useState` permite armazenar informações que podem mudar durante a execução do componente.

Sua estrutura geral é:

```tsx
const [valor, atualizarValor] = useState<tipo>(valorInicial);
```

No Maker:

| Estado | Tipo | Valor inicial | Responsabilidade |
|---|---|---|---|
| `password` | `string` | `''` | Armazenar a senha informada pelo usuário |
| `gameId` | `string` | `''` | Armazenar o identificador retornado pela API |

#### Estado password

```tsx
const [password, setPassword] = useState<string>('');
```

- `password`: representa o valor atual da senha.
- `setPassword`: função utilizada para atualizar esse valor.
- `string`: tipo de dado armazenado.
- `''`: valor inicial vazio.

#### Estado gameId

```tsx
const [gameId, setGameId] = useState<string>('');
```

Armazena o identificador da partida retornado pelo backend.

Inicialmente, o identificador está vazio. Depois que a resposta da API é processada, o estado recebe o valor de `data.game_id`.

### 5.4. Campo controlado pelo React

```tsx
<input
    name="passcode"
    type="text"
    value={password}
    onChange={handlePasswordChange}
/>
```

Esse campo é um exemplo de componente controlado.

O valor apresentado pelo campo é determinado pelo estado `password`.

A propriedade `value` conecta o campo ao estado:

```tsx
value={password}
```

A propriedade `onChange` associa uma função que será executada quando o usuário alterar o conteúdo:

```tsx
onChange={handlePasswordChange}
```

O atributo `name="passcode"` identifica o campo no formulário.

O atributo `type="text"` define que o campo recebe texto visível. Portanto, a senha não é ocultada visualmente na implementação atual.

### 5.5. Função handlePasswordChange

```tsx
const handlePasswordChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setPassword(event.target.value);
};
```

Essa função trata as alterações realizadas no campo de senha.

Passo a passo:

1. O usuário digita um caractere.
2. O React dispara o evento `onChange`.
3. A função `handlePasswordChange` recebe o evento.
4. `event.target` representa o campo de entrada.
5. `event.target.value` obtém o texto digitado.
6. `setPassword` atualiza o estado.
7. O React renderiza novamente o componente com o valor atualizado.

A tipagem `ChangeEvent<HTMLInputElement>` informa ao TypeScript que o evento pertence à alteração de um elemento HTML `input`.

### 5.6. Função handleSubmit

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    // Processamento da requisição
};
```

Essa função é responsável por tratar o envio do formulário.

A palavra-chave `async` permite utilizar `await` dentro da função para aguardar operações assíncronas.

O parâmetro:

```tsx
event: FormEvent<HTMLFormElement>
```

representa o evento de envio de um formulário HTML.

A instrução:

```tsx
event.preventDefault();
```

impede o comportamento padrão do formulário, que poderia provocar o recarregamento da página.

Assim, o envio é controlado pelo código React.

### 5.7. AbortController e timeout

O Maker utiliza `AbortController` para permitir o cancelamento da requisição HTTP.

```tsx
const controller = new AbortController();
const signal = controller.signal;
```

O `AbortController` cria um controlador que pode cancelar operações compatíveis, como uma requisição `fetch`.

O `signal` é a referência utilizada para transmitir o sinal de cancelamento à requisição.

Em seguida, o componente configura um limite de cinco segundos:

```tsx
const timeoutId = setTimeout(
    () => controller.abort(),
    5000
);
```

Se a requisição ainda estiver em andamento quando o tempo terminar, `controller.abort()` solicita seu cancelamento.

O valor `5000` representa cinco mil milissegundos.

### 5.8. Comunicação com a API Flask

O endereço do backend é obtido por meio de uma variável de ambiente:

```tsx
const backendUrl = process.env.REACT_APP_BACKEND_URL;
```

Essa variável é utilizada para montar o endereço da API.

A chamada HTTP é:

```tsx
const response = await fetch(`${backendUrl}/create`, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({ password }),
    signal: signal,
});
```

Cada propriedade possui uma função:

| Propriedade | Finalidade |
|---|---|
| URL | Define o endereço do endpoint `/create` |
| `method` | Define o método HTTP `POST` |
| `headers` | Informa que o corpo da requisição utiliza JSON |
| `body` | Envia a senha convertida para JSON |
| `signal` | Permite cancelar a requisição |

O objeto:

```tsx
{ password }
```

é uma forma abreviada de escrever:

```tsx
{ password: password }
```

A função `JSON.stringify()` converte o objeto JavaScript em uma string JSON.

Exemplo do conteúdo enviado:

```json
{
    "password": "minha-senha"
}
```

O endpoint Flask recebe essa propriedade e utiliza a senha para criar a partida.

### 5.9. Processamento da resposta

Após a requisição:

```tsx
clearTimeout(timeoutId);

const data = await response.json();

setGameId(data.game_id);
```

O componente executa três operações:

1. Cancela o temporizador.
2. Converte a resposta HTTP para um objeto JavaScript.
3. Atualiza o estado `gameId` com o identificador retornado.

A API retorna um objeto com a propriedade `game_id`.

Exemplo ilustrativo:

```json
{
    "game_id": "A1B2C3D4"
}
```

O valor recebido é armazenado por:

```tsx
setGameId(data.game_id);
```

**Observação:** o componente não verifica `response.ok` nem o código HTTP antes de interpretar o corpo da resposta. Portanto, uma resposta HTTP de erro também pode chegar à etapa `response.json()`.

### 5.10. Tratamento de erros

O código utiliza `try/catch`:

```tsx
try {
    // Requisição e processamento da resposta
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
```

O bloco `try` contém as operações que podem falhar.

O bloco `catch` captura erros durante a requisição ou o processamento da resposta.

A verificação:

```tsx
error instanceof Error
```

permite verificar se o valor capturado é uma instância de `Error`.

A propriedade `error.name` permite identificar o tipo de erro. No caso de cancelamento da requisição, o nome normalmente é `AbortError`.

Atualmente, as mensagens são registradas no console. O componente não apresenta uma mensagem de erro diretamente na interface.

### 5.11. Renderização condicional do identificador

```tsx
{gameId && <p>Game ID: {gameId}</p>}
```

Essa expressão utiliza renderização condicional.

Quando `gameId` possui um valor não vazio, o React apresenta o parágrafo com o identificador da partida.

Quando o estado está vazio, o parágrafo não é renderizado.

O operador lógico `&&` permite executar essa condição diretamente no JSX.

### 5.12. Propriedades, estados e eventos do Maker

| Recurso | Implementação |
|---|---|
| Props personalizadas | Não utiliza |
| `useState` | Dois estados |
| `password` | Armazena a senha |
| `gameId` | Armazena o identificador da partida |
| `handlePasswordChange` | Atualiza a senha |
| `handleSubmit` | Processa o envio do formulário |
| `onChange` | Captura alterações no campo |
| `onSubmit` | Captura o envio do formulário |
| `fetch` | Realiza a chamada HTTP |
| `AbortController` | Permite cancelar a requisição |
| `setTimeout` | Define o limite de cinco segundos |
| `clearTimeout` | Cancela o temporizador após a resposta |

## 6. Componente Breaker

Arquivo: `frontend/src/components/Breaker.tsx`

O componente `Breaker` implementa a interface utilizada para participar de uma partida existente.

O usuário informa o identificador da partida e seu palpite. O componente envia essas informações para a API Flask por meio do endpoint:

```text
POST /guess/<game_id>
```

A resposta da API é utilizada para apresentar o resultado da tentativa.

### 6.1. Código-fonte

```tsx
import React, { useState, ChangeEvent, FormEvent } from 'react';

const Breaker: React.FC = () => {
    const [gameId, setGameId] = useState<string>('');
    const [guess, setGuess] = useState<string>('');
    const [result, setResult] = useState<string>('');
    const [error, setError] = useState<string>('');

    const handleSubmit = async (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();

        try {
            const backendUrl = process.env.REACT_APP_BACKEND_URL;

            const response = await fetch(`${backendUrl}/guess/${gameId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ guess }),
            });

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

    const handleGameIdChange = (event: ChangeEvent<HTMLInputElement>) => {
        setGameId(event.target.value);
    };

    const handleGuessChange = (event: ChangeEvent<HTMLInputElement>) => {
        setGuess(event.target.value);
    };

    return (
        <div>
            <h1>Guess the Word</h1>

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
        </div>
    );
};

export default Breaker;
```

### 6.2. Importações

```tsx
import React, {
    useState,
    ChangeEvent,
    FormEvent
} from 'react';
```

O componente utiliza:

- `React`: biblioteca para construção da interface.
- `useState`: gerenciamento dos estados locais.
- `ChangeEvent`: tipagem dos eventos de alteração dos campos.
- `FormEvent`: tipagem do evento de envio do formulário.

### 6.3. Estados do componente

O Breaker declara quatro estados:

```tsx
const [gameId, setGameId] = useState<string>('');
const [guess, setGuess] = useState<string>('');
const [result, setResult] = useState<string>('');
const [error, setError] = useState<string>('');
```

| Estado | Tipo | Valor inicial | Responsabilidade |
|---|---|---|---|
| `gameId` | `string` | `''` | Armazenar o identificador da partida |
| `guess` | `string` | `''` | Armazenar o palpite digitado |
| `result` | `string` | `''` | Armazenar a mensagem de resultado |
| `error` | `string` | `''` | Armazenar a mensagem de erro |

#### gameId

```tsx
const [gameId, setGameId] = useState<string>('');
```

Armazena o identificador da partida que será utilizado na URL da requisição.

#### guess

```tsx
const [guess, setGuess] = useState<string>('');
```

Armazena o palpite informado pelo usuário.

#### result

```tsx
const [result, setResult] = useState<string>('');
```

Armazena a mensagem de resultado recebida da API.

O valor pode representar uma tentativa correta ou uma tentativa incorreta.

#### error

```tsx
const [error, setError] = useState<string>('');
```

Armazena uma mensagem de erro que poderá ser apresentada na interface.

### 6.4. Campos controlados

O componente possui dois campos de entrada.

Campo do identificador:

```tsx
<input
    type="text"
    value={gameId}
    onChange={handleGameIdChange}
/>
```

Campo do palpite:

```tsx
<input
    type="text"
    value={guess}
    onChange={handleGuessChange}
/>
```

Ambos são componentes controlados pelo React.

O valor apresentado em cada campo é determinado pelo respectivo estado.

| Campo | Estado associado | Função de alteração |
|---|---|---|
| Game ID | `gameId` | `handleGameIdChange` |
| Your Guess | `guess` | `handleGuessChange` |

### 6.5. Função handleGameIdChange

```tsx
const handleGameIdChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setGameId(event.target.value);
};
```

Atualiza o estado `gameId` sempre que o usuário altera o campo correspondente.

O valor digitado é obtido por `event.target.value` e armazenado por `setGameId`.

### 6.6. Função handleGuessChange

```tsx
const handleGuessChange = (
    event: ChangeEvent<HTMLInputElement>
) => {
    setGuess(event.target.value);
};
```

Atualiza o estado `guess` conforme o usuário digita seu palpite.

As duas funções utilizam o mesmo padrão de tratamento de eventos, mas atualizam estados diferentes.

### 6.7. Função handleSubmit

```tsx
const handleSubmit = async (
    event: FormEvent<HTMLFormElement>
) => {
    event.preventDefault();

    // Envio da requisição
};
```

Essa função é executada quando o usuário envia o formulário.

O `event.preventDefault()` impede o comportamento padrão de submissão do HTML e evita o recarregamento da página.

A função é assíncrona porque realiza uma requisição HTTP utilizando `fetch` e `await`.

### 6.8. Comunicação com a API Flask

O componente obtém o endereço base do backend:

```tsx
const backendUrl = process.env.REACT_APP_BACKEND_URL;
```

Em seguida, realiza a requisição:

```tsx
const response = await fetch(`${backendUrl}/guess/${gameId}`, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({ guess }),
});
```

O endpoint recebe o identificador da partida como parte do caminho da URL.

Exemplo de URL:

```text
/guess/A1B2C3D4
```

O corpo da requisição contém o palpite:

```json
{
    "guess": "ABCD"
}
```

As propriedades da chamada são:

| Propriedade | Função |
|---|---|
| URL | Define o endpoint e o identificador da partida |
| `method` | Define o método HTTP `POST` |
| `headers` | Informa que o corpo enviado é JSON |
| `body` | Envia o palpite convertido para JSON |

### 6.9. Verificação do status HTTP

```tsx
if (response.status === 404) {
    throw new Error('Game not found');
}
```

O componente verifica se a resposta HTTP possui status `404`.

Nesse caso, lança uma exceção com a mensagem `Game not found`.

Essa exceção interrompe o fluxo normal do bloco `try` e direciona a execução para o `catch`.

É importante distinguir o status HTTP do resultado do jogo:

- HTTP `404`: indica que a API retornou uma resposta de recurso não encontrado.
- HTTP `200` com resultado incorreto: representa uma tentativa processada normalmente, mas que não corresponde à palavra esperada.

Na implementação do backend, uma tentativa incorreta é retornada como resultado da operação, não como erro HTTP.

### 6.10. Processamento do resultado

```tsx
const data = await response.json();

setResult(`Result: ${data.result}`);
setError('');
```

A função `response.json()` converte o corpo da resposta para um objeto JavaScript.

O componente utiliza a propriedade `result` recebida da API.

Exemplo ilustrativo:

```json
{
    "result": "Correct"
}
```

O resultado é armazenado com:

```tsx
setResult(`Result: ${data.result}`);
```

O prefixo `Result: ` é acrescentado pelo frontend.

Em seguida:

```tsx
setError('');
```

A mensagem de erro anterior é limpa quando a resposta é processada com sucesso.

### 6.11. Tratamento de erros

```tsx
catch (error) {
    console.error('Error submitting guess:', error);
    setError('Game not found');
}
```

O bloco `catch` captura erros ocorridos durante a chamada ou o processamento da resposta.

O componente:

1. Registra o erro no console.
2. Atualiza o estado `error`.
3. Define a mensagem apresentada ao usuário como `Game not found`.

**Limitação da implementação:** qualquer erro capturado recebe a mesma mensagem. Isso significa que problemas de conexão, falhas inesperadas do servidor ou erros de processamento também podem ser apresentados como se a partida não existisse.

### 6.12. Renderização condicional de erros

```tsx
{error && <p className="error">{error}</p>}
```

A mensagem de erro só é apresentada quando `error` contém um valor não vazio.

A classe CSS `error` permite aplicar um estilo específico ao parágrafo.

### 6.13. Renderização condicional do resultado

```tsx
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

Essa expressão possui duas condições.

Primeiro, verifica se existe um resultado:

```tsx
result &&
```

Se o estado estiver vazio, o parágrafo não será renderizado.

Depois, verifica o início do texto:

```tsx
result.startsWith('Result: Incorrect')
```

Se o resultado começar com `Result: Incorrect`, o parágrafo recebe a classe CSS `incorrect`.

Caso contrário, a classe será uma string vazia.

Essa classe permite diferenciar visualmente uma tentativa incorreta das demais mensagens.

### 6.14. Propriedades, estados e eventos do Breaker

| Recurso | Implementação |
|---|---|
| Props personalizadas | Não utiliza |
| `useState` | Quatro estados |
| `gameId` | Identificador da partida |
| `guess` | Palpite do jogador |
| `result` | Resultado retornado pela API |
| `error` | Mensagem de erro |
| `handleGameIdChange` | Atualiza o identificador |
| `handleGuessChange` | Atualiza o palpite |
| `handleSubmit` | Envia o formulário |
| `onChange` | Captura alterações nos campos |
| `onSubmit` | Captura o envio do formulário |
| `fetch` | Realiza a chamada HTTP |
| `response.status` | Verifica especificamente o status 404 |
| `response.json()` | Converte a resposta para JSON |
| `startsWith()` | Identifica resultados iniciados por `Result: Incorrect` |

## 7. Hooks utilizados no projeto

Hooks são funções especiais do React que permitem utilizar recursos como estado, contexto e efeitos em componentes funcionais.

O projeto utiliza diretamente apenas o hook `useState` nos componentes `Maker` e `Breaker`.

### 7.1. useState

O `useState` permite armazenar informações que podem mudar durante a execução do componente.

Sintaxe:

```tsx
const [state, setState] = useState<tipo>(valorInicial);
```

Exemplo:

```tsx
const [password, setPassword] = useState<string>('');
```

O primeiro elemento representa o estado atual.

O segundo elemento é a função utilizada para atualizá-lo.

Quando a função de atualização é chamada, o React agenda uma nova renderização do componente.

No Guess Game, o hook é utilizado para:

- Guardar a senha informada na criação da partida.
- Guardar o identificador retornado pelo backend.
- Guardar o identificador da partida que será consultada.
- Guardar o palpite do jogador.
- Guardar o resultado da tentativa.
- Guardar mensagens de erro.

### 7.2. Hooks que não são utilizados atualmente

O React disponibiliza outros hooks, mas eles não aparecem nas implementações de `Home.tsx`, `Maker.tsx` e `Breaker.tsx`.

| Hook | Finalidade | Utilizado nesses componentes? |
|---|---|---|
| `useState` | Gerenciar estados locais | Sim |
| `useEffect` | Executar efeitos colaterais | Não |
| `useContext` | Consumir contexto React | Não |
| `useRef` | Manter referências entre renderizações | Não |
| `useMemo` | Memorizar resultados de cálculos | Não |
| `useCallback` | Memorizar referências de funções | Não |

Não existe, portanto, um gerenciamento global de estado implementado por esses três componentes. Os estados apresentados são locais a cada componente.

## 8. Eventos utilizados nos componentes

Eventos permitem executar funções em resposta às interações do usuário.

O projeto utiliza principalmente `onChange` e `onSubmit`.

### 8.1. onChange

É utilizado para capturar alterações nos campos de entrada.

Exemplo do Maker:

```tsx
<input
    value={password}
    onChange={handlePasswordChange}
/>
```

Exemplo do Breaker:

```tsx
<input
    value={gameId}
    onChange={handleGameIdChange}
/>
```

```tsx
<input
    value={guess}
    onChange={handleGuessChange}
/>
```

O evento é executado quando o valor do campo muda.

### 8.2. onSubmit

É utilizado para capturar o envio do formulário.

Exemplo:

```tsx
<form onSubmit={handleSubmit}>
    ...
    <button type="submit">Enviar</button>
</form>
```

O botão com `type="submit"` solicita o envio do formulário.

O React executa a função associada ao evento `onSubmit`.

Nos componentes Maker e Breaker, essa função realiza a comunicação com a API.

### 8.3. Eventos utilizados e não utilizados

| Evento | Finalidade | Utilização atual |
|---|---|---|
| `onChange` | Detectar alterações nos campos | Sim |
| `onSubmit` | Detectar envio de formulários | Sim |
| `onClick` | Detectar cliques | Não declarado diretamente nos componentes |
| `onFocus` | Detectar entrada de foco | Não |
| `onBlur` | Detectar perda de foco | Não |
| `onKeyDown` | Detectar pressionamento de teclas | Não |

Os links do componente Home possuem comportamento de navegação fornecido pelo React Router, mas não utilizam funções de evento declaradas no componente.

## 9. Props e comunicação entre componentes

Props são propriedades utilizadas para transmitir informações de um componente pai para um componente filho.

Exemplo genérico:

```tsx
type WelcomeProps = {
    player: string;
};

function Welcome({ player }: WelcomeProps) {
    return <h2>Bem-vindo, {player}!</h2>;
}
```

O componente pai pode utilizá-lo da seguinte maneira:

```tsx
<Welcome player="Jogador" />
```

Nesse caso:

- `WelcomeProps` define o tipo das propriedades.
- `player` é a propriedade recebida.
- O componente pai fornece o valor.
- O componente filho utiliza o valor para construir a interface.

### 9.1. Props nos componentes do Guess Game

Os componentes `Home`, `Maker` e `Breaker` são declarados sem propriedades personalizadas.

Exemplo:

```tsx
const Home: React.FC = () => {
    // ...
};
```

```tsx
const Maker: React.FC = () => {
    // ...
};
```

```tsx
const Breaker: React.FC = () => {
    // ...
};
```

O `App.tsx` renderiza esses componentes sem fornecer props:

```tsx
<Maker />
<Breaker />
<Home />
```

Portanto, a implementação atual não utiliza props personalizadas para compartilhar estados entre essas páginas.

Cada componente administra seus próprios dados.

## 10. Comunicação entre componentes, API e backend

Os componentes Maker e Breaker realizam chamadas HTTP diretamente utilizando `fetch`.

Não existe uma camada intermediária de serviços ou cliente de API separada nos arquivos analisados.

### 10.1. Fluxo de criação de partida

```mermaid
sequenceDiagram
    actor U as Usuário
    participant M as Maker
    participant N as NGINX
    participant F as Flask
    participant R as Repository

    U->>M: Informa senha
    M->>M: Atualiza estado password
    U->>M: Envia formulário
    M->>N: POST /create com JSON
    N->>F: Encaminha requisição
    F->>R: Armazena partida
    R-->>F: Confirma operação
    F-->>N: JSON com game_id
    N-->>M: Retorna resposta
    M->>M: Atualiza estado gameId
    M-->>U: Apresenta identificador
```

### 10.2. Fluxo de participação em partida

```mermaid
sequenceDiagram
    actor U as Usuário
    participant B as Breaker
    participant N as NGINX
    participant F as Flask
    participant R as Repository

    U->>B: Informa game_id
    B->>B: Atualiza estado gameId
    U->>B: Informa palpite
    B->>B: Atualiza estado guess
    U->>B: Envia formulário
    B->>N: POST /guess/game_id com JSON
    N->>F: Encaminha requisição
    F->>R: Recupera partida
    R-->>F: Dados da partida
    F->>F: Processa palpite
    F-->>N: Retorna resultado
    N-->>B: Resposta HTTP
    B->>B: Atualiza result ou error
    B-->>U: Apresenta resposta
```

### 10.3. Endpoints utilizados

| Componente | Método | Endpoint | Dados enviados |
|---|---|---|---|
| Maker | POST | `/create` | `password` |
| Breaker | POST | `/guess/<game_id>` | `guess` |

O endpoint `/health` é disponibilizado pelo backend para verificação de saúde da API, mas não é chamado diretamente pelos componentes analisados.

## 11. TypeScript nos componentes

Os componentes utilizam arquivos com extensão `.tsx`.

Essa extensão permite combinar código TypeScript com JSX.

O TypeScript adiciona tipagem estática ao código, ajudando a identificar inconsistências durante o desenvolvimento e a compilação.

### 11.1. Tipagem de estados

Exemplo do Maker:

```tsx
const [password, setPassword] = useState<string>('');
```

O tipo `string` determina que o estado armazena texto.

### 11.2. Tipagem de eventos

O projeto utiliza tipos específicos para os eventos:

```tsx
ChangeEvent<HTMLInputElement>
```

Representa um evento de alteração associado a um elemento `input`.

```tsx
FormEvent<HTMLFormElement>
```

Representa um evento de formulário.

Essas tipagens permitem que o TypeScript reconheça propriedades como `event.target.value` e os métodos disponíveis no evento.

### 11.3. Tipagem de componentes

Os componentes são declarados utilizando:

```tsx
const Maker: React.FC = () => {
    // ...
};
```

`React.FC` indica que a variável representa um componente funcional React.

## 12. Limitações e oportunidades de melhoria

A análise dos três componentes permite identificar alguns pontos que podem ser aprimorados.

| Componente | Situação atual | Possível melhoria |
|---|---|---|
| Home | Possui apenas links de navegação | Adicionar instruções e apresentação do jogo |
| Maker | Campo de senha utiliza `type="text"` | Avaliar uso de `type="password"` |
| Maker | Não verifica `response.ok` | Tratar respostas HTTP de erro |
| Maker | Erros aparecem apenas no console | Apresentar mensagens de erro na interface |
| Maker | Timeout não é limpo em todos os caminhos de erro | Utilizar `finally` para limpar o temporizador |
| Breaker | Todos os erros são apresentados como `Game not found` | Diferenciar erros HTTP, conexão e servidor |
| Breaker | Não verifica todos os status HTTP de erro | Utilizar `response.ok` e tratamento específico |
| Breaker | Resultado anterior pode permanecer durante uma nova tentativa | Limpar ou atualizar o resultado no início do envio |
| Geral | Chamadas `fetch` estão dentro dos componentes | Avaliar a criação de uma camada de serviços de API |
| Geral | Não há estado explícito de carregamento | Adicionar estado para indicar requisições em andamento |

Essas observações são sugestões de evolução. Não representam funcionalidades já implementadas.

## 13. Resumo da implementação

| Característica | Home | Maker | Breaker |
|---|---|---|---|
| Tipo | Componente funcional | Componente funcional | Componente funcional |
| Responsabilidade | Página inicial | Criar partida | Enviar palpites |
| Props personalizadas | Não | Não | Não |
| Estados locais | Nenhum | 2 | 4 |
| `useState` | Não | Sim | Sim |
| `useEffect` | Não | Não | Não |
| `onChange` | Não | Sim | Sim |
| `onSubmit` | Não | Sim | Sim |
| `fetch` | Não | Sim | Sim |
| API utilizada | Nenhuma | `POST /create` | `POST /guess/<game_id>` |
| Renderização condicional | Não | Exibição do `gameId` | Exibição de erro e resultado |
| React Router | `Link` | Gerenciado pelo `App` | Gerenciado pelo `App` |

## 14. Documentação relacionada

- [Frontend](frontend.md): arquitetura e organização geral do frontend.
- [Navegação](navegacao.md): rotas e navegação com React Router.
- [React](react.md): conceitos e recursos da biblioteca React.
- [TypeScript](typescript.md): tipagem e utilização do TypeScript.
- [JavaScript](javascript.md): fundamentos da linguagem.
- [API](../api/api.md): arquitetura da API Flask.
- [Endpoints](../api/endpoints.md): métodos, parâmetros e respostas dos endpoints.
- [NGINX do Frontend](../nginx/frontend-nginx.md): servidor de arquivos estáticos e proxy reverso.
- [Testes com Jest](../testes/jest.md): testes unitários e de componentes.
- [Testes com Cypress](../testes/cypress.md): testes de ponta a ponta.