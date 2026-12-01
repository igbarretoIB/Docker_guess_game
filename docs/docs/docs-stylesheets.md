# CSS na documentação MkDocs

## 1. Introdução ao CSS

CSS (*Cascading Style Sheets*), ou Folhas de Estilo em Cascata, é uma linguagem utilizada para definir a apresentação visual de documentos HTML.

Enquanto o HTML determina a estrutura e o significado dos elementos de uma página, o CSS define como esses elementos serão apresentados ao usuário.

Em uma aplicação web, podemos compreender a relação entre as três principais tecnologias da seguinte maneira:

| Tecnologia | Responsabilidade | Exemplo |
|---|---|---|
| HTML | Estrutura e conteúdo | Títulos, parágrafos, tabelas e botões |
| CSS | Apresentação visual | Cores, fontes, espaçamentos e posicionamento |
| JavaScript | Comportamento e interatividade | Eventos, manipulação do DOM e interações |

Por exemplo, considere um título HTML:

```html
<h1>Documentação do projeto</h1>
```

Sem uma regra CSS personalizada, sua aparência será determinada pelos estilos padrão do navegador ou pelos estilos aplicados pelo tema utilizado.

Podemos personalizar sua apresentação:

```css
h1 {
    color: #238da5;
    font-size: 2rem;
    font-weight: 750;
    border-bottom: 3px solid #41bbd0;
}
```

Nesse exemplo:

- `color` define a cor do texto.
- `font-size` determina o tamanho da fonte.
- `font-weight` define a espessura da fonte.
- `border-bottom` adiciona uma borda inferior.

O resultado é um título com identidade visual própria, sem alterar o conteúdo HTML.

## 2. Para que serve o CSS?

O CSS permite controlar praticamente todos os aspectos visuais de uma interface web.

Entre suas principais funcionalidades estão:

### 2.1. Cores e identidade visual

Define as cores de fundo, textos, bordas, links e elementos interativos.

```css
body {
    color: #243f52;
    background: #f0f8fc;
}
```

### 2.2. Tipografia

Controla o tamanho, a família, o peso e o espaçamento dos textos.

```css
h1 {
    font-size: 2rem;
    font-weight: 700;
}
```

### 2.3. Espaçamento e dimensões

Controla margens, preenchimentos internos, largura e altura dos elementos.

```css
.card {
    width: 100%;
    margin: 1rem 0;
    padding: 1.5rem;
}
```

### 2.4. Layout e posicionamento

Organiza os elementos na página utilizando recursos como Flexbox e CSS Grid.

Exemplo com Flexbox:

```css
.container {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
}
```

Exemplo com Grid:

```css
.container {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: 1rem;
}
```

### 2.5. Estados interativos

Permite modificar a aparência dos elementos conforme a interação do usuário.

```css
button:hover {
    background: #20569a;
    color: #ffffff;
}
```

Nesse caso, `:hover` é uma pseudoclasse que aplica o estilo quando o ponteiro do mouse está sobre o botão.

Outros exemplos importantes são:

- `:focus`: elemento que recebeu foco.
- `:focus-visible`: elemento com foco que deve receber indicação visual de acessibilidade.
- `:active`: elemento durante sua ativação.
- `::backdrop`: área de fundo de um elemento `<dialog>` exibido como modal.

### 2.6. Responsividade

Permite adaptar a apresentação da página a diferentes tamanhos de tela.

```css
@media (max-width: 720px) {
    .container {
        display: block;
    }
}
```

A regra `@media` permite aplicar estilos somente quando determinadas condições são atendidas, como uma largura máxima de tela.

---

## 3. Como o CSS é configurado e integrado ao MkDocs?

O MkDocs utiliza arquivos Markdown como fonte do conteúdo e um tema para gerar as páginas HTML da documentação.

O tema Material for MkDocs disponibiliza uma estrutura visual própria, com:

- Cabeçalho;
- Menu de navegação;
- Barra de pesquisa;
- Navegação lateral;
- Área de conteúdo;
- Tabelas;
- Blocos de código;
- Avisos e notificações.

O MkDocs possibilita adicionar arquivos CSS próprios por meio da configuração `extra_css`.

### 3.1. Organização dos arquivos

A estrutura real dos arquivos relevantes do projeto é:

```text
docs/
├── javascripts/
│   ├── architecture-viewer.js
│   └── mermaid-init.js
│
├── stylesheets/
│   ├── architecture-viewer.css
│   └── puc-minas.css
│
├── docs/
│   └── docs-stylesheets.md
│
└── mkdocs.yml
```

