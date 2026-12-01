# CSS — Cascading Style Sheets

## 1. O que é CSS?

CSS (*Cascading Style Sheets*), ou Folhas de Estilo em Cascata, é uma linguagem utilizada para definir a apresentação visual de documentos HTML.

Enquanto o HTML define a estrutura e o significado dos elementos de uma página, o CSS determina como esses elementos serão exibidos para o usuário.

Com CSS é possível controlar:

- Cores de textos, fundos, bordas e elementos.
- Tipografia, tamanhos e estilos de fontes.
- Largura, altura, margens e espaçamentos.
- Posicionamento e alinhamento dos elementos.
- Organização de layouts com Flexbox e CSS Grid.
- Aparência de botões, formulários e cartões.
- Animações, transições e efeitos visuais.
- Adaptação da interface para diferentes tamanhos de tela.
- Estados visuais de interação, como `hover`, `focus` e `disabled`.

No frontend do Guess Game, o CSS é responsável pela apresentação visual da aplicação React, permitindo que as páginas e os componentes tenham uma interface organizada, consistente e adequada à interação com o jogo.

## 2. Relação entre HTML, CSS e JavaScript

As três tecnologias possuem responsabilidades diferentes e complementares.

| Tecnologia | Responsabilidade | Exemplo no Guess Game |
|---|---|---|
| HTML | Estrutura e conteúdo | Campos, botões, títulos e formulários |
| CSS | Aparência e layout | Cores, dimensões, espaçamentos e responsividade |
| JavaScript | Comportamento e lógica | Eventos, validações e atualização da interface |
| React | Construção da interface por componentes | `Home`, `Maker` e `Breaker` |

Em uma aplicação React com TypeScript, os elementos da interface são geralmente declarados utilizando JSX ou TSX. O CSS é aplicado a esses elementos por meio de classes, identificadores ou seletores.

Exemplo conceitual:

```tsx
function Home() {
  return (
    <main className="home">
      <h1>Guess Game</h1>
      <p>Bem-vindo ao jogo de adivinhação!</p>
      <button className="primary-button">
        Iniciar jogo
      </button>
    </main>
  );
}
```

O CSS correspondente:

```css
.home {
  max-width: 800px;
  margin: 0 auto;
  padding: 32px;
  text-align: center;
}

.home h1 {
  font-size: 2rem;
  color: #243f52;
}

.primary-button {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  background-color: #20569a;
  color: white;
  cursor: pointer;
}
```

Nesse exemplo:

- O React define os elementos que serão renderizados.
- `className` associa os elementos às classes CSS.
- O CSS define a aparência dessas classes.
- O navegador interpreta o HTML resultante e aplica as regras de estilo.

**Observação:** o exemplo é ilustrativo e não representa necessariamente o conteúdo literal dos componentes do projeto.

## 3. Como funciona o CSS?

O CSS funciona por meio de regras de estilo. Cada regra identifica os elementos que devem receber determinada formatação e define as propriedades visuais correspondentes.

Uma regra CSS possui três partes principais:

```css
seletor {
  propriedade: valor;
}
```

Exemplo:

```css
h1 {
  color: blue;
  font-size: 32px;
}
```

Nesse caso:

- `h1`: seletor que identifica os elementos.
- `color`: propriedade que define a cor do texto.
- `blue`: valor atribuído à propriedade.
- `font-size`: propriedade que define o tamanho da fonte.
- `32px`: valor definido para o tamanho.

Uma folha CSS pode conter dezenas ou centenas de regras, organizadas por componentes, páginas ou funcionalidades.

## 4. Como adicionar CSS ao frontend React?

Existem diferentes maneiras de aplicar CSS em uma aplicação web.

### 4.1. CSS externo

É a abordagem tradicional: as regras ficam em arquivos `.css` separados do código dos componentes.

Exemplo de estrutura do frontend do Guess Game:

```text
frontend/
└── src/
    ├── App.tsx
    ├── App.css
    ├── index.css
    ├── index.js
    └── components/
        ├── Home.tsx
        ├── Maker.tsx
        └── Breaker.tsx
```

O arquivo `App.css` pode concentrar estilos associados ao componente principal da aplicação.

O arquivo `index.css` pode concentrar estilos globais, aplicáveis à página como um todo.

