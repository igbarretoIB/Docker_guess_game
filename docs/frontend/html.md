# HTML — HyperText Markup Language

## 1. Introdução

HTML (*HyperText Markup Language*), ou Linguagem de Marcação de Hipertexto, é a linguagem utilizada para estruturar o conteúdo de páginas e aplicações web.

É responsável por definir os elementos que compõem uma página, como:

- Títulos e subtítulos.
- Parágrafos e textos.
- Imagens.
- Links.
- Botões.
- Formulários.
- Campos de entrada.
- Tabelas.
- Listas.
- Áreas de navegação.
- Seções de conteúdo.

O HTML estabelece a estrutura e o significado dos elementos apresentados no navegador.

Em uma aplicação web, ele trabalha em conjunto com outras tecnologias:

| Tecnologia | Responsabilidade |
|---|---|
| HTML | Estrutura e organização do conteúdo |
| CSS | Aparência visual e layout |
| JavaScript | Comportamentos e interações |
| React | Construção e atualização de interfaces por componentes |
| TypeScript | Tipagem estática do código JavaScript |

No Guess Game, o frontend utiliza React e TypeScript. Por isso, a estrutura HTML da interface é escrita principalmente por meio de JSX, uma sintaxe que permite declarar elementos semelhantes ao HTML dentro dos componentes React.

## 2. Como funciona o HTML?

O HTML utiliza elementos identificados por tags.

Uma tag normalmente é formada por:

- Tag de abertura.
- Conteúdo.
- Tag de fechamento.

Exemplo:

```html
<h1>Guess Game</h1>
```

Nesse exemplo:

- `<h1>` representa a abertura de um título de primeiro nível.
- `Guess Game` representa o conteúdo.
- `</h1>` representa o fechamento do elemento.

Outro exemplo:

```html
<p>Bem-vindo ao jogo!</p>
```

A tag `<p>` representa um parágrafo.

### 2.1. Elementos HTML

Um elemento HTML é formado pela tag, seu conteúdo e, quando aplicável, seus atributos.

Exemplo:

```html
<a href="https://example.com">
    Acessar página
</a>
```

Nesse caso:

- `a` identifica um elemento de link.
- `href` é um atributo.
- `https://example.com` é o valor do atributo.
- `Acessar página` é o texto apresentado ao usuário.

### 2.2. Elementos aninhados

Os elementos HTML podem ser organizados dentro de outros elementos.

Exemplo:

```html
<section>
    <h2>Participar do jogo</h2>

    <p>
        Informe o identificador da partida.
    </p>

    <button>
        Participar
    </button>
</section>
```

Nesse exemplo, o elemento `section` agrupa um título, um parágrafo e um botão.

Essa organização é chamada de aninhamento.

É importante respeitar a hierarquia dos elementos e fechar corretamente as tags que exigem fechamento.

## 3. Estrutura básica de um documento HTML

Um documento HTML tradicional possui uma estrutura inicial que informa ao navegador como interpretar seu conteúdo.

Exemplo:

```html
<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>Guess Game</title>

</head>

<body>

    <h1>Guess Game</h1>

    <p>
        Bem-vindo ao jogo!
    </p>

</body>

</html>
```

### 3.1. Explicação dos elementos

| Elemento | Finalidade |
|---|---|
| `<!DOCTYPE html>` | Declara que o documento utiliza HTML5 |
| `<html>` | Elemento raiz do documento |
| `lang="pt-BR"` | Informa o idioma principal do conteúdo |
| `<head>` | Contém metadados e configurações |
| `<meta charset="UTF-8">` | Define a codificação de caracteres |
| `<meta name="viewport">` | Configura a área de visualização em dispositivos |
| `<title>` | Define o título da página no navegador |
| `<body>` | Contém o conteúdo apresentado ao usuário |

### 3.2. Diferença entre head e body

O elemento `head` reúne informações utilizadas pelo navegador e por outros sistemas.

O elemento `body` contém o conteúdo da página.

Exemplo:

```html
<head>
    <title>Guess Game</title>
</head>

<body>
    <h1>Bem-vindo!</h1>
    <p>Vamos jogar?</p>
</body>
```

O título definido em `title` normalmente aparece na aba do navegador.

Já o conteúdo do `body` aparece na área visual da página.

## 4. HTML5 e elementos semânticos