Nessa organização:

- `stylesheets/` armazena os arquivos CSS personalizados.
- `javascripts/` armazena os scripts JavaScript.
- `mkdocs.yml` centraliza as configurações do MkDocs.
- `docs/` contém as páginas Markdown da documentação.

### 3.2. Configuração dos arquivos CSS

A integração é realizada no arquivo `mkdocs.yml`, por meio da propriedade `extra_css`.

No projeto, a configuração real é:

```yaml
extra_css:
  - stylesheets/puc-minas.css
  - stylesheets/architecture-viewer.css
```

O MkDocs utiliza esses caminhos relativos ao diretório de documentação (`docs_dir`) para localizar os arquivos.

Durante a geração do site, os arquivos CSS são disponibilizados e referenciados nas páginas HTML.

De maneira simplificada, o HTML gerado contém referências equivalentes a:

```html
<link
    rel="stylesheet"
    href="stylesheets/puc-minas.css"
>

<link
    rel="stylesheet"
    href="stylesheets/architecture-viewer.css"
>
```

O navegador carrega os arquivos e aplica as regras CSS aos elementos correspondentes.

### 3.3. Ordem de carregamento dos estilos

A ordem dos arquivos em `extra_css` pode ser importante.

No projeto, a configuração carrega primeiro:

```yaml
extra_css:
  - stylesheets/puc-minas.css
  - stylesheets/architecture-viewer.css
```

Essa organização separa as responsabilidades:

- `puc-minas.css`: define a identidade visual geral da documentação.
- `architecture-viewer.css`: complementa a aparência dos diagramas interativos e do visualizador.

Quando duas regras possuem a mesma origem, importância e especificidade, a regra declarada posteriormente geralmente prevalece.

Esse comportamento faz parte da cascata do CSS.

### 3.4. Como o CSS se relaciona com o tema Material?

O tema Material disponibiliza classes CSS para os componentes de sua interface.

Por exemplo:

```css
.md-header {
    background: #41bbd0;
}
```

A classe `.md-header` corresponde ao cabeçalho do tema Material.

Ao definir uma regra para essa classe, o projeto personaliza a apresentação do cabeçalho sem precisar modificar diretamente os arquivos internos do tema.

Essa abordagem permite preservar a estrutura e as funcionalidades do Material enquanto a identidade visual é adaptada às necessidades do projeto.

---

## 4. Arquivo `puc-minas.css`

O arquivo `puc-minas.css` é responsável pela identidade visual geral da documentação.

Sua função é personalizar o tema Material for MkDocs, aplicando uma paleta de cores, ajustando a apresentação dos componentes e melhorando a experiência de navegação.

O arquivo atua sobre elementos como:

- Corpo da página;
- Cabeçalho;
- Abas de navegação;
- Área principal;
- Conteúdo;
- Títulos;
- Links;
- Tabelas;
- Blocos de código;
- Avisos;
- Navegação lateral.

### 4.1. Definição das variáveis CSS

O arquivo começa definindo variáveis globais:

```css
:root,
[data-md-color-scheme="default"] {
  --md-primary-fg-color: #41bbd0;
  --md-primary-fg-color--dark: #238da5;
  --md-primary-bg-color: #243f52;
  --md-accent-fg-color: #20569a;
  --md-default-bg-color: #f0f8fc;
  --md-default-fg-color: #243f52;
  --md-code-bg-color: #e8f3f8;
  --md-typeset-a-color: #20569a;
}
```

O seletor `:root` representa o elemento raiz do documento HTML. As variáveis declaradas nesse contexto podem ser reutilizadas em diferentes partes da folha de estilos.

O seletor `[data-md-color-scheme="default"]` seleciona elementos que possuem esse atributo e valor, utilizado pelo Material para identificar o esquema de cores padrão.

As propriedades iniciadas com `--` são variáveis CSS personalizadas.

Por exemplo:

```css
--md-primary-fg-color: #41bbd0;
```

Define uma variável que representa a cor principal de primeiro plano do tema.

As variáveis centralizam a identidade visual. Assim, diferentes componentes podem compartilhar as mesmas cores sem repetir os valores em todas as regras.

A paleta efetivamente utilizada no arquivo é:

| Cor | Código | Aplicação visual |
|---|---|---|
| Ciano | `#41bbd0` | Cor principal, cabeçalho e destaques |
| Ciano escuro | `#238da5` | Títulos, bordas e estados alternativos |
| Azul petróleo | `#243f52` | Textos e elementos principais |
| Azul | `#20569a` | Links, ícones e estados interativos |
| Azul muito claro | `#f0f8fc` | Fundo da documentação |
| Azul claro | `#dff3f7` | Abas e cabeçalhos de tabelas |
| Azul suave | `#e8f3f8` | Fundo dos blocos de código |
| Azul de borda | `#c5e8ef` | Borda inferior das abas |
| Azul de borda clara | `#d3e8ef` | Borda da área de conteúdo |
| Azul de texto de código | `#174e6b` | Texto dos elementos `code` |

A tabela contempla tanto as cores declaradas nas variáveis quanto os valores utilizados diretamente nas regras CSS.

### 4.2. Personalização do corpo da página

```css
body {
  background: #f0f8fc;
  color: #243f52;
}
```

O seletor `body` representa o corpo da página HTML.

As propriedades aplicadas determinam:

- A cor de fundo geral;
- A cor padrão dos textos.

Isso estabelece a base visual da documentação.

### 4.3. Personalização do cabeçalho

```css
.md-header {
  position: relative;
  overflow: hidden;
  color: #243f52;
  background: #41bbd0;
  box-shadow: 0 3px 12px rgb(36 63 82 / 12%);
}
```

A classe `.md-header` representa o cabeçalho do Material.

As propriedades utilizadas são:

| Propriedade | Função |
|---|---|
| `position: relative` | Estabelece um contexto de posicionamento para elementos internos posicionados |
| `overflow: hidden` | Oculta conteúdo que ultrapassa os limites do cabeçalho |
| `color` | Define a cor padrão dos textos |
| `background` | Define o fundo do cabeçalho |
| `box-shadow` | Adiciona uma sombra ao componente |

A sombra utiliza transparência para criar uma separação visual entre o cabeçalho e o conteúdo.

Em seguida, o arquivo ajusta a cor dos elementos internos:

```css
.md-header__button,
.md-header__title,
.md-search__icon,
.md-header .md-icon {
  color: #243f52;
}
```

O seletor utiliza vírgulas para agrupar diferentes elementos que devem receber a mesma regra.

Assim, botões, títulos, ícones de pesquisa e ícones do cabeçalho compartilham a mesma cor.

### 4.4. Personalização das abas de navegação

```css
.md-tabs {
  color: #243f52;
  background: #dff3f7;
  border-bottom: 1px solid #c5e8ef;
}
```

A classe `.md-tabs` representa a barra de abas de navegação do Material.

O projeto define:

- Cor dos textos;
- Fundo azul-claro;
- Borda inferior para separar visualmente as abas do conteúdo.

Os links das abas são personalizados separadamente:

```css
.md-tabs__link {
  color: #243f52;
  font-weight: 600;
}
```

A propriedade `font-weight` aumenta a espessura dos textos, tornando os links mais destacados.

Os estados ativo e hover são definidos por:

```css
.md-tabs__link--active,
.md-tabs__link:hover {
  color: #20569a;
  border-bottom: 2px solid #20569a;
}
```

Nesse caso:

- `.md-tabs__link--active` seleciona a aba ativa.
- `.md-tabs__link:hover` seleciona o link quando o usuário posiciona o mouse sobre ele.

Ambos recebem a mesma cor e uma borda inferior.

### 4.5. Personalização da área principal

```css
.md-main {
  background:
    radial-gradient(circle at 100% 0, rgb(65 187 208 / 9%), transparent 26rem),
    #f0f8fc;
}
```

A classe `.md-main` representa a área principal da página.

O projeto utiliza duas camadas de fundo:

1. Um gradiente radial com transparência;
2. Uma cor sólida azul-clara.

A função `radial-gradient()` cria uma transição circular de cores.

O ponto `100% 0` posiciona o centro do gradiente no canto superior direito.

A expressão:

```css
rgb(65 187 208 / 9%)
```

representa a cor ciano com 9% de opacidade.

O resultado é um efeito visual suave, sem comprometer a leitura.

### 4.6. Personalização da área de conteúdo

```css
.md-content__inner {
  margin: 1.5rem 0;
  padding: clamp(1.25rem, 3vw, 2.5rem);
  background: #ffffff;
  border: 1px solid #d3e8ef;
  border-top: 5px solid #41bbd0;
  border-radius: 0.5rem;
  box-shadow: 0 5px 18px rgb(36 63 82 / 7%);
}
```

A classe `.md-content__inner` representa a área interna do conteúdo principal.

O objetivo é criar uma superfície branca que destaque o conteúdo em relação ao fundo da página.

Principais propriedades:

| Propriedade | Explicação |
|---|---|
| `margin` | Define o espaçamento externo |
| `padding` | Define o espaçamento interno |
| `background` | Define o fundo branco |
| `border` | Adiciona uma borda ao redor do conteúdo |
| `border-top` | Cria um destaque superior em ciano |
| `border-radius` | Arredonda os cantos |
| `box-shadow` | Adiciona profundidade visual |

Um recurso importante é:

```css
padding: clamp(1.25rem, 3vw, 2.5rem);
```

A função `clamp()` permite estabelecer um valor mínimo, um valor preferencial e um valor máximo.

Nesse exemplo:

- Mínimo: `1.25rem`;
- Preferencial: `3vw`;
- Máximo: `2.5rem`.

Isso permite que o espaçamento interno se adapte à largura da tela, respeitando os limites definidos.

### 4.7. Personalização dos títulos

```css
.md-typeset h1,
.md-typeset h2,
.md-typeset h3 {
  color: #238da5;
  font-weight: 750;
}
```

A classe `.md-typeset` identifica a área de conteúdo textual do Material.

Os seletores `h1`, `h2` e `h3` representam os níveis de títulos HTML.

O projeto utiliza uma cor única e uma espessura de fonte mais elevada para manter consistência visual.

O título principal recebe uma personalização adicional:

```css
.md-typeset h1 {
  padding-bottom: 0.55rem;
  border-bottom: 3px solid #41bbd0;
}
```

A borda inferior cria uma separação visual entre o título e o conteúdo que vem depois dele.

### 4.8. Personalização dos links

```css
.md-typeset a {
  color: #20569a;
}

.md-typeset a:hover {
  color: #238da5;
}
```

O seletor `a` representa os links HTML.

O projeto utiliza azul para indicar elementos clicáveis e altera a cor quando o usuário posiciona o mouse sobre o link.

Isso ajuda a identificar visualmente os elementos de navegação e referências.

### 4.9. Personalização das tabelas

```css
.md-typeset table:not([class]) th {
  color: #243f52;
  background: #dff3f7;
}

.md-typeset table:not([class]) tr:hover {
  background: #f0f8fc;
}
```

Essas regras personalizam as tabelas renderizadas pelo Markdown.

O seletor:

```css
table:not([class])
```

seleciona elementos `table` que não possuem atributo `class`.

O seletor `th` representa as células de cabeçalho.

Já `tr:hover` aplica uma cor de fundo à linha quando o usuário posiciona o mouse sobre ela.

Esse comportamento facilita a leitura de tabelas maiores.

### 4.10. Personalização dos blocos de código

```css
.md-typeset code {
  color: #174e6b;
}
```

A regra altera a cor do texto dos elementos `code` dentro da área textual do Material.

O elemento `code` é utilizado para apresentar trechos de código, nomes de variáveis, comandos e referências técnicas.

Essa regra não altera diretamente a cor de fundo dos blocos de código, que também depende dos estilos do tema e da configuração de sintaxe.

### 4.11. Personalização de avisos e detalhes expansíveis

```css
.md-typeset .admonition,
.md-typeset details {
  border-color: #41bbd0;
}
```

O Material oferece componentes para apresentar avisos, observações, informações e conteúdos expansíveis.

O seletor `.admonition` representa os blocos de aviso do Material.

O elemento `details` representa uma estrutura HTML expansível, normalmente utilizada em conjunto com `summary`.

A regra altera a cor das bordas desses componentes.

### 4.12. Personalização da navegação lateral

```css
.md-nav__link--active,
.md-nav__link:focus,
.md-nav__link:hover {
  color: #20569a;
}
```

A classe `.md-nav__link` representa os links da navegação lateral.

O projeto personaliza três estados:

- Link da página atual;
- Link que recebeu foco;
- Link sob o ponteiro do mouse.

A intenção é manter uma indicação visual consistente sobre a posição do usuário na documentação.

### 4.13. Responsividade

```css
@media (max-width: 720px) {
  .md-content__inner {
    margin: 0.75rem 0;
    padding: 1rem;
  }
}
```

Essa regra é aplicada quando a largura da tela é de até 720 pixels.

Em dispositivos menores, o projeto reduz as margens e o preenchimento interno da área de conteúdo.

Isso evita que o conteúdo ocupe uma área excessivamente pequena por causa de espaçamentos grandes.

---

## 5. Arquivo `architecture-viewer.css`

O arquivo `architecture-viewer.css` possui uma responsabilidade diferente de `puc-minas.css`.

Enquanto o primeiro personaliza a documentação como um todo, este arquivo estiliza a interface de visualização ampliada dos diagramas de arquitetura.