Para utilizar um arquivo CSS em um componente React, basta importá-lo:

```tsx
import './App.css';

function App() {
  return (
    <div className="app-container">
      <h1>Guess Game</h1>
    </div>
  );
}

export default App;
```

A instrução `import './App.css'` faz com que o bundler utilizado pelo projeto inclua as regras CSS no pacote da aplicação.

### 4.2. CSS global

O CSS global define regras que podem afetar diferentes componentes e páginas.

É comum utilizá-lo para configurar:

- Estilos gerais do documento.
- Fonte padrão.
- Cor de fundo.
- Margens e espaçamentos iniciais.
- Comportamento padrão dos elementos.
- Regras comuns de acessibilidade e responsividade.

Exemplo didático de `index.css`:

```css
* {
  box-sizing: border-box;
}

html,
body {
  margin: 0;
  min-height: 100%;
}

body {
  font-family: Arial, sans-serif;
  background-color: #f5f7fa;
  color: #243f52;
}

button,
input,
select,
textarea {
  font: inherit;
}
```

O seletor `*` aplica a regra a todos os elementos. A propriedade `box-sizing: border-box` facilita o controle das dimensões, pois inclui padding e borda no cálculo da largura e altura.

### 4.3. CSS associado a componentes

Também é possível organizar estilos por componente.

Por exemplo, um componente `Home.tsx` pode utilizar um arquivo `Home.css`.

```text
components/
├── Home.tsx
├── Home.css
├── Maker.tsx
├── Maker.css
├── Breaker.tsx
└── Breaker.css
```

No componente:

```tsx
import './Home.css';

function Home() {
  return (
    <main className="home">
      <h1>Guess Game</h1>
    </main>
  );
}
```

No arquivo `Home.css`:

```css
.home {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 24px;
}
```

Essa organização ajuda a manter os estilos próximos aos componentes que os utilizam.

Entretanto, arquivos CSS convencionais não possuem isolamento automático de escopo. Uma classe chamada `.home` pode afetar outros elementos que utilizem o mesmo nome. Para projetos maiores, CSS Modules ou convenções de nomenclatura podem ajudar a evitar conflitos.

## 5. Seletores CSS

Os seletores determinam quais elementos HTML receberão as regras de estilo.

### 5.1. Seletor de elemento

Seleciona todos os elementos de determinado tipo.

```css
h1 {
  color: #20569a;
}

p {
  font-size: 16px;
}

button {
  cursor: pointer;
}
```

### 5.2. Seletor de classe

Seleciona elementos que possuem determinada classe.

```css
.game-container {
  width: 100%;
  max-width: 700px;
  margin: 0 auto;
}

.primary-button {
  background-color: #20569a;
  color: white;
}
```

No JSX:

```tsx
<div className="game-container">
  <button className="primary-button">
    Jogar
  </button>
</div>
```

A classe é definida no atributo `className`, e não `class`, porque JSX utiliza a propriedade `className` para associar classes aos elementos.

### 5.3. Seletor de identificador

Seleciona um elemento pelo atributo `id`.

```css
#game-title {
  color: #243f52;
  text-align: center;
}
```

No JSX:

```tsx
<h1 id="game-title">Guess Game</h1>
```

IDs devem ser únicos dentro do documento. Para estilos reutilizáveis, normalmente é melhor utilizar classes.

### 5.4. Seletor descendente

Seleciona elementos que estejam dentro de outros elementos.

```css
.game-container button {
  padding: 12px;
}
```

A regra aplica-se aos botões que estejam dentro de elementos com a classe `game-container`.

### 5.5. Seletor de filho direto

Seleciona somente os elementos que são filhos diretos de outro elemento.

```css
.game-container > h1 {
  margin-bottom: 20px;
}
```

### 5.6. Seletores de atributos

Permitem selecionar elementos de acordo com seus atributos.

```css
input[type="text"] {
  border: 1px solid #ccc;
  padding: 10px;
}

button[disabled] {
  opacity: 0.5;
}
```

## 6. Cascata, especificidade e herança

A palavra *Cascading* em CSS está relacionada à maneira como o navegador resolve conflitos entre diferentes regras de estilo.

Quando várias regras tentam definir a mesma propriedade de um elemento, o navegador considera fatores como origem, importância, especificidade e ordem das declarações.