O HTML5 introduziu elementos que permitem identificar melhor a finalidade de cada parte de uma página.

Esses elementos são chamados de elementos semânticos.

A semântica ajuda navegadores, mecanismos de busca e tecnologias assistivas a compreender a organização do conteúdo.

Principais elementos:

| Elemento | Finalidade |
|---|---|
| `<header>` | Cabeçalho de uma página ou seção |
| `<nav>` | Área de navegação |
| `<main>` | Conteúdo principal |
| `<section>` | Agrupamento temático de conteúdo |
| `<article>` | Conteúdo independente |
| `<aside>` | Conteúdo complementar |
| `<footer>` | Rodapé |
| `<figure>` | Conteúdo ilustrativo |
| `<figcaption>` | Legenda de uma figura |

### 4.1. Header

Representa o cabeçalho de uma página ou seção.

Exemplo:

```html
<header>
    <h1>Guess Game</h1>

    <p>
        Jogo de adivinhação.
    </p>
</header>
```

### 4.2. Nav

Representa uma área de navegação.

Exemplo:

```html
<nav>
    <a href="/">Início</a>
    <a href="/sobre">Sobre</a>
</nav>
```

Em uma aplicação React, os links podem ser substituídos ou complementados por mecanismos de navegação controlados pela aplicação.

### 4.3. Main

Identifica o conteúdo principal da página.

Exemplo:

```html
<main>
    <h1>Participar de uma partida</h1>

    <p>
        Informe o identificador da partida.
    </p>
</main>
```

Uma página deve possuir, em geral, um único elemento `main` visível, representando seu conteúdo principal.

### 4.4. Section

Agrupa conteúdos relacionados.

Exemplo:

```html
<section>
    <h2>Criar partida</h2>

    <p>
        Crie uma nova partida para começar.
    </p>
</section>
```

### 4.5. Footer

Representa o rodapé de uma página ou seção.

Exemplo:

```html
<footer>
    <p>Guess Game</p>
</footer>
```

## 5. Principais tags HTML

O HTML possui diversas tags para estruturar diferentes tipos de conteúdo.

### 5.1. Títulos

As tags de título variam de `h1` até `h6`.

| Tag | Utilização |
|---|---|
| `<h1>` | Título principal |
| `<h2>` | Título de seção |
| `<h3>` | Subtítulo |
| `<h4>` | Título de quarto nível |
| `<h5>` | Título de quinto nível |
| `<h6>` | Título de sexto nível |

Exemplo:

```html
<h1>Guess Game</h1>

<h2>Criar partida</h2>

<h3>Configurações da partida</h3>
```

Os títulos também ajudam a organizar a hierarquia do conteúdo para leitores de tela e mecanismos de busca.

### 5.2. Parágrafos e textos

A tag `<p>` representa um parágrafo.

Exemplo:

```html
<p>
    Bem-vindo ao Guess Game.
</p>
```

Outros elementos úteis:

| Tag | Finalidade |
|---|---|
| `<strong>` | Indica importância |
| `<em>` | Dá ênfase ao conteúdo |
| `<span>` | Agrupa conteúdo em linha |
| `<br>` | Insere uma quebra de linha |
| `<hr>` | Representa uma separação temática |

Exemplo:

```html
<p>
    Sua partida foi
    <strong>criada com sucesso!</strong>
</p>
```

### 5.3. Links

A tag `<a>` cria hiperlinks.

Exemplo:

```html
<a href="https://react.dev/">
    Documentação React
</a>
```

O atributo `href` define o destino do link.

Para abrir o endereço em outra aba:

```html
<a
    href="https://react.dev/"
    target="_blank"
    rel="noopener noreferrer"
>
    Acessar React
</a>
```

O atributo `target="_blank"` solicita a abertura em uma nova aba ou janela.

O atributo `rel="noopener noreferrer"` é uma medida de segurança e privacidade recomendada para esse cenário.

### 5.4. Imagens

A tag `<img>` permite inserir imagens.

Exemplo:

```html
<img
    src="/images/logo.png"
    alt="Logo do Guess Game"
>
```

Principais atributos:

| Atributo | Finalidade |
|---|---|
| `src` | Caminho da imagem |
| `alt` | Descrição textual da imagem |
| `width` | Largura |
| `height` | Altura |
| `loading` | Estratégia de carregamento |

O atributo `alt` é importante para acessibilidade e para situações em que a imagem não pode ser carregada.