Ele trabalha em conjunto com o JavaScript `architecture-viewer.js`.

O JavaScript implementa o comportamento, enquanto o CSS define a aparência dos elementos criados e manipulados pelo script.

A funcionalidade permite que o usuário:

- Identifique diagramas interativos;
- Abra um diagrama em uma janela ampliada;
- Utilize controles de zoom;
- Arraste o diagrama;
- Visualize o conteúdo em uma área maior;
- Feche o visualizador e retorne ao documento.

### 5.1. Estilização dos diagramas interativos

```css
.architecture-clickable {
  cursor: zoom-in;
  border-radius: 0.35rem;
  transition: background-color 150ms ease, outline-color 150ms ease;
}
```

A classe `.architecture-clickable` é adicionada pelo JavaScript aos diagramas que podem ser abertos no visualizador.

A propriedade:

```css
cursor: zoom-in;
```

altera o ponteiro do mouse para indicar que o elemento pode ser ampliado.

A propriedade `border-radius` arredonda os cantos do elemento.

Já `transition` define uma transição suave para as mudanças de fundo e contorno.

O objetivo é sinalizar visualmente que o diagrama é interativo.

### 5.2. Estado hover dos diagramas

```css
.architecture-clickable:hover {
  background: rgb(65 187 208 / 6%);
  outline: 2px solid #41bbd0;
  outline-offset: 0.25rem;
}
```

Quando o usuário posiciona o mouse sobre o diagrama, são aplicados:

- Fundo ciano com transparência;
- Contorno ciano;
- Espaçamento entre o elemento e o contorno.

A propriedade `outline` cria um contorno externo sem alterar as dimensões do elemento como uma borda convencional poderia fazer.

O `outline-offset` controla a distância entre o contorno e o elemento.

### 5.3. Acessibilidade pelo teclado

```css
.architecture-clickable:focus-visible {
  outline: 3px solid #20569a;
  outline-offset: 0.25rem;
}
```

A pseudoclasse `:focus-visible` permite destacar visualmente elementos que receberam foco e precisam de uma indicação perceptível, especialmente durante a navegação pelo teclado.

Essa regra complementa o JavaScript, que atribui aos diagramas:

- `tabindex="0"`: permite receber foco pelo teclado;
- `role="button"`: comunica uma semântica de botão às tecnologias assistivas;
- `aria-label`: fornece uma descrição acessível;
- `aria-haspopup="dialog"`: informa que a interação abre um diálogo;
- Eventos de teclado para Enter e Espaço.

Assim, o usuário não depende exclusivamente do mouse para abrir um diagrama.

### 5.4. Estilização do elemento dialog

```css
#architecture-diagram-dialog {
  width: min(96vw, 1500px);
  height: min(92vh, 1000px);
  max-width: none;
  max-height: none;
  padding: 0;
  overflow: hidden;
  border: 2px solid #41bbd0;
  border-radius: 0.65rem;
  color: #243f52;
  background: #ffffff;
  box-shadow: 0 1rem 3rem rgb(36 63 82 / 25%);
}
```

O seletor `#architecture-diagram-dialog` utiliza o identificador do elemento HTML `dialog` criado pelo JavaScript.

O elemento `<dialog>` é um recurso nativo do HTML utilizado para representar janelas de diálogo.

No projeto, ele é utilizado como uma janela modal para ampliar os diagramas.

A função `ensureDialog()` do JavaScript cria esse elemento e atribui a ele o identificador:

```javascript
const dialogId = "architecture-diagram-dialog";
```

O CSS utiliza o mesmo identificador para aplicar os estilos.

**Dimensionamento da janela**

```css
width: min(96vw, 1500px);
height: min(92vh, 1000px);
```

A função `min()` escolhe o menor valor entre os parâmetros.

Nesse caso:

- A largura será limitada a 96% da largura da janela do navegador ou 1500 pixels;
- A altura será limitada a 92% da altura da janela do navegador ou 1000 pixels.

As unidades `vw` e `vh` representam, respectivamente, a largura e a altura da área de visualização do navegador (*viewport*).

**Outras propriedades**

| Propriedade | Função |
|---|---|
| `max-width: none` | Remove o limite máximo de largura imposto por regras anteriores |
| `max-height: none` | Remove o limite máximo de altura imposto por regras anteriores |
| `padding: 0` | Remove o espaçamento interno padrão |
| `overflow: hidden` | Oculta conteúdo que ultrapassa os limites da janela |
| `border` | Define uma borda ciano |
| `border-radius` | Arredonda os cantos |
| `box-shadow` | Cria profundidade visual |