### 6.1. Ordem das regras

Quando duas regras possuem a mesma origem, importância e especificidade, a declaração posterior normalmente prevalece.

```css
button {
  background-color: blue;
}

button {
  background-color: green;
}
```

Nesse caso, o botão ficará verde.

### 6.2. Especificidade

A especificidade representa a prioridade de um seletor em relação a outro.

De forma simplificada:

| Seletor | Especificidade relativa |
|---|---|
| `button` | Baixa |
| `.primary-button` | Média |
| `#main-button` | Alta |
| Estilo inline | Geralmente maior que os seletores anteriores |

Exemplo:

```css
button {
  color: black;
}

.primary-button {
  color: blue;
}

#main-button {
  color: green;
}
```

Um botão que possua simultaneamente as três correspondências ficará verde, desde que não exista outra declaração de maior prioridade.

### 6.3. Herança

Algumas propriedades podem ser herdadas pelos elementos filhos.

Exemplo:

```css
body {
  color: #243f52;
  font-family: Arial, sans-serif;
}
```

Os elementos internos normalmente herdarão a cor e a família tipográfica, caso não possuam valores próprios.

Nem todas as propriedades são herdadas. Por exemplo, `margin`, `padding` e `border` não são herdadas automaticamente.

### 6.4. !important

A declaração `!important` aumenta a prioridade de uma declaração dentro da sua origem e camada de cascata.

```css
button {
  color: white !important;
}
```

Seu uso deve ser evitado sempre que possível, pois dificulta a manutenção e a sobrescrita dos estilos.

## 7. Principais propriedades CSS

### 7.1. Cores

A propriedade `color` define a cor do texto.

A propriedade `background-color` define a cor de fundo.

```css
.game-title {
  color: #243f52;
  background-color: #dff3f7;
}
```

As cores podem ser representadas por diferentes formatos:

```css
.example {
  color: red;
  background-color: #20569a;
  border-color: rgb(65, 187, 208);
}
```

Formatos comuns:

- Nome de cor: `red`, `blue`, `white`.
- HEX: `#20569a`.
- RGB: `rgb(32, 86, 154)`.
- RGBA: `rgba(32, 86, 154, 0.5)`.
- HSL: `hsl(210, 65%, 36%)`.

### 7.2. Tipografia

As propriedades tipográficas controlam a apresentação dos textos.

```css
.game-title {
  font-family: Arial, sans-serif;
  font-size: 32px;
  font-weight: 700;
  font-style: normal;
  line-height: 1.4;
  text-align: center;
}
```

| Propriedade | Finalidade |
|---|---|
| `font-family` | Família da fonte |
| `font-size` | Tamanho do texto |
| `font-weight` | Espessura da fonte |
| `font-style` | Estilo normal ou itálico |
| `line-height` | Altura da linha |
| `text-align` | Alinhamento horizontal |
| `text-decoration` | Decoração do texto |
| `letter-spacing` | Espaçamento entre letras |

### 7.3. Dimensões

As propriedades `width` e `height` definem largura e altura.

```css
.game-container {
  width: 100%;
  max-width: 800px;
  min-height: 400px;
  margin: 0 auto;
}
```

Outras propriedades importantes:

- `min-width`: largura mínima.
- `max-width`: largura máxima.
- `min-height`: altura mínima.
- `max-height`: altura máxima.

Unidades comuns:

| Unidade | Significado |
|---|---|
| `px` | Pixels CSS |
| `%` | Percentual em relação ao contexto de referência |
| `em` | Unidade relativa ao tamanho da fonte do elemento |
| `rem` | Unidade relativa ao tamanho da fonte do elemento raiz |
| `vw` | Percentual da largura da viewport |
| `vh` | Percentual da altura da viewport |

Para interfaces responsivas, é comum combinar `width: 100%` com `max-width`.

### 7.4. Margens e espaçamentos

O CSS possui propriedades para controlar os espaços externos e internos dos elementos.

- `margin`: espaço externo.
- `padding`: espaço interno.
- `border`: borda do elemento.

Exemplo:

```css
.game-card {
  margin: 20px;
  padding: 24px;
  border: 1px solid #d3e8ef;
}
```

É possível configurar cada lado individualmente:

```css
.game-card {
  margin-top: 20px;
  margin-right: 16px;
  margin-bottom: 20px;
  margin-left: 16px;
}
```

Ou utilizar a forma abreviada:

```css
.game-card {
  margin: 20px 16px;
  padding: 12px 20px;
}
```

### 7.5. Bordas e arredondamento

```css
.game-card {
  border: 1px solid #d3e8ef;
  border-radius: 12px;
}
```

Propriedades principais:

- `border-width`: espessura.
- `border-style`: tipo de borda.
- `border-color`: cor.
- `border-radius`: arredondamento dos cantos.

### 7.6. Sombras

A propriedade `box-shadow` cria sombras ao redor dos elementos.

```css
.game-card {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.12);
}
```

A sombra ajuda a destacar cartões, caixas de conteúdo e outros elementos da interface.

### 7.7. Opacidade

A propriedade `opacity` controla a transparência de um elemento.

```css
.disabled-button {
  opacity: 0.5;
}
```

O valor varia de `0` (totalmente transparente) a `1` (totalmente opaco).

A propriedade afeta o elemento inteiro, incluindo seus descendentes.

## 8. Layout com CSS

O CSS oferece diferentes mecanismos para organizar elementos na página.

### 8.1. Display

A propriedade `display` define como um elemento participa do layout.

Valores comuns:

| Valor | Comportamento |
|---|---|
| `block` | Ocupa uma linha e permite controlar suas dimensões |
| `inline` | Participa do fluxo de texto |
| `inline-block` | Combina características de inline e block |
| `flex` | Ativa o layout Flexbox |
| `grid` | Ativa o layout CSS Grid |
| `none` | Não exibe o elemento |

Exemplo:

```css
.game-container {
  display: block;
}
```

### 8.2. Flexbox

Flexbox é um modelo de layout utilizado para organizar elementos em uma dimensão: linha ou coluna.

É especialmente útil para centralizar elementos, distribuir botões e organizar áreas de uma interface.

```css
.game-actions {
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 16px;
}
```

Principais propriedades:

| Propriedade | Finalidade |
|---|---|
| `display: flex` | Ativa o Flexbox |
| `flex-direction` | Define linha ou coluna |
| `justify-content` | Distribui elementos no eixo principal |
| `align-items` | Alinha elementos no eixo transversal |
| `flex-wrap` | Permite quebra de linha |
| `gap` | Define espaçamento entre itens |
| `flex` | Controla crescimento, redução e tamanho-base |

Exemplo com botões do jogo:

```tsx
<div className="game-actions">
  <button>Iniciar</button>
  <button>Voltar</button>
</div>
```

```css
.game-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
}
```

### 8.3. CSS Grid

CSS Grid permite organizar elementos em linhas e colunas.

```css
.game-layout {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}
```

A propriedade `grid-template-columns` define as colunas.

Exemplo com duas áreas:

```tsx
<div className="game-layout">
  <section className="game-instructions">
    Instruções
  </section>

  <section className="game-panel">
    Área do jogo
  </section>
</div>
```

```css
.game-layout {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 24px;
}
```

Nesse exemplo, a segunda coluna ocupa o dobro do espaço disponível em relação à primeira.

### 8.4. Position

A propriedade `position` controla o posicionamento dos elementos.

Valores principais:

- `static`: posicionamento padrão.
- `relative`: permite deslocar o elemento em relação à sua posição original.
- `absolute`: posiciona o elemento em relação ao ancestral posicionado mais próximo.
- `fixed`: posiciona em relação à viewport.
- `sticky`: combina comportamento relativo e fixo conforme a rolagem.

Exemplo:

```css
.game-notification {
  position: relative;
}
```

O uso de `position` deve considerar o contexto de posicionamento e o fluxo normal do documento.

## 9. Formulários e campos de entrada

O Guess Game possui funcionalidades que envolvem interação com o usuário. Em interfaces desse tipo, os formulários e campos de entrada precisam apresentar boa legibilidade e indicar claramente os estados de interação.

Exemplo didático de campo:

```tsx
<div className="form-group">
  <label htmlFor="game-password">
    Senha do jogo
  </label>

  <input
    id="game-password"
    type="password"
    className="form-input"
    placeholder="Digite a senha"
  />
</div>
```