### 5.5. Listas

O HTML permite criar listas ordenadas e não ordenadas.

Lista não ordenada:

```html
<ul>
    <li>Criar partida</li>
    <li>Compartilhar identificador</li>
    <li>Participar do jogo</li>
</ul>
```

Lista ordenada:

```html
<ol>
    <li>Acessar o jogo</li>
    <li>Informar os dados</li>
    <li>Enviar a solicitação</li>
</ol>
```

| Tag | Finalidade |
|---|---|
| `<ul>` | Lista não ordenada |
| `<ol>` | Lista ordenada |
| `<li>` | Item da lista |

### 5.6. Div

A tag `<div>` é um elemento genérico de bloco.

Ela permite agrupar elementos sem atribuir um significado semântico específico ao agrupamento.

Exemplo:

```html
<div class="game-container">
    <h2>Guess Game</h2>

    <p>
        Escolha uma opção.
    </p>
</div>
```

A `div` é frequentemente utilizada para organizar estruturas que receberão estilos CSS.

Entretanto, quando existe um elemento semântico adequado, como `main`, `section` ou `nav`, ele deve ser preferido.

### 5.7. Span

A tag `<span>` agrupa pequenos trechos de conteúdo em linha.

Exemplo:

```html
<p>
    Status:
    <span class="success">
        Partida criada
    </span>
</p>
```

A `span` permite aplicar estilos ou manipular uma parte específica do texto sem criar um novo bloco.

## 6. Formulários HTML

Formulários são elementos importantes em aplicações interativas.

Eles permitem coletar informações fornecidas pelo usuário.

No Guess Game, formulários são especialmente relevantes para operações como criação de partidas e envio de tentativas.

### 6.1. Form

A tag `<form>` define um formulário.

Exemplo:

```html
<form>
    <label for="game-id">
        Identificador da partida
    </label>

    <input
        type="text"
        id="game-id"
        name="game_id"
    >

    <button type="submit">
        Participar
    </button>
</form>
```

O formulário agrupa os campos e permite organizar o envio das informações.

### 6.2. Input

A tag `<input>` cria campos de entrada.

Tipos comuns:

| Tipo | Utilização |
|---|---|
| `text` | Texto |
| `password` | Senha |
| `email` | Endereço de e-mail |
| `number` | Número |
| `checkbox` | Seleção independente |
| `radio` | Seleção entre alternativas |
| `date` | Data |
| `submit` | Envio de formulário |

Exemplo:

```html
<input
    type="password"
    name="secret"
    placeholder="Informe a frase secreta"
>
```

### 6.3. Label

A tag `<label>` identifica um campo de formulário.

Exemplo:

```html
<label for="secret">
    Frase secreta
</label>

<input
    type="password"
    id="secret"
    name="secret"
>
```

O atributo `for` deve corresponder ao `id` do campo.

Isso melhora a acessibilidade e permite que o usuário clique no rótulo para focar o campo correspondente.

### 6.4. Button

A tag `<button>` representa um botão interativo.

Exemplo:

```html
<button type="submit">
    Criar partida
</button>
```

Tipos principais:

| Tipo | Comportamento |
|---|---|
| `submit` | Envia o formulário associado |
| `button` | Botão sem comportamento de envio automático |
| `reset` | Redefine os campos do formulário |

É importante definir explicitamente o tipo do botão quando ele estiver dentro de um formulário.

### 6.5. Select e option

Permitem criar campos de seleção.

Exemplo:

```html
<label for="difficulty">
    Dificuldade
</label>

<select id="difficulty" name="difficulty">
    <option value="easy">Fácil</option>
    <option value="medium">Médio</option>
    <option value="hard">Difícil</option>
</select>
```

### 6.6. Textarea

Permite inserir textos com múltiplas linhas.

Exemplo:

```html
<label for="message">
    Mensagem
</label>

<textarea
    id="message"
    name="message"
    rows="4"
></textarea>
```

### 6.7. Atributos importantes de formulários

| Atributo | Finalidade |
|---|---|
| `id` | Identifica um elemento |
| `name` | Define o nome do campo |
| `value` | Define seu valor |
| `placeholder` | Exibe uma orientação no campo |
| `required` | Torna o preenchimento obrigatório |
| `disabled` | Desabilita o elemento |
| `readonly` | Impede a edição |
| `minlength` | Define o tamanho mínimo de texto |
| `maxlength` | Define o tamanho máximo de texto |
| `min` | Define um valor mínimo |
| `max` | Define um valor máximo |