### 5.5. Fundo externo do modal

```css
#architecture-diagram-dialog::backdrop {
  background: rgb(36 63 82 / 72%);
}
```

O seletor `::backdrop` representa a camada que aparece atrás de um elemento `<dialog>` quando ele é exibido como modal.

O projeto utiliza um fundo azul-escuro com 72% de opacidade.

Isso destaca o visualizador e reduz a interferência visual do conteúdo que permanece ao fundo.

### 5.6. Organização interna do visualizador

```css
.architecture-dialog-content {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr);
  width: 100%;
  height: 100%;
}
```

A classe `.architecture-dialog-content` organiza os elementos internos da janela modal.

O layout utiliza CSS Grid com duas linhas:

```css
grid-template-rows: auto minmax(0, 1fr);
```

A primeira linha possui altura automática e acomoda a barra de ferramentas.

A segunda linha ocupa o espaço restante e acomoda a área de visualização do diagrama.

A função `minmax(0, 1fr)` permite que a segunda linha ocupe o espaço disponível, respeitando um tamanho mínimo igual a zero.

Essa configuração é importante para evitar que o conteúdo interno force o aumento da janela.

### 5.7. Barra de ferramentas

```css
.architecture-dialog-toolbar {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  padding: 0.75rem 1rem;
  color: #243f52;
  background: #41bbd0;
  border-bottom: 2px solid #238da5;
}
```

A classe `.architecture-dialog-toolbar` representa a barra superior do visualizador.

O layout utiliza Flexbox:

- `display: flex` organiza os elementos em uma linha;
- `align-items: center` centraliza os elementos verticalmente;
- `gap` define o espaçamento entre os controles;
- `padding` define o espaçamento interno.

A cor de fundo utiliza o ciano principal da identidade visual.

O título da barra recebe:

```css
.architecture-dialog-toolbar strong {
  margin-right: auto;
}
```

A propriedade `margin-right: auto` utiliza o espaço livre disponível à direita do título, posicionando os demais controles no lado oposto da barra.

### 5.8. Botões de controle

```css
.architecture-dialog-toolbar button {
  min-width: 2.5rem;
  min-height: 2.5rem;
  padding: 0.35rem 0.6rem;
  border: 1px solid rgb(36 63 82 / 25%);
  border-radius: 0.35rem;
  color: #243f52;
  background: #ffffff;
  font: inherit;
  font-size: 1.15rem;
  font-weight: 700;
  cursor: pointer;
  transition: color 150ms ease, background-color 150ms ease, transform 150ms ease;
}
```

Essas regras estilizam os botões da barra de ferramentas.

Os botões são criados pelo JavaScript e possuem atributos `data-*` que permitem identificar suas ações.

No projeto, são utilizados:

- `data-zoom-out`: reduz a ampliação;
- `data-zoom-in`: aumenta a ampliação;
- `data-zoom-reset`: restaura a visualização inicial;
- `data-close`: fecha o visualizador.

O atributo `data-close` é o nome efetivamente utilizado no JavaScript para o botão de fechamento.

O CSS não executa essas operações. Ele apenas define a aparência dos botões.

O JavaScript associa os eventos de clique às ações correspondentes.

O tamanho mínimo dos botões facilita a interação, especialmente em telas menores.

### 5.9. Estado hover dos botões

```css
.architecture-dialog-toolbar button:hover {
  color: #ffffff;
  background: #20569a;
  transform: translateY(-1px);
}
```

Quando o usuário posiciona o mouse sobre um botão:

- O texto fica branco;
- O fundo fica azul;
- O botão se desloca levemente para cima.

A propriedade `transform` modifica a apresentação visual do elemento sem alterar sua posição no fluxo normal do documento.

### 5.10. Foco dos botões

```css
.architecture-dialog-toolbar button:focus-visible {
  outline: 3px solid #20569a;
  outline-offset: 2px;
}
```

Essa regra fornece uma indicação visual quando o botão recebe foco.

É especialmente importante para usuários que navegam pela interface utilizando Tab e outras teclas de navegação.

### 5.11. Área de visualização do diagrama

```css
.architecture-dialog-viewport {
  display: grid;
  min-width: 0;
  min-height: 0;
  overflow: hidden;
  place-items: center;
  touch-action: none;
  background: #f0f8fc;
}
```

A classe `.architecture-dialog-viewport` representa a área em que o SVG é apresentado.

O elemento é organizado com CSS Grid.

A propriedade:

```css
place-items: center;
```

centraliza o conteúdo horizontal e verticalmente.

As propriedades:

```css
min-width: 0;
min-height: 0;
```

permitem que o elemento seja reduzido dentro do layout Grid, evitando que seu conteúdo imponha dimensões mínimas indesejadas.

A propriedade:

```css
overflow: hidden;
```

impede que o diagrama ultrapasse visualmente a área de visualização.

Já:

```css
touch-action: none;
```

desabilita as ações padrão de toque do navegador nessa área.

Isso permite que a interação seja controlada pela implementação JavaScript, mas também significa que gestos nativos do navegador não serão executados ali.

No código atual, o JavaScript utiliza Pointer Events para permitir o arraste do SVG e o evento `wheel` para controlar o zoom pela roda do mouse. Não há implementação de zoom por gesto de pinça (*pinch-to-zoom*).

### 5.12. Estilização do SVG

```css
.architecture-dialog-viewport svg {
  width: 100%;
  height: 100%;
  max-width: none;
  max-height: none;
  cursor: grab;
  user-select: none;
}
```

O seletor identifica os elementos SVG que estão dentro da área de visualização.

O SVG é o formato utilizado pelo Mermaid para representar graficamente os diagramas renderizados.

As propriedades determinam:

- Ocupação da largura disponível;
- Ocupação da altura disponível;
- Remoção de limites máximos herdados;
- Cursor de mão para indicar que o desenho pode ser arrastado;
- Impedimento da seleção de texto durante a interação.

O JavaScript altera o `viewBox` do SVG para controlar a área visualizada durante o zoom e o deslocamento.

### 5.13. Cursor durante o arraste

```css
.architecture-dialog-viewport svg:active {
  cursor: grabbing;
}
```

A pseudoclasse `:active` é aplicada enquanto o elemento está sendo ativado, como durante o pressionamento do botão do mouse.

O cursor muda de `grab` para `grabbing`, indicando que o usuário está segurando e movimentando o diagrama.

O JavaScript implementa o movimento por meio dos eventos Pointer Events, enquanto o CSS fornece o retorno visual.

### 5.14. Responsividade do visualizador

```css
@media (max-width: 600px) {
  .architecture-dialog-toolbar {
    gap: 0.25rem;
    padding: 0.5rem;
  }

  .architecture-dialog-toolbar button {
    min-width: 2.1rem;
  }
}
```

Essa regra é aplicada em telas com largura de até 600 pixels.

O projeto reduz o espaçamento entre os controles e o preenchimento interno da barra de ferramentas.

Também diminui a largura mínima dos botões.

O objetivo é aproveitar melhor o espaço disponível em dispositivos móveis.

---

## 6. Integração entre CSS, JavaScript e Mermaid

Os arquivos `architecture-viewer.css` e `architecture-viewer.js` trabalham em conjunto com o Mermaid.

O Mermaid é uma ferramenta que permite criar diagramas utilizando uma sintaxe textual.

Por exemplo:

````markdown
```mermaid
flowchart TD
    A[Usuário] --> B[Frontend]
    B --> C[API Flask]
    C --> D[PostgreSQL]
```
````

O Mermaid interpreta essa definição e gera um diagrama, normalmente representado por um elemento SVG.

No projeto, os arquivos possuem responsabilidades complementares:

| Arquivo | Responsabilidade |
|---|---|
| `mermaid-init.js` | Configura e inicializa a renderização dos diagramas Mermaid |
| `architecture-viewer.js` | Identifica os diagramas renderizados e implementa a interação de ampliação |
| `architecture-viewer.css` | Define a aparência dos diagramas interativos e do visualizador |
| `puc-minas.css` | Define a identidade visual geral da documentação |

### 6.1. Fluxo de funcionamento

O funcionamento pode ser compreendido pelas seguintes etapas:

1. O usuário acessa uma página da documentação.
2. O MkDocs entrega o HTML, os arquivos CSS e os scripts JavaScript.
3. O `mermaid-init.js` configura a biblioteca Mermaid e permite a renderização dos diagramas.
4. O Mermaid interpreta a sintaxe textual e gera os diagramas SVG.
5. O `architecture-viewer.js` identifica os diagramas renderizados.
6. O JavaScript adiciona a classe `.architecture-clickable` e os atributos de acessibilidade.
7. O CSS aplica os estilos visuais aos diagramas interativos.
8. Quando o usuário clica em um diagrama ou utiliza Enter/Espaço, o JavaScript abre o visualizador.
9. O CSS estiliza o modal, a barra de ferramentas, os botões e a área de visualização.
10. O JavaScript controla zoom, arraste, restauração e fechamento.