CSS correspondente:

```css
.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-input {
  width: 100%;
  padding: 12px;
  border: 1px solid #b8cbd4;
  border-radius: 6px;
  background-color: white;
  color: #243f52;
}
```

### 9.1. Estados dos campos

O CSS permite configurar diferentes estados dos elementos.

```css
.form-input:focus {
  outline: 2px solid #20569a;
  outline-offset: 2px;
}

.form-input:disabled {
  background-color: #eeeeee;
  cursor: not-allowed;
}

.form-input:invalid {
  border-color: #d32f2f;
}
```

Esses estados ajudam o usuário a compreender o que está acontecendo durante a interação.

### 9.2. Botões

Botões são elementos fundamentais para as ações do jogo.

```css
.primary-button {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  background-color: #20569a;
  color: white;
  font-weight: 700;
  cursor: pointer;
  transition: background-color 150ms ease;
}

.primary-button:hover {
  background-color: #174477;
}

.primary-button:focus-visible {
  outline: 3px solid #41bbd0;
  outline-offset: 3px;
}

.primary-button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
```

É importante que o estado visual de um botão desabilitado corresponda ao estado funcional do próprio elemento. CSS não impede, por si só, a execução de uma ação.

## 10. Pseudo-classes e pseudo-elementos

### 10.1. Pseudo-classes

Pseudo-classes selecionam elementos em determinado estado ou posição.

| Pseudo-classe | Finalidade |
|---|---|
| `:hover` | Mouse sobre o elemento |
| `:focus` | Elemento em foco |
| `:focus-visible` | Foco com indicação visual apropriada |
| `:active` | Elemento durante a ativação |
| `:disabled` | Elemento desabilitado |
| `:checked` | Campo marcado |
| `:first-child` | Primeiro filho |
| `:last-child` | Último filho |
| `:nth-child()` | Seleção por posição |

Exemplo:

```css
.game-actions button:hover {
  transform: translateY(-2px);
}

.game-actions button:active {
  transform: scale(0.98);
}
```

### 10.2. Pseudo-elementos

Pseudo-elementos permitem estilizar partes específicas ou inserir conteúdo visual.

```css
.game-title::after {
  content: "";
  display: block;
  width: 80px;
  height: 3px;
  margin: 10px auto;
  background-color: #41bbd0;
}
```

Pseudo-elementos comuns:

- `::before`: insere conteúdo antes do conteúdo do elemento.
- `::after`: insere conteúdo depois.
- `::placeholder`: estiliza o texto de orientação dos campos.
- `::first-letter`: seleciona a primeira letra.
- `::selection`: estiliza o texto selecionado.

## 11. Transições e animações

### 11.1. Transitions

A propriedade `transition` cria uma mudança gradual entre estados de estilo.

```css
.primary-button {
  background-color: #20569a;
  transition: background-color 200ms ease,
              transform 200ms ease;
}

.primary-button:hover {
  background-color: #174477;
  transform: translateY(-2px);
}
```

### 11.2. Animations

As animações permitem criar sequências de mudanças visuais utilizando `@keyframes`.

```css
@keyframes appear {
  from {
    opacity: 0;
    transform: translateY(10px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.game-card {
  animation: appear 300ms ease-out;
}
```

É recomendável evitar animações excessivas e respeitar a preferência do usuário por movimento reduzido.

```css
@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}
```

## 12. Responsividade com Media Queries

Uma interface responsiva adapta seu layout a diferentes dimensões de tela, como computadores, tablets e celulares.

As media queries permitem aplicar regras CSS somente quando determinadas condições são atendidas.

Exemplo:

```css
.game-container {
  width: 90%;
  max-width: 800px;
  margin: 0 auto;
}

@media (max-width: 768px) {
  .game-layout {
    grid-template-columns: 1fr;
  }

  .game-actions {
    flex-direction: column;
  }
}

@media (max-width: 480px) {
  .game-container {
    width: 95%;
    padding: 12px;
  }

  .game-title {
    font-size: 24px;
  }
}
```

Nesse exemplo:

- Em telas maiores, o layout pode apresentar duas colunas.
- Abaixo de 768 pixels, as áreas passam a ser empilhadas.
- Em telas menores que 480 pixels, os espaçamentos e a tipografia são reduzidos.