Exemplo:

```html
<input
    type="text"
    name="game_id"
    placeholder="Informe o identificador"
    required
>
```

O atributo `required` permite que o navegador realize uma validação básica antes do envio do formulário.

A validação HTML melhora a experiência, mas não substitui a validação que deve ser realizada pelo backend.

## 7. Tabelas HTML

As tabelas permitem apresentar dados organizados em linhas e colunas.

Exemplo:

```html
<table>
    <thead>
        <tr>
            <th>Jogador</th>
            <th>Status</th>
        </tr>
    </thead>

    <tbody>
        <tr>
            <td>Jogador A</td>
            <td>Ativo</td>
        </tr>

        <tr>
            <td>Jogador B</td>
            <td>Aguardando</td>
        </tr>
    </tbody>
</table>
```

Principais elementos:

| Tag | Finalidade |
|---|---|
| `<table>` | Define a tabela |
| `<thead>` | Agrupa o cabeçalho |
| `<tbody>` | Agrupa os dados |
| `<tfoot>` | Agrupa o rodapé |
| `<tr>` | Define uma linha |
| `<th>` | Define uma célula de cabeçalho |
| `<td>` | Define uma célula de dados |
| `<caption>` | Define o título da tabela |

As tabelas devem ser utilizadas para dados tabulares, não para organizar o layout geral da página.

## 8. Atributos HTML

Atributos são informações adicionais utilizadas para configurar elementos HTML.

Exemplo:

```html
<input
    type="text"
    id="game-id"
    name="game_id"
    placeholder="Identificador da partida"
    required
>
```

Nesse exemplo, cada atributo possui uma função específica.

### 8.1. Atributos globais

Alguns atributos podem ser utilizados em diferentes elementos HTML.

| Atributo | Finalidade |
|---|---|
| `id` | Identificação única do elemento no documento |
| `class` | Associação com classes CSS |
| `style` | Aplicação de estilos diretamente no elemento |
| `title` | Informação complementar |
| `hidden` | Oculta o elemento |
| `tabindex` | Participa da ordem de navegação por teclado |
| `lang` | Define o idioma do conteúdo |
| `data-*` | Armazena informações personalizadas no elemento |

Exemplo:

```html
<div
    id="game-status"
    class="status"
    data-state="active"
>
    Partida em andamento
</div>
```

### 8.2. Diferença entre id e class

O atributo `id` identifica um elemento específico.

O atributo `class` permite associar uma ou mais classes a elementos.

Exemplo:

```html
<div id="main-container" class="container">
    <h1 class="title">Guess Game</h1>
</div>
```

No CSS:

```css
#main-container {
    padding: 20px;
}

.title {
    color: #20569a;
}
```

O seletor `#main-container` seleciona o elemento pelo identificador.

O seletor `.title` seleciona elementos associados à classe.

## 9. HTML e CSS

HTML e CSS são tecnologias complementares.

O HTML define a estrutura dos elementos, enquanto o CSS controla sua apresentação visual.

Exemplo HTML:

```html
<section class="game-card">
    <h2>Criar partida</h2>

    <p>
        Informe a frase secreta.
    </p>

    <button>
        Criar
    </button>
</section>
```

Exemplo CSS:

```css
.game-card {
    padding: 24px;
    border-radius: 8px;
    background-color: #ffffff;
}

.game-card h2 {
    color: #20569a;
}

.game-card button {
    padding: 10px 16px;
    cursor: pointer;
}
```

O HTML define os elementos e suas relações.

O CSS determina como esses elementos serão exibidos.

### 9.1. CSS inline

É possível definir estilos diretamente em um elemento:

```html
<p style="color: blue;">
    Texto de exemplo.
</p>
```

Embora seja válido, é preferível organizar os estilos em arquivos CSS separados, especialmente em aplicações maiores.

## 10. HTML e JavaScript

JavaScript permite adicionar comportamento aos elementos HTML.

Exemplo:

```html
<button id="start-button">
    Iniciar
</button>

<script>
    const button = document.getElementById(
        'start-button'
    );

    button.addEventListener('click', () => {
        alert('Jogo iniciado!');
    });
</script>
```

Nesse exemplo:

1. O HTML cria o botão.
2. O JavaScript localiza o elemento pelo `id`.
3. `addEventListener` registra um evento.
4. Quando o usuário clica, a função é executada.

Essa interação também pode ser implementada utilizando React, que oferece propriedades específicas para tratar eventos.

## 11. HTML, JSX e React

Esta seção é especialmente importante para compreender o frontend do Guess Game.

Embora os componentes sejam escritos em arquivos `.tsx`, eles não contêm documentos HTML completos.

Eles utilizam JSX, uma extensão de sintaxe do JavaScript que permite escrever estruturas semelhantes ao HTML dentro de componentes React.

O React interpreta essa estrutura e a transforma em elementos da interface do navegador.

### 11.1. O que é JSX?

JSX significa *JavaScript XML*.

É uma sintaxe que permite escrever elementos de interface de forma declarativa.

Exemplo:

```tsx
function Home() {
    return (
        <main>
            <h1>Guess Game</h1>

            <p>
                Bem-vindo ao jogo!
            </p>
        </main>
    );
}
```

O exemplo apresenta um componente funcional que retorna uma estrutura JSX.

O navegador não interpreta diretamente esse código TypeScript/JSX como um documento HTML. O processo de build transforma o código para que ele possa ser executado pelo navegador.

### 11.2. Diferenças entre HTML e JSX

Embora sejam semelhantes, existem diferenças importantes.

| HTML | JSX |
|---|---|
| `class` | `className` |
| `for` | `htmlFor` |
| `onclick` | `onClick` |
| `onchange` | `onChange` |
| Atributos escritos como texto | Expressões JavaScript entre `{}` |
| Elementos podem ser escritos no documento HTML | O JSX deve respeitar a estrutura de retorno do componente |

Exemplo HTML:

```html
<label for="game-id">
    Identificador
</label>

<input
    id="game-id"
    class="input-field"
>
```

Equivalente em JSX:

```tsx
<label htmlFor="game-id">
    Identificador
</label>

<input
    id="game-id"
    className="input-field"
/>
```

O React utiliza `className` porque `class` é uma palavra reservada da linguagem JavaScript.

### 11.3. Expressões JavaScript no JSX

O JSX permite inserir expressões JavaScript utilizando chaves.

Exemplo:

```tsx
function Welcome() {
    const player = 'Jogador';

    return (
        <h1>
            Bem-vindo, {player}!
        </h1>
    );
}
```

O conteúdo da variável `player` será inserido na interface.

Também é possível utilizar expressões:

```tsx
function Score() {
    const points = 10;

    return (
        <p>
            Pontuação: {points + 5}
        </p>
    );
}
```

### 11.4. Renderização condicional

O React permite apresentar elementos de acordo com condições.

Exemplo:

```tsx
function GameStatus() {
    const finished = false;

    return (
        <section>
            {finished ? (
                <p>Partida finalizada.</p>
            ) : (
                <p>Partida em andamento.</p>
            )}
        </section>
    );
}
```

Nesse caso, o conteúdo apresentado depende do valor de `finished`.

### 11.5. Renderização de listas

O método `map()` permite gerar elementos JSX a partir de uma coleção.

Exemplo:

```tsx
function Players() {
    const players = [
        'Jogador A',
        'Jogador B',
        'Jogador C'
    ];

    return (
        <ul>
            {players.map((player) => (
                <li key={player}>
                    {player}
                </li>
            ))}
        </ul>
    );
}
```

O atributo `key` permite que o React identifique os elementos de uma lista durante as atualizações.

Em aplicações reais, é preferível utilizar identificadores estáveis e únicos quando disponíveis.

## 12. Formulários HTML no React

No React, os elementos HTML de formulário podem ser controlados por estados.

Isso permite que o componente acompanhe os valores digitados pelo usuário.

Exemplo:

```tsx
import { useState } from 'react';

function GameForm() {
    const [gameId, setGameId] = useState('');

    function handleSubmit(
        event: React.FormEvent<HTMLFormElement>
    ) {
        event.preventDefault();

        console.log(gameId);
    }

    return (
        <form onSubmit={handleSubmit}>
            <label htmlFor="game-id">
                Identificador da partida
            </label>

            <input
                id="game-id"
                type="text"
                value={gameId}
                onChange={(event) => {
                    setGameId(event.target.value);
                }}
                required
            />

            <button type="submit">
                Participar
            </button>
        </form>
    );
}
```