### 6.2. Relação entre as classes CSS e o JavaScript

| Classe ou identificador | Arquivo CSS | Responsabilidade |
|---|---|---|
| `.architecture-clickable` | `architecture-viewer.css` | Indica que o diagrama pode ser ampliado |
| `#architecture-diagram-dialog` | `architecture-viewer.css` | Estiliza a janela modal |
| `.architecture-dialog-content` | `architecture-viewer.css` | Organiza o conteúdo do modal |
| `.architecture-dialog-toolbar` | `architecture-viewer.css` | Estiliza a barra de ferramentas |
| `.architecture-dialog-viewport` | `architecture-viewer.css` | Define a área de visualização |
| `.md-header` | `puc-minas.css` | Personaliza o cabeçalho do Material |
| `.md-main` | `puc-minas.css` | Personaliza a área principal |
| `.md-content__inner` | `puc-minas.css` | Personaliza a área de conteúdo |
| `.md-typeset` | `puc-minas.css` | Personaliza elementos textuais |

Essa separação permite que a identidade visual geral seja modificada sem precisar alterar a lógica de funcionamento do visualizador.

Da mesma maneira, a implementação JavaScript pode evoluir sem exigir que toda a apresentação da documentação seja reescrita.

---

## 7. Como adicionar novos estilos CSS ao projeto?

Para adicionar uma nova personalização, o primeiro passo é identificar qual elemento precisa ser modificado.

Por exemplo, para personalizar os blocos de aviso do Material:

```css
.md-typeset .admonition {
  border-left: 5px solid #41bbd0;
  border-radius: 0.5rem;
  background: #f0f8fc;
}
```

Para personalizar um novo componente específico:

```css
.meu-componente {
  padding: 1rem;
  border: 1px solid #d3e8ef;
  border-radius: 0.5rem;
  background: #ffffff;
}
```

Depois, é necessário garantir que o elemento HTML possua a classe correspondente.

Por fim, caso o arquivo CSS seja novo, ele precisa ser declarado em `extra_css` no `mkdocs.yml`.

Exemplo:

```yaml
extra_css:
  - stylesheets/puc-minas.css
  - stylesheets/architecture-viewer.css
  - stylesheets/meu-componente.css
```

Não é necessário adicionar novamente os arquivos que já estão configurados.

## 8. Boas práticas de organização e manutenção

Algumas práticas importantes para manter a documentação organizada:

1. **Separar responsabilidades:** manter estilos gerais em `puc-minas.css` e estilos específicos do visualizador em `architecture-viewer.css`.
2. **Reutilizar variáveis:** centralizar cores e valores recorrentes para facilitar alterações futuras.
3. **Evitar duplicação:** utilizar classes compartilhadas quando diferentes componentes precisarem dos mesmos estilos.
4. **Preservar a identidade do tema:** personalizar as classes do Material sem modificar diretamente os arquivos internos da biblioteca.
5. **Priorizar acessibilidade:** manter indicadores de foco e contrastes adequados.
6. **Testar em diferentes resoluções:** verificar a apresentação em desktops, tablets e celulares.
7. **Evitar dependência desnecessária de `!important`:** compreender a especificidade e a ordem da cascata antes de forçar uma regra.
8. **Validar os seletores:** quando atualizar o tema Material, verificar se as classes utilizadas continuam presentes e com o mesmo comportamento.
9. **Manter CSS e JavaScript sincronizados:** quando um identificador ou classe for alterado no JavaScript, verificar se as regras CSS correspondentes também precisam ser atualizadas.
10. **Testar a interação por teclado e mouse:** conferir o foco dos diagramas, a abertura do modal, os controles e o fechamento.

## 9. Conclusão

O CSS é responsável por transformar a estrutura HTML da documentação em uma interface visual organizada, consistente e agradável de utilizar.

No projeto, sua aplicação ocorre em dois níveis complementares.

O arquivo `puc-minas.css` personaliza a interface geral do MkDocs e estabelece a identidade visual da documentação, incluindo cabeçalho, navegação, conteúdo, títulos, tabelas e elementos textuais.

Já o arquivo `architecture-viewer.css` implementa a camada visual do visualizador de diagramas, trabalhando em conjunto com o JavaScript e os diagramas SVG gerados pelo Mermaid.

A separação entre apresentação e comportamento permite manter o projeto mais organizado, facilita a manutenção e torna possível evoluir a interface sem misturar as responsabilidades do CSS, JavaScript e HTML.