Os valores utilizados são exemplos de breakpoints, não necessariamente os valores adotados no Guess Game.

### 12.1. Abordagem mobile-first

Uma estratégia comum é desenvolver primeiro para telas pequenas e depois adicionar adaptações para telas maiores.

```css
.game-layout {
  display: grid;
  grid-template-columns: 1fr;
  gap: 16px;
}

@media (min-width: 768px) {
  .game-layout {
    grid-template-columns: 1fr 1fr;
  }
}
```

Essa abordagem facilita a construção de interfaces que funcionam bem em dispositivos móveis.

## 13. Variáveis CSS

As variáveis CSS permitem armazenar valores reutilizáveis, como cores, espaçamentos e dimensões.

São declaradas utilizando a sintaxe `--nome-da-variavel` e acessadas com `var()`.

```css
:root {
  --primary-color: #20569a;
  --secondary-color: #41bbd0;
  --text-color: #243f52;
  --background-color: #f0f8fc;
  --border-radius: 8px;
  --spacing: 16px;
}
```

Utilização:

```css
.game-card {
  padding: var(--spacing);
  color: var(--text-color);
  background-color: var(--background-color);
  border-radius: var(--border-radius);
}

.primary-button {
  background-color: var(--primary-color);
}
```

Vantagens:

- Centralização da identidade visual.
- Reutilização de valores.
- Facilidade para alterar o tema.
- Redução de valores repetidos.
- Maior consistência entre componentes.

## 14. Integração do CSS com React e TypeScript

Em aplicações React, o CSS é aplicado aos elementos produzidos pelos componentes.

O React utiliza JSX/TSX para declarar a interface, enquanto as folhas CSS controlam a apresentação.

### 14.1. className

A forma mais comum de associar uma classe CSS a um elemento é utilizar `className`.

```tsx
function GamePanel() {
  return (
    <section className="game-panel">
      <h2>Área do jogo</h2>
    </section>
  );
}
```

```css
.game-panel {
  padding: 24px;
  border-radius: 8px;
  background-color: white;
}
```

### 14.2. Classes condicionais

O React permite alterar as classes conforme o estado do componente.

Exemplo didático:

```tsx
type GameStatus = 'waiting' | 'playing' | 'finished';

function Status({ status }: { status: GameStatus }) {
  return (
    <span className={`status status-${status}`}>
      {status}
    </span>
  );
}
```

```css
.status {
  padding: 6px 12px;
  border-radius: 6px;
  font-weight: 700;
}

.status-waiting {
  background-color: #eeeeee;
}

.status-playing {
  background-color: #dff3f7;
}

.status-finished {
  background-color: #d8f0df;
}
```

Assim, a apresentação visual acompanha o estado lógico do componente.

### 14.3. Estilos inline

Também é possível definir estilos diretamente no JSX por meio da propriedade `style`.

```tsx
function GameTitle() {
  return (
    <h1 style={{ color: '#20569a', fontSize: '32px' }}>
      Guess Game
    </h1>
  );
}
```

No React, o valor de `style` é um objeto JavaScript:

- Os nomes das propriedades CSS são escritos em camelCase.
- Os valores são strings ou números, conforme a propriedade.
- Propriedades como `backgroundColor` substituem `background-color`.

Embora seja útil para valores dinâmicos, o CSS externo costuma ser mais adequado para organizar estilos reutilizáveis.

## 15. Organização do CSS no Guess Game

A estrutura conhecida do frontend do projeto contém os seguintes arquivos:

```text
frontend/
└── src/
    ├── App.tsx
    ├── App.css
    ├── index.css
    ├── index.js
    └── components/
        ├── Home.tsx
        ├── Maker.tsx
        └── Breaker.tsx
```

A partir dessa estrutura, é possível identificar os pontos de integração:

| Arquivo | Responsabilidade na interface |
|---|---|
| `index.js` | Ponto de entrada da aplicação React |
| `App.tsx` | Componente principal da aplicação |
| `App.css` | Folha de estilos associada ao componente principal |
| `index.css` | Folha de estilos globais, caso importada pelo ponto de entrada |
| `Home.tsx` | Componente da página inicial |
| `Maker.tsx` | Componente relacionado à funcionalidade Maker |
| `Breaker.tsx` | Componente relacionado à funcionalidade Breaker |