### 12.1. Entendendo o exemplo

**useState**

```tsx
const [gameId, setGameId] = useState('');
```

Cria um estado para armazenar o identificador da partida.

**value**

```tsx
value={gameId}
```

Define o valor apresentado no campo a partir do estado React.

**onChange**

```tsx
onChange={(event) => {
    setGameId(event.target.value);
}}
```

Captura as alterações realizadas pelo usuário e atualiza o estado.

**onSubmit**

```tsx
onSubmit={handleSubmit}
```

Executa a função quando o formulário é enviado.

**preventDefault**

```tsx
event.preventDefault();
```

Impede o comportamento padrão de envio do formulário, permitindo que o React controle o processamento.

Esse padrão é útil em aplicações SPA, nas quais o envio dos dados normalmente é realizado por uma requisição HTTP.

## 13. Elementos HTML e experiência do usuário

A escolha dos elementos HTML influencia diretamente a experiência do usuário.

A utilização de elementos semânticos e controles apropriados facilita a compreensão da interface e melhora a acessibilidade.

### 13.1. Botões

Um botão deve indicar claramente qual ação será executada.

Exemplo:

```tsx
<button type="submit">
    Criar partida
</button>
```

Evite textos genéricos como "Enviar" quando uma descrição mais específica puder deixar a ação mais clara.

### 13.2. Campos de entrada

Os campos precisam possuir rótulos claros.

Exemplo:

```tsx
<label htmlFor="secret">
    Frase secreta
</label>

<input
    id="secret"
    type="password"
    placeholder="Digite a frase secreta"
/>
```

O `placeholder` funciona como uma orientação complementar, mas não deve substituir o `label`.

### 13.3. Mensagens de feedback

Mensagens devem informar o resultado de uma ação.

Exemplo:

```tsx
<p role="status">
    Partida criada com sucesso!
</p>
```

O atributo `role="status"` permite que tecnologias assistivas reconheçam a região como uma área de status.

Para erros:

```tsx
<p role="alert">
    Não foi possível localizar a partida.
</p>
```

O `role="alert"` identifica uma mensagem importante que deve ser anunciada por tecnologias assistivas.

### 13.4. Acessibilidade

Algumas boas práticas:

- Utilizar títulos em uma hierarquia lógica.
- Associar `label` aos campos.
- Utilizar botões para ações.
- Utilizar links para navegação.
- Fornecer textos alternativos para imagens.
- Manter o foco visível.
- Permitir interação por teclado.
- Evitar depender exclusivamente de cores.
- Utilizar elementos semânticos sempre que possível.

## 14. HTML no frontend do Guess Game

O frontend do Guess Game utiliza React e TypeScript, com os principais componentes organizados em:

```text
frontend/
│
├── public/
│
├── src/
│   ├── index.js
│   ├── App.tsx
│   ├── App.css
│   ├── index.css
│   │
│   └── components/
│       ├── Home.tsx
│       ├── Maker.tsx
│       ├── Breaker.tsx
│       └── Breaker.test.tsx
│
├── Dockerfile
└── default.conf
```

A estrutura HTML da aplicação é construída principalmente dentro dos componentes React.

### 14.1. index.js e o documento HTML

O arquivo `index.js` é responsável por inicializar a aplicação React.

Em projetos React, normalmente existe um documento HTML inicial, localizado em `public/index.html`.

Esse documento fornece o elemento no qual o React monta a aplicação.

Em uma configuração convencional, a estrutura é semelhante a:

```html
<!DOCTYPE html>
<html lang="pt-BR">

<head>
    <meta charset="UTF-8">

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>Guess Game</title>
</head>

<body>
    <noscript>
        É necessário habilitar JavaScript para executar
        esta aplicação.
    </noscript>

    <div id="root"></div>
</body>

</html>
```

O elemento:

```html
<div id="root"></div>
```

representa o ponto de montagem da aplicação React em uma configuração convencional.

O arquivo `index.js` inicializa o React e solicita que o componente principal seja renderizado nesse elemento.

A estrutura exata do `public/index.html` e a forma de inicialização devem ser verificadas no código do projeto.

### 14.2. App.tsx

O arquivo `App.tsx` representa o componente principal.

É nele que a aplicação organiza a composição da interface.

Exemplo didático:

```tsx
function App() {
    return (
        <main>
            <h1>Guess Game</h1>

            <section>
                <h2>Funcionalidades</h2>

                <button>
                    Criar partida
                </button>

                <button>
                    Participar
                </button>
            </section>
        </main>
    );
}

export default App;
```

O exemplo demonstra como elementos HTML podem ser utilizados dentro de JSX para estruturar a interface.

### 14.3. Home.tsx

O componente `Home` está associado à interface inicial do jogo.

Uma estrutura semântica possível seria:

```tsx
function Home() {
    return (
        <main>
            <header>
                <h1>Guess Game</h1>

                <p>
                    Jogo de adivinhação.
                </p>
            </header>

            <section>
                <h2>Começar a jogar</h2>

                <p>
                    Escolha uma das opções disponíveis.
                </p>
            </section>
        </main>
    );
}

export default Home;
```

Esse exemplo ilustra a utilização de `main`, `header` e `section` em uma tela inicial.

### 14.4. Maker.tsx

O componente `Maker` está associado à criação de partidas.

Uma estrutura HTML/JSX possível para essa funcionalidade é:

```tsx
function Maker() {
    return (
        <section>
            <h2>Criar partida</h2>

            <form>
                <label htmlFor="secret">
                    Frase secreta
                </label>

                <input
                    id="secret"
                    type="password"
                    name="secret"
                    required
                />

                <button type="submit">
                    Criar partida
                </button>
            </form>
        </section>
    );
}

export default Maker;
```

Nesse exemplo:

- `section` agrupa a funcionalidade.
- `h2` identifica o título.
- `form` agrupa os campos.
- `label` identifica a informação solicitada.
- `input` permite inserir a frase secreta.
- `button` permite executar a ação.

O exemplo representa uma estrutura didática e não deve ser confundido com o conteúdo literal do `Maker.tsx`.

### 14.5. Breaker.tsx

O componente `Breaker` está associado à participação em uma partida.

Uma estrutura possível seria:

```tsx
function Breaker() {
    return (
        <section>
            <h2>Participar da partida</h2>

            <form>
                <label htmlFor="game-id">
                    Identificador da partida
                </label>

                <input
                    id="game-id"
                    type="text"
                    name="game_id"
                    required
                />

                <label htmlFor="guess">
                    Sua tentativa
                </label>

                <input
                    id="guess"
                    type="text"
                    name="guess"
                    required
                />

                <button type="submit">
                    Enviar tentativa
                </button>
            </form>
        </section>
    );
}

export default Breaker;
```

Esse exemplo apresenta uma possível organização semântica para uma interface de participação.

A implementação efetiva dos campos e suas propriedades deve ser conferida no arquivo original.

### 14.6. Integração com CSS

Os componentes React utilizam propriedades JSX para associar classes CSS aos elementos.

Exemplo:

```tsx
<section className="game-container">
    <h2 className="game-title">
        Criar partida
    </h2>
</section>
```

No CSS:

```css
.game-container {
    padding: 24px;
    border-radius: 8px;
    background-color: #ffffff;
}

.game-title {
    font-size: 24px;
    font-weight: bold;
}
```

No JSX, a propriedade utilizada é `className`, enquanto no HTML tradicional o atributo correspondente é `class`.

## 15. Como o HTML é processado no Guess Game com Docker

O frontend do projeto é construído utilizando um Dockerfile com múltiplos estágios.

O primeiro estágio utiliza Node.js para instalar as dependências e gerar os arquivos estáticos da aplicação.

O segundo estágio utiliza NGINX para disponibilizar esses arquivos ao navegador.

O processo pode ser representado assim:

```mermaid
flowchart TD
    A["Arquivos React, TypeScript e JSX"] --> B["Node.js"]
    B --> C["Instalação de dependências"]
    C --> D["npm run build"]
    D --> E["HTML, CSS e JavaScript gerados"]
    E --> F["Imagem NGINX"]
    F --> G["Arquivos disponibilizados"]
    G --> H["Navegador"]
```

### 15.1. Etapa de desenvolvimento

Durante o desenvolvimento, os componentes são escritos em arquivos `.tsx`.

O código JSX é processado pelas ferramentas de build configuradas no projeto.

### 15.2. Etapa de build

O comando:

```bash
npm run build
```

executa o script de construção configurado no `package.json`.

No ambiente de build, os arquivos TypeScript, JSX, CSS e outros recursos são processados para gerar os arquivos que serão utilizados pelo navegador.