A presença de um arquivo na estrutura não garante que ele esteja sendo utilizado: para confirmar a aplicação dos estilos, é necessário verificar os imports nos arquivos TSX e no ponto de entrada.

### 15.1. App.css

O arquivo `App.css` é o local identificado na estrutura do projeto para estilos associados ao componente principal.

Pode concentrar regras para:

- Estrutura geral da aplicação.
- Contêineres principais.
- Organização visual das páginas.
- Elementos compartilhados.
- Componentes de layout.

Exemplo didático:

```css
.app-container {
  width: 100%;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-content {
  width: 100%;
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}
```

### 15.2. index.css

O arquivo `index.css` é identificado como folha de estilos global na estrutura do frontend.

Pode ser utilizado para:

- Remover margens padrão do navegador.
- Definir a fonte padrão.
- Estabelecer cores globais.
- Configurar o box model.
- Definir estilos básicos de formulários e botões.

Exemplo didático:

```css
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: Arial, sans-serif;
  color: #243f52;
}
```

### 15.3. Estilos dos componentes do jogo

Os componentes `Home`, `Maker` e `Breaker` representam partes diferentes da interface.

Uma organização possível é utilizar classes que descrevam a finalidade dos elementos.

Exemplo didático para uma área de jogo:

```tsx
function GameArea() {
  return (
    <section className="game-area">
      <h2 className="game-area__title">
        Adivinhe a senha
      </h2>

      <input
        className="game-area__input"
        type="text"
        placeholder="Digite sua tentativa"
      />

      <button className="game-area__button">
        Enviar tentativa
      </button>
    </section>
  );
}
```

```css
.game-area {
  display: flex;
  flex-direction: column;
  gap: 16px;
  max-width: 500px;
  padding: 24px;
  border: 1px solid #d3e8ef;
  border-radius: 10px;
  background-color: white;
}

.game-area__title {
  margin: 0;
  color: #243f52;
}

.game-area__input {
  width: 100%;
  padding: 12px;
  border: 1px solid #b8cbd4;
  border-radius: 6px;
}

.game-area__button {
  padding: 12px;
  border: 0;
  border-radius: 6px;
  background-color: #20569a;
  color: white;
  cursor: pointer;
}
```

Esse padrão de nomenclatura utiliza o conceito BEM (*Block, Element, Modifier*) de forma simplificada:

- `game-area`: bloco principal.
- `game-area__title`: elemento pertencente ao bloco.
- `game-area__input`: campo pertencente ao bloco.
- `game-area__button`: botão pertencente ao bloco.

O objetivo é facilitar a identificação dos estilos e reduzir conflitos de nomenclatura.

## 16. CSS e a experiência do usuário (UX)

O CSS influencia diretamente a experiência de utilização da aplicação.

No Guess Game, uma interface bem organizada deve ajudar o usuário a compreender as informações e identificar as ações disponíveis.

Algumas práticas importantes:

### 16.1. Hierarquia visual

Títulos, subtítulos, mensagens e botões devem possuir diferenças visuais que indiquem sua importância.

### 16.2. Consistência

Botões com a mesma finalidade devem apresentar aparência semelhante. Campos e mensagens também devem seguir padrões visuais consistentes.

### 16.3. Feedback visual

O usuário deve conseguir perceber quando um botão está sob o cursor, quando um campo está em foco e quando uma ação está indisponível.

### 16.4. Responsividade

A interface deve continuar utilizável em telas menores, evitando textos cortados, botões inacessíveis e rolagem horizontal desnecessária.

### 16.5. Acessibilidade

O contraste entre texto e fundo deve ser adequado. Elementos interativos precisam apresentar foco visível e os campos devem possuir rótulos compreensíveis.

O CSS contribui para a acessibilidade visual, mas não substitui a estrutura semântica do HTML nem os atributos acessíveis dos componentes.

## 17. Depuração e inspeção de CSS

O navegador oferece ferramentas para inspecionar os estilos aplicados aos elementos.

No Google Chrome:

1. Abra a aplicação.
2. Pressione `F12` ou `Ctrl + Shift + I`.
3. Acesse a aba **Elements**.
4. Selecione o elemento desejado.
5. Consulte a seção **Styles**.
6. Verifique quais regras estão sendo aplicadas e quais foram sobrescritas.
7. Consulte **Computed** para visualizar os valores finais calculados pelo navegador.

Essa inspeção ajuda a identificar problemas como:

- Classes CSS não aplicadas.
- Seletores incorretos.
- Conflitos de especificidade.
- Propriedades sobrescritas.
- Dimensões inesperadas.
- Problemas de responsividade.

Também é possível testar temporariamente alterações diretamente nas ferramentas do navegador, sem modificar os arquivos do projeto.

## 18. Boas práticas de desenvolvimento CSS

- Organizar os estilos por responsabilidade.
- Utilizar nomes de classes descritivos.
- Evitar seletores excessivamente específicos.
- Reutilizar variáveis CSS para cores e espaçamentos.
- Evitar o uso desnecessário de `!important`.
- Priorizar layouts flexíveis em vez de dimensões fixas.
- Utilizar Flexbox e Grid conforme a necessidade.
- Desenvolver e testar a responsividade.
- Manter estados visuais de foco e interação.
- Evitar duplicação de regras.
- Remover estilos que não são utilizados.
- Verificar o contraste e a acessibilidade.
- Testar em navegadores e tamanhos de tela diferentes.

## 19. CSS no processo de build e execução com Docker

No frontend do Guess Game, o CSS faz parte do processo de compilação da aplicação React.

O `frontend/Dockerfile` utiliza uma estratégia de múltiplos estágios:

1. O estágio de build utiliza a imagem Node.js.
2. As dependências são instaladas com `npm ci`.
3. O código React, TypeScript, JavaScript e CSS é processado pelo comando de build.
4. Os arquivos finais da aplicação são gerados no diretório `build`.
5. O estágio final utiliza NGINX para servir os arquivos estáticos.

O CSS importado pelos componentes é processado durante o build e incluído nos recursos gerados para o navegador.

Fluxo simplificado:

```text
Arquivos TSX e CSS
        |
        v
     npm ci
        |
        v
    npm run build
        |
        v
  Diretório /app/build
        |
        v
  Imagem final NGINX
        |
        v
  Navegador do usuário
```

Isso significa que o navegador não precisa executar o processo de compilação do React. Ele recebe os arquivos finais gerados pelo build.

No projeto, o container NGINX do frontend serve a aplicação pela porta interna 80, publicada no host pela porta 8080, conforme a configuração conhecida do Docker Compose.

## 20. Resumo

CSS é a tecnologia responsável pela apresentação visual das páginas web. Em conjunto com HTML e React, permite construir interfaces organizadas, interativas e responsivas.

No Guess Game, os arquivos `App.css` e `index.css` fazem parte da estrutura do frontend e representam pontos de organização dos estilos da aplicação.

Os principais conceitos abordados neste documento são:

- Sintaxe e seletores CSS.
- Cascata, especificidade e herança.
- Cores, tipografia, dimensões e espaçamentos.
- Flexbox e CSS Grid.
- Formulários e botões.
- Pseudo-classes e pseudo-elementos.
- Transições e animações.
- Responsividade e media queries.
- Variáveis CSS.
- Integração com React e TypeScript.
- Organização dos estilos no frontend.
- Build e execução com Docker e NGINX.

## 21. Referências

- [MDN Web Docs — CSS](https://developer.mozilla.org/pt-BR/docs/Web/CSS)
- [MDN — CSS: Primeiros passos](https://developer.mozilla.org/pt-BR/docs/Learn_web_development/Core/Styling_basics)
- [MDN — Seletores CSS](https://developer.mozilla.org/pt-BR/docs/Web/CSS/CSS_selectors)
- [MDN — Flexbox](https://developer.mozilla.org/pt-BR/docs/Web/CSS/CSS_flexible_box_layout)
- [MDN — CSS Grid](https://developer.mozilla.org/pt-BR/docs/Web/CSS/CSS_grid_layout)
- [MDN — Media Queries](https://developer.mozilla.org/pt-BR/docs/Web/CSS/CSS_media_queries)
- [React — Importando e exportando componentes](https://react.dev/learn/importing-and-exporting-components)
- [React — Escrevendo marcação com JSX](https://react.dev/learn/writing-markup-with-jsx)