### 15.3. Etapa de publicação

O estágio final do Dockerfile utiliza NGINX para servir o resultado do build.

O navegador recebe os arquivos estáticos e executa a aplicação.

O HTML fornece a estrutura inicial, enquanto o JavaScript gerado inicializa o React e monta a interface.

## 16. Diferença entre HTML, JSX e DOM

Esses três conceitos estão relacionados, mas representam coisas diferentes.

| Conceito | Significado |
|---|---|
| HTML | Linguagem de marcação utilizada para estruturar documentos web |
| JSX | Sintaxe utilizada para descrever interfaces dentro do código React |
| DOM | Representação estruturada do documento que o navegador disponibiliza para manipulação |

### 16.1. HTML

Define a estrutura de um documento.

```html
<h1>Guess Game</h1>
```

### 16.2. JSX

Permite declarar elementos semelhantes ao HTML dentro de um componente.

```tsx
function App() {
    return <h1>Guess Game</h1>;
}
```

### 16.3. DOM

O navegador interpreta o HTML e constrói uma estrutura de objetos que representa os elementos do documento.

O JavaScript pode interagir com essa estrutura.

No React, as atualizações da interface são coordenadas pela biblioteca, que determina quais alterações precisam ser refletidas no DOM.

## 17. Boas práticas de desenvolvimento HTML

Ao desenvolver interfaces web, algumas boas práticas devem ser consideradas.

### 17.1. Utilizar HTML semântico

Prefira elementos que expressem a finalidade do conteúdo.

Por exemplo:

```html
<main>
    <section>
        <h2>Criar partida</h2>
    </section>
</main>
```

Em vez de utilizar apenas elementos genéricos para toda a estrutura.

### 17.2. Separar estrutura, aparência e comportamento

Organize as responsabilidades:

- HTML/JSX: estrutura.
- CSS: aparência.
- JavaScript/TypeScript: comportamento.
- React: composição e atualização da interface.

### 17.3. Identificar corretamente os campos

Utilize `label` associado ao campo correspondente.

```tsx
<label htmlFor="game-id">
    Identificador
</label>

<input id="game-id" type="text" />
```

### 17.4. Utilizar botões corretamente

Utilize `button` para ações e `a` para navegação.

Não utilize links como substitutos de botões quando a intenção for executar uma operação.

### 17.5. Garantir acessibilidade

Considere leitores de tela, navegação por teclado, foco visível e descrições textuais.

### 17.6. Evitar excesso de elementos genéricos

A tag `div` é útil, mas não deve substituir indiscriminadamente elementos semânticos.

### 17.7. Validar os dados

Utilize atributos HTML para validações básicas e implemente validação no frontend e no backend conforme as regras da aplicação.

## 18. Conclusão

HTML é a tecnologia responsável por estruturar o conteúdo das aplicações web.

Ele define os elementos que compõem a interface, enquanto CSS controla sua apresentação e JavaScript permite implementar interações.

No Guess Game, o HTML é utilizado principalmente por meio de JSX nos componentes React escritos em TypeScript.

Os arquivos `App.tsx`, `Home.tsx`, `Maker.tsx` e `Breaker.tsx` organizam a interface da aplicação, utilizando elementos que serão processados durante o build e apresentados pelo navegador.

A compreensão do HTML é fundamental para entender:

- Como os componentes estruturam a interface.
- Como formulários recebem informações dos jogadores.
- Como botões e links permitem interações.
- Como os elementos são associados aos estilos CSS.
- Como React utiliza JSX para construir interfaces.
- Como o navegador apresenta o resultado final da aplicação.

## 19. Referências

- [MDN — HTML: Linguagem de Marcação de Hipertexto](https://developer.mozilla.org/pt-BR/docs/Web/HTML)
- [MDN — Referência de elementos HTML](https://developer.mozilla.org/pt-BR/docs/Web/HTML/Reference/Elements)
- [MDN — Formulários HTML](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Extensions/Forms)
- [WHATWG — HTML Living Standard](https://html.spec.whatwg.org/)
- [React — Escrevendo marcação com JSX](https://react.dev/learn/writing-markup-with-jsx)
- [React — Renderizando componentes](https://react.dev/learn/your-first-component)
- [W3C — Web Accessibility Initiative](https://www.w3.org/WAI/)