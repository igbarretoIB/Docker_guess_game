# JavaScript na documentação MkDocs

## 1. Introdução ao JavaScript

JavaScript é uma linguagem de programação utilizada para adicionar comportamento e interatividade às páginas web.

No desenvolvimento web, três tecnologias trabalham em conjunto:

| Tecnologia | Responsabilidade | Exemplo |
|---|---|---|
| HTML | Estrutura e conteúdo | Títulos, parágrafos, botões e diagramas |
| CSS | Apresentação visual | Cores, fontes, dimensões e posicionamento |
| JavaScript | Comportamento e interatividade | Eventos, manipulação do DOM, zoom e movimentação |

No projeto Guess Game, o JavaScript é utilizado na documentação para ampliar a experiência de visualização dos diagramas Mermaid.

Os scripts personalizados permitem:

- Identificar diagramas escritos em Mermaid nos documentos Markdown.
- Carregar a biblioteca Mermaid e renderizar os diagramas.
- Transformar as definições textuais em elementos SVG.
- Permitir que o usuário abra um diagrama em uma janela ampliada.
- Controlar o zoom e movimentar a visualização.
- Restaurar o diagrama à sua posição original depois do fechamento do visualizador.

O JavaScript não substitui o HTML ou o CSS. Ele complementa essas tecnologias, controlando o comportamento dos elementos que compõem a página.

## 2. Fundamentos de JavaScript utilizados no projeto

Antes de analisar os arquivos específicos, é importante compreender alguns recursos da linguagem utilizados na implementação.

### 2.1. Declaração de variáveis

JavaScript possui três palavras-chave tradicionais para declarar variáveis:

```javascript
var nomeAntigo = "Exemplo";
let valorAlteravel = 10;
const valorFixo = 20;
```

| Palavra-chave | Característica |
|---|---|
| `var` | Forma tradicional de declaração, com escopo de função |
| `let` | Permite reatribuição e possui escopo de bloco |
| `const` | Não permite reatribuição e possui escopo de bloco |

Nos arquivos JavaScript do projeto, predomina o uso de `const` e `let`.

Exemplo de `mermaid-init.js`:

```javascript
const mermaidUrl = "https://unpkg.com/mermaid@10.9.3/dist/mermaid.esm.min.mjs";
let mermaidPromise;
let rendering = false;
```

Nesse trecho:

- `mermaidUrl` armazena o endereço do módulo Mermaid.
- `mermaidPromise` armazenará a Promise responsável pelo carregamento da biblioteca.
- `rendering` indica se já existe uma operação de renderização em andamento.

A utilização de `const` e `let` ajuda a controlar o escopo e a evitar reatribuições desnecessárias.

### 2.2. Funções

Funções agrupam instruções que executam uma determinada tarefa.

Exemplo:

```javascript
function exibirMensagem() {
    console.log("Documentação interativa");
}

exibirMensagem();
```

O projeto utiliza funções para separar as responsabilidades de cada operação.

Alguns exemplos:

| Arquivo | Função | Responsabilidade |
|---|---|---|
| `mermaid-init.js` | `prepareDiagram()` | Preparar um bloco Mermaid antes da renderização |
| `mermaid-init.js` | `renderPendingDiagrams()` | Carregar a biblioteca e renderizar diagramas pendentes |
| `architecture-viewer.js` | `parseViewBox()` | Obter a região de visualização de um SVG |
| `architecture-viewer.js` | `zoom()` | Alterar a região visualizada para ampliar ou reduzir |
| `architecture-viewer.js` | `openViewer()` | Abrir o visualizador de diagramas |
| `architecture-viewer.js` | `restoreDiagram()` | Restaurar o SVG à posição original |

Essa divisão facilita a manutenção, pois cada função possui uma finalidade específica.

### 2.3. Seletores e manipulação do DOM

DOM (*Document Object Model*) é a representação da página HTML como uma estrutura de objetos.

JavaScript utiliza a API DOM para localizar, criar, modificar e remover elementos.

Exemplo:

```javascript
const elemento = document.querySelector(".mermaid");
```

O método `querySelector()` retorna o primeiro elemento que corresponde ao seletor informado.

Outros métodos utilizados no projeto:

| Método | Finalidade |
|---|---|
| `querySelector()` | Localizar o primeiro elemento correspondente |
| `querySelectorAll()` | Localizar todos os elementos correspondentes |
| `createElement()` | Criar um elemento HTML |
| `createComment()` | Criar um comentário no DOM |
| `append()` | Adicionar elementos como filhos |
| `replaceWith()` | Substituir um elemento |
| `replaceChildren()` | Substituir os elementos filhos |
| `insertBefore()` | Inserir um elemento antes de outro |
| `getAttribute()` | Consultar um atributo |
| `setAttribute()` | Definir um atributo |
| `removeAttribute()` | Remover um atributo |

Esses métodos são importantes porque os scripts precisam modificar a estrutura da página para renderizar os diagramas e abrir o visualizador.

### 2.4. Eventos

Eventos permitem executar funções quando acontece uma determinada ação.

O método `addEventListener()` registra uma função para responder a um evento.

Exemplo:

```javascript
const botao = document.querySelector("#meu-botao");

botao.addEventListener("click", () => {
    console.log("Botão acionado");
});
```

Os arquivos do projeto utilizam diferentes eventos:

| Evento | Finalidade |
|---|---|
| `click` | Detectar cliques |
| `keydown` | Detectar teclas pressionadas |
| `DOMContentLoaded` | Detectar o processamento inicial do HTML |
| `pointerdown` | Detectar o início de uma interação com ponteiro |
| `pointermove` | Detectar o movimento do ponteiro |
| `pointerup` | Detectar o término da interação |
| `pointercancel` | Detectar o cancelamento da interação |
| `wheel` | Detectar o movimento da roda do mouse |
| `close` | Detectar o fechamento do elemento `dialog` |

Os eventos são utilizados principalmente para permitir a interação com os diagramas.

### 2.5. Manipulação de classes e atributos

JavaScript pode alterar classes CSS e atributos HTML.

Exemplo:

```javascript
const diagrama = document.querySelector(".mermaid");

diagrama.classList.add("architecture-clickable");
diagrama.setAttribute("tabindex", "0");
```

No primeiro comando, a classe `architecture-clickable` é adicionada ao elemento.

No segundo, o atributo `tabindex` permite que o elemento receba foco pela navegação com teclado.

O projeto utiliza esses recursos para integrar o comportamento JavaScript com a apresentação definida nos arquivos CSS.

### 2.6. Operações assíncronas

Operações assíncronas permitem aguardar tarefas que podem levar algum tempo para serem concluídas, sem bloquear desnecessariamente a execução do restante do código.

O projeto utiliza:

- `Promise`: representa o resultado futuro de uma operação.
- `async`: declara uma função assíncrona.
- `await`: aguarda a conclusão de uma Promise.
- `import()`: carrega um módulo JavaScript dinamicamente.

Exemplo:

```javascript
async function carregarModulo() {
    const modulo = await import("./modulo.js");

    console.log(modulo);
}
```

No `mermaid-init.js`, esses recursos são utilizados para carregar a biblioteca Mermaid e aguardar a renderização dos diagramas.

### 2.7. MutationObserver

`MutationObserver` é uma API do navegador que permite observar alterações na estrutura do DOM.

Exemplo:

```javascript
const observer = new MutationObserver(() => {
    console.log("O DOM foi alterado");
});

observer.observe(document.documentElement, {
    childList: true,
    subtree: true
});
```

Nesse exemplo:

- `MutationObserver` cria um observador.
- `childList: true` indica que alterações na lista de elementos filhos devem ser observadas.
- `subtree: true` estende a observação aos descendentes do elemento monitorado.

Os dois scripts do projeto utilizam essa API para identificar diagramas adicionados ou modificados durante a execução da página.

### 2.8. WeakSet

`WeakSet` é uma estrutura que permite armazenar referências a objetos sem impedir que eles sejam removidos pelo mecanismo de gerenciamento de memória quando não forem mais utilizados.

Exemplo:

```javascript
const elementosControlados = new WeakSet();

elementosControlados.add(elemento);
```

No `architecture-viewer.js`, essa estrutura é utilizada para registrar quais elementos SVG já receberam os eventos de movimentação.

Isso evita o registro repetido dos mesmos controles.

---

## 3. Integração do JavaScript com o MkDocs

MkDocs é um gerador de documentação estática. Ele converte arquivos Markdown em páginas HTML que podem ser publicadas em um servidor web.

Embora o resultado seja uma documentação estática, é possível adicionar JavaScript para implementar funcionalidades dinâmicas.

### 3.1. Registro dos arquivos JavaScript

O MkDocs permite registrar scripts personalizados por meio da propriedade `extra_javascript`, definida no arquivo `mkdocs.yml`.

No projeto, a configuração é:

```yaml
extra_javascript:
  - https://unpkg.com/mermaid@11/dist/mermaid.min.js
  - javascripts/mermaid-init.js
  - javascripts/architecture-viewer.js
```

Os arquivos possuem as seguintes responsabilidades:

| Recurso | Responsabilidade |
|---|---|
| Mermaid 11 | Biblioteca externa registrada diretamente na configuração |
| `mermaid-init.js` | Carregar a versão utilizada pelo script, preparar e renderizar os diagramas |
| `architecture-viewer.js` | Adicionar os controles de visualização ampliada aos diagramas renderizados |

Os caminhos relativos aos arquivos personalizados são resolvidos a partir do diretório de documentação configurado no MkDocs.

A estrutura relevante do projeto é:

```text
docs/
├── javascripts/
│   ├── architecture-viewer.js
│   └── mermaid-init.js
├── stylesheets/
│   ├── architecture-viewer.css
│   └── puc-minas.css
├── docs/
│   └── docs-javascripts.md
└── mkdocs.yml
```

### 3.2. Integração com CSS

JavaScript e CSS trabalham em conjunto, mas possuem responsabilidades diferentes.

O JavaScript controla o comportamento dos elementos, enquanto o CSS define sua aparência.

Por exemplo, o `architecture-viewer.js` adiciona a classe:

```javascript
diagram.classList.add("architecture-clickable");
```

O arquivo `architecture-viewer.css` define a apresentação dessa classe:

```css
.architecture-clickable {
    cursor: zoom-in;
    border-radius: 0.35rem;
    transition: background-color 150ms ease, outline-color 150ms ease;
}
```

Assim, quando o JavaScript identifica um diagrama interativo, o CSS passa a aplicar o estilo correspondente.

Essa separação permite modificar a aparência sem precisar alterar a lógica JavaScript.

### 3.3. Biblioteca Mermaid

Mermaid é uma biblioteca JavaScript que transforma definições textuais em diagramas.

Por exemplo, um documento Markdown pode conter:

````markdown
```mermaid
flowchart TD
    A[Início] --> B[Processamento]
    B --> C[Resultado]
```
````

A biblioteca interpreta a definição e gera um diagrama SVG.

No projeto, a biblioteca é utilizada pelo arquivo `mermaid-init.js`, por meio de uma importação dinâmica:

```javascript
const mermaidUrl =
    "https://unpkg.com/mermaid@10.9.3/dist/mermaid.esm.min.mjs";
```

**Atenção à configuração atual:** existem duas referências à biblioteca Mermaid no `mkdocs.yml` e no `mermaid-init.js`:

- O `mkdocs.yml` registra Mermaid 11 por meio de um script externo.
- O `mermaid-init.js` importa Mermaid 10.9.3 como módulo ES.

O código personalizado utiliza o módulo retornado por `import()` para executar `initialize()` e `run()`. Portanto, a versão utilizada diretamente por esse fluxo é a 10.9.3.

Essa duplicidade de versões deve ser considerada em futuras manutenções. O ideal é definir uma única estratégia de carregamento e manter a versão documentada e utilizada consistente.

---

## 4. Estrutura dos arquivos JavaScript

O projeto possui dois arquivos JavaScript personalizados:

```text
docs/
└── javascripts/
    ├── mermaid-init.js
    └── architecture-viewer.js
```

Cada arquivo possui uma responsabilidade específica.

| Arquivo | Responsabilidade |
|---|---|
| `mermaid-init.js` | Identificar definições Mermaid, carregar a biblioteca e renderizar diagramas |
| `architecture-viewer.js` | Adicionar interatividade aos diagramas SVG, com zoom, movimentação e visualização ampliada |

O fluxo geral de funcionamento é:

```mermaid
flowchart TD
    A[Documento Markdown] --> B[MkDocs gera HTML]
    B --> C[Scripts JavaScript são carregados]
    C --> D[mermaid-init.js]
    D --> E[Localização dos blocos Mermaid]
    E --> F[Importação da biblioteca Mermaid]
    F --> G[Renderização dos diagramas SVG]
    G --> H[architecture-viewer.js]
    H --> I[Identificação dos SVG]
    I --> J[Registro dos eventos]
    J --> K[Usuário interage com o diagrama]
    K --> L[Visualizador ampliado]
    L --> M[Zoom e movimentação]
```

O fluxo representa as responsabilidades dos scripts. Como ambos utilizam `MutationObserver`, eles também podem reagir a alterações posteriores no DOM.

---

## 5. Arquivo mermaid-init.js

### 5.1. Objetivo

O arquivo `mermaid-init.js` é responsável por preparar e renderizar os diagramas Mermaid presentes nas páginas da documentação.

O Mermaid interpreta definições textuais e gera elementos SVG que representam os diagramas.

O script executa as seguintes tarefas:

1. Localiza os elementos com a classe `.mermaid`.
2. Prepara o conteúdo textual para a renderização.
3. Importa a biblioteca Mermaid.
4. Configura a biblioteca para controlar manualmente o processo de renderização.
5. Executa `mermaid.run()` nos diagramas encontrados.
6. Observa alterações no DOM para processar diagramas adicionados posteriormente.

### 5.2. Função autoexecutável (IIFE)

O arquivo começa com:

```javascript
(() => {
    // Implementação do Mermaid.
})();
```

Essa estrutura é conhecida como IIFE (*Immediately Invoked Function Expression*).

Uma IIFE é uma função definida e executada imediatamente.

Sua utilização permite criar um escopo próprio para as variáveis e funções internas.

Isso evita que identificadores como `rendering`, `mermaidPromise` e `prepareDiagram` sejam adicionados diretamente ao escopo global da página.

### 5.3. Definição da biblioteca e variáveis de controle

O código começa definindo:

```javascript
const mermaidUrl =
    "https://unpkg.com/mermaid@10.9.3/dist/mermaid.esm.min.mjs";

let mermaidPromise;
let rendering = false;
```

As variáveis possuem as seguintes finalidades:

| Variável | Finalidade |
|---|---|
| `mermaidUrl` | Armazena o endereço do módulo Mermaid |
| `mermaidPromise` | Armazena a Promise do carregamento da biblioteca |
| `rendering` | Indica se existe uma renderização em andamento |

A variável `mermaidPromise` permite reutilizar o mesmo carregamento da biblioteca, evitando executar uma nova importação a cada chamada da função de renderização.

Já `rendering` funciona como um controle para impedir que várias execuções de `renderPendingDiagrams()` ocorram simultaneamente.

### 5.4. Função prepareDiagram()

A função `prepareDiagram()` prepara um bloco Mermaid antes de enviá-lo para a biblioteca.

Código real:

```javascript
function prepareDiagram(diagram) {
    const code = diagram.querySelector("code");

    if (!code) {
        diagram.dataset.mermaidStarted = "true";
        return diagram;
    }

    const container = document.createElement("div");
    container.className = diagram.className;
    container.dataset.mermaidStarted = "true";

    code.textContent.split(/(<br\s*\/?>)/gi).forEach((part) => {
        if (/^<br\s*\/?>$/i.test(part)) {
            container.append(document.createElement("br"));
        } else {
            container.append(document.createTextNode(part));
        }
    });

    diagram.replaceWith(container);

    return container;
}
```

A função recebe um elemento que representa um bloco Mermaid.

#### Localização do código

```javascript
const code = diagram.querySelector("code");
```

O método `querySelector()` procura um elemento `<code>` dentro do bloco recebido.

Esse elemento contém a definição textual do diagrama.

#### Verificação do conteúdo

```javascript
if (!code) {
    diagram.dataset.mermaidStarted = "true";
    return diagram;
}
```

Se não houver um elemento `<code>`, o script marca o bloco como processado e retorna o próprio elemento.

A marcação utiliza `dataset`, uma interface que permite acessar atributos personalizados `data-*`.

Nesse caso, a propriedade:

```javascript
diagram.dataset.mermaidStarted
```

corresponde ao atributo HTML:

```html
data-mermaid-started="true"
```

Essa marcação evita que o mesmo bloco seja selecionado repetidamente como pendente.

#### Criação do novo contêiner

```javascript
const container = document.createElement("div");

container.className = diagram.className;
container.dataset.mermaidStarted = "true";
```

O script cria um novo elemento `div`, preserva as classes do elemento original e marca o novo contêiner como iniciado.

#### Preparação do conteúdo textual

```javascript
code.textContent.split(/(<br\s*\/?>)/gi).forEach((part) => {
    if (/^<br\s*\/?>$/i.test(part)) {
        container.append(document.createElement("br"));
    } else {
        container.append(document.createTextNode(part));
    }
});
```

Esse trecho percorre o conteúdo textual do elemento `<code>`.

O método `split()` divide o texto utilizando uma expressão regular que identifica ocorrências de `<br>`, `<br/>` ou `<br />`.

Quando encontra uma dessas ocorrências, o script cria um elemento `br`.

Nos demais casos, cria um nó de texto com `document.createTextNode()`.

Isso permite preparar o conteúdo sem interpretar o texto como HTML arbitrário.

#### Substituição do elemento original

```javascript
diagram.replaceWith(container);
```

O método `replaceWith()` substitui o bloco original pelo novo contêiner.

A função retorna o novo elemento:

```javascript
return container;
```

Esse retorno é importante porque o elemento preparado será encaminhado posteriormente para a renderização do Mermaid.

### 5.5. Função renderPendingDiagrams()

Essa função identifica e renderiza os diagramas que ainda não foram processados.

Código real:

```javascript
async function renderPendingDiagrams() {
    if (rendering) return;

    const sourceDiagrams = Array.from(
        document.querySelectorAll(".mermaid")
    ).filter(
        (diagram) => !diagram.dataset.mermaidStarted
    );

    if (!sourceDiagrams.length) return;

    rendering = true;
    const diagrams = sourceDiagrams.map(prepareDiagram);

    try {
        mermaidPromise ||= import(mermaidUrl).then((module) => {
            module.default.initialize({
                startOnLoad: false,
                securityLevel: "loose",
            });

            return module.default;
        });

        const mermaid = await mermaidPromise;
        await mermaid.run({ nodes: diagrams });
    } catch (error) {
        console.error(
            "Não foi possível renderizar os diagramas Mermaid.",
            error
        );
    } finally {
        rendering = false;

        if (
            document.querySelector(
                ".mermaid:not([data-mermaid-started])"
            )
        ) {
            void renderPendingDiagrams();
        }
    }
}
```

A função concentra o processo de identificação, preparação, carregamento e renderização dos diagramas.

#### Verificação de uma renderização em andamento

```javascript
if (rendering) return;
```

Se já existe uma execução em andamento, a função retorna sem iniciar outra.

Isso evita operações concorrentes dentro do mesmo script.

#### Identificação dos diagramas pendentes

```javascript
const sourceDiagrams = Array.from(
    document.querySelectorAll(".mermaid")
).filter(
    (diagram) => !diagram.dataset.mermaidStarted
);
```

O código realiza três operações:

1. `querySelectorAll(".mermaid")` localiza os elementos com a classe `mermaid`.
2. `Array.from()` converte a coleção em um array.
3. `filter()` mantém apenas os elementos que ainda não possuem a marcação `data-mermaid-started`.

Dessa forma, o script trabalha somente com os blocos que ainda precisam ser preparados.

#### Verificação de diagramas pendentes

```javascript
if (!sourceDiagrams.length) return;
```

Se não houver diagramas pendentes, a função encerra sua execução.

#### Ativação do controle de renderização

```javascript
rendering = true;
```

A variável passa a indicar que existe uma operação em andamento.

Em seguida, os diagramas são preparados:

```javascript
const diagrams = sourceDiagrams.map(prepareDiagram);
```

O método `map()` executa `prepareDiagram()` para cada elemento identificado e cria um novo array com os contêineres preparados.

### 5.6. Carregamento dinâmico do Mermaid

O carregamento acontece dentro do bloco `try`:

```javascript
mermaidPromise ||= import(mermaidUrl).then((module) => {
    module.default.initialize({
        startOnLoad: false,
        securityLevel: "loose",
    });

    return module.default;
});
```

A expressão:

```javascript
mermaidPromise ||= ...
```

utiliza o operador de atribuição lógica OR.

Na prática, a importação somente é iniciada quando `mermaidPromise` ainda não possui um valor definido.

A função `import()` carrega dinamicamente o módulo indicado por `mermaidUrl`.

Quando a importação é concluída, o código acessa:

```javascript
module.default
```

Esse objeto representa a biblioteca Mermaid exportada pelo módulo.

Em seguida, executa:

```javascript
module.default.initialize({
    startOnLoad: false,
    securityLevel: "loose",
});
```

As opções possuem as seguintes finalidades:

| Configuração | Finalidade |
|---|---|
| `startOnLoad: false` | Desativa a renderização automática no carregamento da página |
| `securityLevel: "loose"` | Utiliza um nível de segurança menos restritivo para a interpretação dos diagramas |

O uso de `startOnLoad: false` é importante porque o projeto controla explicitamente quando os diagramas serão renderizados.

A opção `securityLevel: "loose"` permite funcionalidades mais flexíveis, mas exige cuidado com o conteúdo utilizado nas definições Mermaid. Os diagramas devem ser tratados como conteúdo confiável, não como entrada arbitrária de usuários.

### 5.7. Execução da renderização

Depois que a biblioteca está disponível, o código executa:

```javascript
const mermaid = await mermaidPromise;

await mermaid.run({ nodes: diagrams });
```

O primeiro `await` aguarda a conclusão do carregamento da biblioteca.

O segundo aguarda a renderização dos elementos preparados.

O argumento:

```javascript
{ nodes: diagrams }
```

informa ao Mermaid quais elementos devem ser processados.

O projeto utiliza `mermaid.run()` para renderizar explicitamente os diagramas encontrados, em vez de depender da inicialização automática da biblioteca.

### 5.8. Tratamento de erros

```javascript
} catch (error) {
    console.error(
        "Não foi possível renderizar os diagramas Mermaid.",
        error
    );
}
```

O bloco `catch` captura erros ocorridos durante a importação ou renderização.

O método `console.error()` registra uma mensagem e o objeto de erro no console do navegador.

Isso facilita a identificação de problemas como:

- Falha ao carregar o módulo Mermaid.
- Indisponibilidade do serviço que hospeda a biblioteca.
- Erros na interpretação da definição de um diagrama.
- Problemas durante a renderização.

### 5.9. Finalização e processamento de novos diagramas

O bloco `finally` é executado independentemente de a operação ter sido concluída com sucesso ou ter apresentado erro.

```javascript
finally {
    rendering = false;

    if (
        document.querySelector(
            ".mermaid:not([data-mermaid-started])"
        )
    ) {
        void renderPendingDiagrams();
    }
}
```

Primeiro, o controle de renderização é liberado:

```javascript
rendering = false;
```

Depois, o script verifica se existem novos elementos Mermaid que ainda não foram processados.

O seletor:

```javascript
.mermaid:not([data-mermaid-started])
```

localiza elementos com a classe `mermaid` que não possuem o atributo `data-mermaid-started`.

Se houver algum elemento pendente, a função é executada novamente.

O operador `void` indica que o resultado da Promise retornada pela função não será utilizado nessa chamada.

Essa lógica permite processar diagramas adicionados posteriormente ao DOM.

### 5.10. MutationObserver no Mermaid

No final do arquivo, existe um observador:

```javascript
const observer = new MutationObserver(() => {
    void renderPendingDiagrams();
});

observer.observe(document.documentElement, {
    childList: true,
    subtree: true
});
```

O observador monitora alterações na estrutura do documento.

Quando são detectadas alterações nos elementos filhos, a função `renderPendingDiagrams()` é chamada.

O objetivo é identificar diagramas que apareçam depois do carregamento inicial.

O arquivo também registra:

```javascript
document.addEventListener("DOMContentLoaded", () => {
    void renderPendingDiagrams();
});

void renderPendingDiagrams();
```

Essas duas chamadas complementam o observador:

- `DOMContentLoaded` solicita a renderização depois do processamento inicial do HTML.
- A chamada imediata tenta processar os diagramas que já estiverem disponíveis no momento da execução.
- `MutationObserver` permite detectar alterações posteriores.

O controle `rendering` evita que várias chamadas iniciem renderizações simultâneas.

---

## 6. Arquivo architecture-viewer.js

### 6.1. Objetivo

O arquivo `architecture-viewer.js` adiciona funcionalidades de visualização ampliada aos diagramas Mermaid que já foram renderizados em SVG.

Seu funcionamento inclui:

- Identificar os diagramas que possuem SVG.
- Tornar os diagramas acessíveis por clique e teclado.
- Criar uma janela modal utilizando o elemento HTML `dialog`.
- Mover temporariamente o SVG original para dentro da janela.
- Permitir ampliar e reduzir a visualização.
- Permitir movimentar o diagrama com o ponteiro.
- Restaurar o SVG e seus atributos quando o visualizador for fechado.

É importante observar que o arquivo não cria uma imagem independente do diagrama. Ele move temporariamente o próprio elemento SVG para dentro do visualizador.

### 6.2. Função autoexecutável (IIFE)

O arquivo também utiliza uma IIFE:

```javascript
(() => {
    // Implementação do visualizador.
})();
```

Essa estrutura mantém as variáveis e funções internas isoladas do escopo global da página.

### 6.3. Variáveis de controle

O arquivo começa com:

```javascript
const dialogId = "architecture-diagram-dialog";

let activeSvg;
let placeholder;
let originalAttributes;
let initialViewBox;
let currentViewBox;

const zoomStep = 1.5;
const wheelZoomSpeed = 0.002;

const controlledSvgs = new WeakSet();
```

As variáveis possuem as seguintes finalidades:

| Variável | Finalidade |
|---|---|
| `dialogId` | Identificador HTML do diálogo |
| `activeSvg` | Armazena o SVG atualmente aberto |
| `placeholder` | Armazena o comentário que marca a posição original do SVG |
| `originalAttributes` | Armazena os atributos originais do SVG |
| `initialViewBox` | Armazena a região inicial de visualização |
| `currentViewBox` | Armazena a região atualmente visualizada |
| `zoomStep` | Define a intensidade do zoom pelos botões |
| `wheelZoomSpeed` | Define a velocidade do zoom pela roda do mouse |
| `controlledSvgs` | Registra os SVG que já receberam os eventos de movimentação |

O valor:

```javascript
const zoomStep = 1.5;
```

significa que os botões alteram a largura e a altura da região visualizada por um fator de 1,5 ou pelo seu inverso.

Já `wheelZoomSpeed` controla a intensidade do zoom realizado pela roda do mouse.

### 6.4. Função parseViewBox()

A função `parseViewBox()` obtém a região de visualização de um SVG.

Código real:

```javascript
function parseViewBox(svg) {
    const values = (svg.getAttribute("viewBox") || "")
        .trim()
        .split(/[ ,]+/)
        .map(Number);

    if (values.length === 4 && values.every(Number.isFinite)) {
        return {
            x: values[0],
            y: values[1],
            width: values[2],
            height: values[3]
        };
    }

    const bounds = svg.getBBox();

    return {
        x: bounds.x,
        y: bounds.y,
        width: bounds.width,
        height: bounds.height
    };
}
```

O atributo `viewBox` define a região interna do SVG que será apresentada.

Normalmente, esse atributo possui quatro valores:

```text
min-x min-y largura altura
```

A função primeiro tenta obter esse atributo:

```javascript
svg.getAttribute("viewBox")
```

Depois, remove espaços desnecessários e divide os valores:

```javascript
.trim()
.split(/[ ,]+/)
.map(Number);
```

A expressão regular permite separar os números por espaços ou vírgulas.

O método `map(Number)` converte os valores para números.

Em seguida, o código verifica se existem exatamente quatro valores numéricos válidos:

```javascript
if (values.length === 4 && values.every(Number.isFinite))
```

Se a verificação for verdadeira, os valores são organizados em um objeto.

Caso contrário, o código utiliza:

```javascript
const bounds = svg.getBBox();
```

O método `getBBox()` retorna os limites geométricos do conteúdo SVG.

Assim, a função possui uma alternativa caso o atributo `viewBox` não esteja disponível ou não contenha quatro valores válidos.

### 6.5. Função applyViewBox()

A função `applyViewBox()` aplica uma nova região de visualização ao SVG.

```javascript
function applyViewBox(viewBox) {
    currentViewBox = { ...viewBox };

    activeSvg.setAttribute(
        "viewBox",
        `${viewBox.x} ${viewBox.y} ${viewBox.width} ${viewBox.height}`
    );
}
```

Primeiro, a região recebida é copiada para `currentViewBox`.

O operador spread (`...`) cria uma cópia dos valores do objeto.

Depois, o método `setAttribute()` atualiza o atributo `viewBox` do SVG ativo.

Como o `viewBox` determina qual região do desenho será apresentada, sua alteração permite controlar a ampliação e o enquadramento.

### 6.6. Função zoom()

A função `zoom()` calcula uma nova região de visualização.

Código real:

```javascript
function zoom(factor, anchor) {
    const width = Math.min(
        initialViewBox.width * 10,
        Math.max(
            initialViewBox.width / 10,
            currentViewBox.width * factor
        )
    );

    const height = Math.min(
        initialViewBox.height * 10,
        Math.max(
            initialViewBox.height / 10,
            currentViewBox.height * factor
        )
    );

    const scaleX = width / currentViewBox.width;
    const scaleY = height / currentViewBox.height;

    applyViewBox({
        x: anchor.x - (anchor.x - currentViewBox.x) * scaleX,
        y: anchor.y - (anchor.y - currentViewBox.y) * scaleY,
        width,
        height
    });
}
```

A função recebe dois parâmetros:

| Parâmetro | Finalidade |
|---|---|
| `factor` | Fator que determina a alteração da escala |
| `anchor` | Ponto de referência utilizado durante o zoom |

#### Limites de ampliação

O código calcula novas dimensões para a região visualizada.

A utilização de `Math.min()` e `Math.max()` limita a largura e a altura em relação à região inicial.

Os limites são:

- Dimensão mínima: um décimo da dimensão inicial.
- Dimensão máxima: dez vezes a dimensão inicial.

Isso impede que a visualização seja ampliada ou reduzida indefinidamente.

#### Cálculo da escala

```javascript
const scaleX = width / currentViewBox.width;
const scaleY = height / currentViewBox.height;
```

Essas variáveis representam a proporção entre a nova dimensão e a dimensão atualmente visualizada.

#### Aplicação da nova região

```javascript
applyViewBox({
    x: anchor.x - (anchor.x - currentViewBox.x) * scaleX,
    y: anchor.y - (anchor.y - currentViewBox.y) * scaleY,
    width,
    height
});
```

A função calcula uma nova posição e aplica a região atualizada ao SVG.

O ponto `anchor` funciona como referência para manter o enquadramento durante a ampliação ou redução.

### 6.7. Função setupControls()

Essa função configura os eventos de movimentação do SVG.

Código real:

```javascript
function setupControls(svg) {
    if (controlledSvgs.has(svg)) return;

    controlledSvgs.add(svg);

    let drag;

    svg.addEventListener("pointerdown", (event) => {
        if (event.button !== 0) return;

        drag = {
            pointerId: event.pointerId,
            x: event.clientX,
            y: event.clientY,
            viewBox: { ...currentViewBox }
        };

        svg.setPointerCapture(event.pointerId);
    });

    svg.addEventListener("pointermove", (event) => {
        if (!drag || drag.pointerId !== event.pointerId) return;

        const bounds = svg.getBoundingClientRect();

        applyViewBox({
            ...drag.viewBox,
            x: drag.viewBox.x -
                ((event.clientX - drag.x) / bounds.width) *
                drag.viewBox.width,
            y: drag.viewBox.y -
                ((event.clientY - drag.y) / bounds.height) *
                drag.viewBox.height
        });
    });

    svg.addEventListener("pointerup", () => {
        drag = undefined;
    });

    svg.addEventListener("pointercancel", () => {
        drag = undefined;
    });
}
```

#### Evitar registro duplicado

```javascript
if (controlledSvgs.has(svg)) return;

controlledSvgs.add(svg);
```

O `WeakSet` verifica se o SVG já recebeu os controles.

Se já estiver registrado, a função retorna sem adicionar os mesmos eventos novamente.

#### Evento pointerdown

```javascript
svg.addEventListener("pointerdown", (event) => {
    if (event.button !== 0) return;

    drag = {
        pointerId: event.pointerId,
        x: event.clientX,
        y: event.clientY,
        viewBox: { ...currentViewBox }
    };

    svg.setPointerCapture(event.pointerId);
});
```

O evento `pointerdown` ocorre quando uma interação com o ponteiro é iniciada.

O código verifica:

```javascript
if (event.button !== 0) return;
```

Isso restringe o início da movimentação ao botão principal do ponteiro, normalmente o botão esquerdo do mouse.

Depois, são armazenadas informações da interação:

- Identificador do ponteiro.
- Posição inicial horizontal.
- Posição inicial vertical.
- Região de visualização existente no início do arraste.

O método `setPointerCapture()` mantém os eventos do ponteiro associados ao SVG durante a interação.

#### Evento pointermove

```javascript
svg.addEventListener("pointermove", (event) => {
    if (!drag || drag.pointerId !== event.pointerId) return;

    const bounds = svg.getBoundingClientRect();

    applyViewBox({
        ...drag.viewBox,
        x: drag.viewBox.x -
            ((event.clientX - drag.x) / bounds.width) *
            drag.viewBox.width,
        y: drag.viewBox.y -
            ((event.clientY - drag.y) / bounds.height) *
            drag.viewBox.height
    });
});
```

O evento `pointermove` ocorre quando o ponteiro se movimenta.

O código verifica se existe uma operação de arraste ativa e se o identificador do ponteiro corresponde ao que iniciou a interação.

Depois, utiliza `getBoundingClientRect()` para obter as dimensões do SVG na tela.

A diferença entre a posição atual e a posição inicial do ponteiro é convertida em deslocamento dentro do sistema de coordenadas do SVG.

Por fim, `applyViewBox()` atualiza a região apresentada.

Esse processo permite arrastar o diagrama dentro da janela ampliada.

#### Eventos pointerup e pointercancel

```javascript
svg.addEventListener("pointerup", () => {
    drag = undefined;
});

svg.addEventListener("pointercancel", () => {
    drag = undefined;
});
```

Os dois eventos encerram o estado de movimentação.

- `pointerup`: ocorre quando a interação com o ponteiro termina.
- `pointercancel`: ocorre quando a interação é cancelada pelo navegador ou dispositivo.

Ao definir `drag` como `undefined`, o código indica que não existe mais uma operação de arraste ativa.

### 6.8. Função setupDialogControls()

Essa função configura os controles da janela ampliada.

Ela utiliza os botões de zoom e o evento `wheel` para permitir a alteração da visualização.

#### Conversão de coordenadas

```javascript
const pointAt = (event) => {
    const point = activeSvg.createSVGPoint();

    point.x = event.clientX;
    point.y = event.clientY;

    return point.matrixTransform(
        activeSvg.getScreenCTM().inverse()
    );
};
```

O evento `wheel` fornece coordenadas relativas à tela.

Entretanto, a função `zoom()` trabalha com coordenadas internas do SVG.

O método `createSVGPoint()` cria um ponto SVG.

O método `getScreenCTM()` obtém a matriz de transformação entre as coordenadas do SVG e as coordenadas da tela.

A chamada `inverse()` obtém a matriz inversa.

Por fim, `matrixTransform()` converte o ponto para o sistema de coordenadas do SVG.

Essa conversão permite utilizar a posição do cursor como referência do zoom.

#### Botão de aumentar zoom

```javascript
dialog.querySelector("[data-zoom-in]").addEventListener("click", () => {
    zoom(1 / zoomStep, {
        x: currentViewBox.x + currentViewBox.width / 2,
        y: currentViewBox.y + currentViewBox.height / 2
    });
});
```

O seletor `[data-zoom-in]` localiza o botão responsável por ampliar a visualização.

A função `zoom()` recebe o inverso de `zoomStep`, diminuindo as dimensões da região visualizada e, consequentemente, ampliando o conteúdo.

O ponto de referência utilizado é o centro da região atual.

#### Botão de diminuir zoom

```javascript
dialog.querySelector("[data-zoom-out]").addEventListener("click", () => {
    zoom(zoomStep, {
        x: currentViewBox.x + currentViewBox.width / 2,
        y: currentViewBox.y + currentViewBox.height / 2
    });
});
```

O botão de diminuir zoom utiliza o próprio valor de `zoomStep`.

Como a região visualizada fica maior, o conteúdo aparece reduzido.

#### Botão de redefinir zoom

```javascript
dialog.querySelector("[data-zoom-reset]").addEventListener("click", () => {
    applyViewBox(initialViewBox);
});
```

Esse botão restaura a região inicial armazenada em `initialViewBox`.

Dessa forma, o usuário pode retornar ao enquadramento original sem fechar o visualizador.

#### Zoom pela roda do mouse

```javascript
dialog.querySelector(".architecture-dialog-viewport").addEventListener(
    "wheel",
    (event) => {
        event.preventDefault();

        zoom(
            Math.exp(event.deltaY * wheelZoomSpeed),
            pointAt(event)
        );
    },
    { passive: false }
);
```

O evento `wheel` permite controlar o zoom utilizando a roda do mouse.

O método `preventDefault()` impede o comportamento padrão associado ao evento naquela área.

A expressão:

```javascript
Math.exp(event.deltaY * wheelZoomSpeed)
```

calcula o fator de ampliação ou redução a partir do deslocamento da roda.

A função `pointAt(event)` determina o ponto do SVG correspondente à posição do cursor.

A opção:

```javascript
{ passive: false }
```

permite que o listener utilize `preventDefault()`.

**Observação:** o código implementa zoom pela roda do mouse e movimentação por eventos de ponteiro. Não existe uma implementação específica de gesto de pinça (*pinch-to-zoom*) com dois dedos.

### 6.9. Função restoreDiagram()

Essa função restaura o SVG depois que o visualizador é fechado.

Código real:

```javascript
function restoreDiagram(dialog) {
    if (!activeSvg) return;

    if (placeholder?.parentNode) {
        placeholder.parentNode.replaceChild(activeSvg, placeholder);
    }

    for (const [name, value] of Object.entries(originalAttributes)) {
        if (value === null) {
            activeSvg.removeAttribute(name);
        } else {
            activeSvg.setAttribute(name, value);
        }
    }

    dialog.querySelector(
        ".architecture-dialog-viewport"
    ).replaceChildren();

    activeSvg = undefined;
    placeholder = undefined;
    originalAttributes = undefined;
    initialViewBox = undefined;
    currentViewBox = undefined;
}
```

Primeiro, a função verifica se existe um SVG ativo.

```javascript
if (!activeSvg) return;
```

Depois, verifica se o marcador da posição original ainda está associado ao DOM:

```javascript
if (placeholder?.parentNode) {
    placeholder.parentNode.replaceChild(activeSvg, placeholder);
}
```

O operador `?.` é conhecido como *optional chaining*. Ele permite acessar `parentNode` somente se `placeholder` existir.

O método `replaceChild()` substitui o comentário pelo SVG original, devolvendo o elemento à posição anterior.

#### Restauração dos atributos

Quando o visualizador é aberto, alguns atributos do SVG são modificados.

A função percorre os atributos originalmente armazenados em `originalAttributes`:

```javascript
for (const [name, value] of Object.entries(originalAttributes)) {
    if (value === null) {
        activeSvg.removeAttribute(name);
    } else {
        activeSvg.setAttribute(name, value);
    }
}
```

Os atributos são restaurados conforme seus valores originais.

Se o atributo não existia anteriormente, ele é removido. Caso existisse, seu valor original é reaplicado.

#### Limpeza do estado

Ao final:

```javascript
activeSvg = undefined;
placeholder = undefined;
originalAttributes = undefined;
initialViewBox = undefined;
currentViewBox = undefined;
```

As referências utilizadas durante a visualização são liberadas.

Isso permite que o visualizador seja utilizado novamente.

### 6.10. Função ensureDialog()

Essa função verifica se o diálogo já existe e, caso não exista, cria a estrutura HTML necessária.

Código real:

```javascript
function ensureDialog() {
    let dialog = document.getElementById(dialogId);

    if (dialog) return dialog;

    dialog = document.createElement("dialog");

    dialog.id = dialogId;
    dialog.setAttribute("aria-label", "Diagrama da arquitetura");

    dialog.innerHTML = `
      <div class="architecture-dialog-content">
        <div class="architecture-dialog-toolbar">
          <strong>Arquitetura ShopBrasil</strong>
          <button type="button" data-zoom-out aria-label="Diminuir zoom">−</button>
          <button type="button" data-zoom-in aria-label="Aumentar zoom">+</button>
          <button type="button" data-zoom-reset aria-label="Redefinir zoom" title="Redefinir zoom">↺</button>
          <button type="button" data-close aria-label="Fechar" title="Fechar">×</button>
        </div>
        <div class="architecture-dialog-viewport"></div>
      </div>
    `;

    document.body.append(dialog);

    dialog.querySelector("[data-close]").addEventListener(
        "click",
        () => dialog.close()
    );

    setupDialogControls(dialog);

    dialog.addEventListener("click", (event) => {
        if (event.target === dialog) dialog.close();
    });

    dialog.addEventListener("close", () => restoreDiagram(dialog));

    return dialog;
}
```

#### Verificação da existência do diálogo

```javascript
let dialog = document.getElementById(dialogId);

if (dialog) return dialog;
```

O código procura um elemento com o identificador `architecture-diagram-dialog`.

Se já existir, ele é reutilizado.

Isso evita criar uma nova janela a cada clique em um diagrama.

#### Construção da interface

Caso o diálogo ainda não exista, o código cria um elemento:

```javascript
dialog = document.createElement("dialog");
```

O elemento HTML `dialog` representa uma janela de diálogo.

O conteúdo é construído utilizando `innerHTML`.

A estrutura contém:

| Elemento | Finalidade |
|---|---|
| `.architecture-dialog-content` | Contêiner principal |
| `.architecture-dialog-toolbar` | Barra superior de controles |
| `data-zoom-out` | Botão para reduzir a visualização |
| `data-zoom-in` | Botão para ampliar a visualização |
| `data-zoom-reset` | Botão para restaurar o zoom |
| `data-close` | Botão para fechar a janela |
| `.architecture-dialog-viewport` | Área que recebe o SVG |

Os atributos `aria-label` fornecem descrições para tecnologias assistivas.

#### Inserção no documento

```javascript
document.body.append(dialog);
```

O diálogo é inserido no corpo da página.

#### Configuração do botão de fechamento

```javascript
dialog.querySelector("[data-close]").addEventListener(
    "click",
    () => dialog.close()
);
```

O botão com o atributo `data-close` fecha o diálogo.

O método `close()` encerra a janela modal.

#### Configuração dos controles

```javascript
setupDialogControls(dialog);
```

Essa chamada registra os eventos dos botões de zoom e da roda do mouse.

#### Fechamento ao clicar fora do conteúdo

```javascript
dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
});
```

O código verifica se o clique ocorreu diretamente no elemento `dialog`.

Quando isso acontece, a janela é fechada.

#### Restauração após o fechamento

```javascript
dialog.addEventListener("close", () => restoreDiagram(dialog));
```

Quando o diálogo é fechado, a função `restoreDiagram()` é executada.

Essa etapa garante que o SVG retorne à sua posição original e tenha seus atributos restaurados.

### 6.11. Função openViewer()

A função `openViewer()` é responsável por abrir o visualizador ampliado.

Código real:

```javascript
function openViewer(svg) {
    if (activeSvg) return;

    const dialog = ensureDialog();

    activeSvg = svg;

    originalAttributes = Object.fromEntries(
        ["viewBox", "width", "height", "style", "preserveAspectRatio"].map(
            (name) => [name, svg.getAttribute(name)]
        )
    );

    initialViewBox = parseViewBox(svg);
    currentViewBox = { ...initialViewBox };

    placeholder = document.createComment(
        "diagrama movido temporariamente para o popup"
    );

    svg.parentNode.insertBefore(placeholder, svg);

    dialog.querySelector(
        ".architecture-dialog-viewport"
    ).replaceChildren(svg);

    svg.setAttribute("width", "100%");
    svg.setAttribute("height", "100%");

    svg.style.maxWidth = "none";
    svg.style.maxHeight = "none";

    applyViewBox(initialViewBox);
    setupControls(svg);

    dialog.showModal();
}
```

A função recebe como argumento o SVG que será exibido.

#### Verificação de visualizador ativo

```javascript
if (activeSvg) return;
```

Essa condição impede que outro diagrama seja aberto enquanto já existe um SVG ativo no visualizador.

#### Obtenção do diálogo

```javascript
const dialog = ensureDialog();
```

A função garante que o elemento `dialog` exista antes de utilizá-lo.

#### Armazenamento dos atributos originais

```javascript
originalAttributes = Object.fromEntries(
    ["viewBox", "width", "height", "style", "preserveAspectRatio"].map(
        (name) => [name, svg.getAttribute(name)]
    )
);
```

O método `map()` cria pares contendo o nome e o valor de cada atributo.

Depois, `Object.fromEntries()` transforma esses pares em um objeto.

Os atributos armazenados são:

- `viewBox`
- `width`
- `height`
- `style`
- `preserveAspectRatio`

Eles serão restaurados quando o diálogo for fechado.

#### Armazenamento da região inicial

```javascript
initialViewBox = parseViewBox(svg);
currentViewBox = { ...initialViewBox };
```

A função `parseViewBox()` obtém a região inicial do SVG.

O resultado é armazenado em `initialViewBox`.

Em seguida, uma cópia é criada em `currentViewBox`, que será atualizada durante as operações de zoom e movimentação.

#### Criação do placeholder

```javascript
placeholder = document.createComment(
    "diagrama movido temporariamente para o popup"
);

svg.parentNode.insertBefore(placeholder, svg);
```

O método `createComment()` cria um comentário HTML.

O método `insertBefore()` insere esse comentário imediatamente antes do SVG.

Esse comentário funciona como um marcador da posição original do elemento.

#### Movimentação do SVG

```javascript
dialog.querySelector(
    ".architecture-dialog-viewport"
).replaceChildren(svg);
```

O método `replaceChildren()` substitui os elementos filhos da área de visualização pelo SVG.

O elemento original é movido para dentro do diálogo. Não é criada uma cópia do desenho.

#### Ajuste das dimensões

```javascript
svg.setAttribute("width", "100%");
svg.setAttribute("height", "100%");

svg.style.maxWidth = "none";
svg.style.maxHeight = "none";
```

Essas alterações permitem que o SVG ocupe o espaço disponível na área de visualização.

#### Aplicação da visualização inicial

```javascript
applyViewBox(initialViewBox);
```

A região inicial é aplicada ao SVG.

#### Configuração da movimentação

```javascript
setupControls(svg);
```

Essa chamada registra os eventos necessários para movimentar o diagrama com o ponteiro.

#### Abertura da janela

```javascript
dialog.showModal();
```

O método `showModal()` abre o elemento `dialog` como uma janela modal.

A partir desse momento, o usuário pode interagir com o diagrama ampliado.

### 6.12. Função makeDiagramsInteractive()

Essa função identifica os diagramas Mermaid que já possuem SVG e adiciona os recursos de interação.

Código real:

```javascript
function makeDiagramsInteractive() {
    document.querySelectorAll(".mermaid").forEach((diagram) => {
        const svg = diagram.querySelector("svg");

        if (!svg || diagram.dataset.viewerInteractive) return;

        diagram.dataset.viewerInteractive = "true";

        diagram.classList.add("architecture-clickable");

        diagram.setAttribute("role", "button");
        diagram.setAttribute("tabindex", "0");

        diagram.setAttribute(
            "aria-label",
            "Abrir diagrama da arquitetura em visualização ampliada"
        );

        diagram.setAttribute("aria-haspopup", "dialog");

        diagram.addEventListener("click", () => openViewer(svg));

        diagram.addEventListener("keydown", (event) => {
            if (event.key !== "Enter" && event.key !== " ") return;

            event.preventDefault();

            openViewer(svg);
        });
    });
}
```

#### Localização dos diagramas

```javascript
document.querySelectorAll(".mermaid")
```

Encontra todos os elementos que possuem a classe `mermaid`.

#### Localização do SVG

```javascript
const svg = diagram.querySelector("svg");
```

Procura o SVG gerado pelo Mermaid dentro do elemento.

#### Verificação de renderização e configuração anterior

```javascript
if (!svg || diagram.dataset.viewerInteractive) return;
```

A função verifica duas condições:

- Se ainda não existe um SVG, o diagrama não está pronto para receber os controles.
- Se o atributo `viewerInteractive` já existe, o diagrama já foi configurado.

#### Marcação do diagrama

```javascript
diagram.dataset.viewerInteractive = "true";
```

Registra que o elemento já recebeu os controles de interação.

#### Adição da classe CSS

```javascript
diagram.classList.add("architecture-clickable");
```

A classe permite aplicar os estilos definidos em `architecture-viewer.css`.

#### Atributos de acessibilidade

```javascript
diagram.setAttribute("role", "button");
diagram.setAttribute("tabindex", "0");
```

O atributo `role="button"` informa às tecnologias assistivas que o elemento funciona como um controle interativo.

O atributo `tabindex="0"` permite que ele receba foco pela navegação com teclado.

O atributo `aria-label` descreve a funcionalidade do elemento.

Já `aria-haspopup="dialog"` informa que a interação abre uma janela de diálogo.

#### Registro do clique

```javascript
diagram.addEventListener("click", () => openViewer(svg));
```

Quando o usuário clica no diagrama, o visualizador é aberto.

#### Interação pelo teclado

```javascript
diagram.addEventListener("keydown", (event) => {
    if (event.key !== "Enter" && event.key !== " ") return;

    event.preventDefault();

    openViewer(svg);
});
```

O código permite abrir o visualizador utilizando:

- `Enter`
- Barra de espaço

Isso melhora a acessibilidade para pessoas que navegam utilizando o teclado.

### 6.13. MutationObserver no visualizador

No final do arquivo:

```javascript
const observer = new MutationObserver(makeDiagramsInteractive);

observer.observe(document.documentElement, {
    childList: true,
    subtree: true
});
```

O observador monitora alterações no DOM e executa `makeDiagramsInteractive()` quando detecta mudanças.

A função procura diagramas que já possuem SVG e ainda não receberam os controles.

O arquivo também registra:

```javascript
document.addEventListener(
    "DOMContentLoaded",
    makeDiagramsInteractive
);

makeDiagramsInteractive();
```

Essas chamadas permitem configurar diagramas disponíveis durante o carregamento inicial.

O observador complementa esse processo, detectando alterações posteriores na árvore DOM.

A diferença entre os observadores dos dois arquivos é:

| Arquivo | O que observa | O que executa |
|---|---|---|
| `mermaid-init.js` | Alterações no DOM que podem introduzir diagramas pendentes | `renderPendingDiagrams()` |
| `architecture-viewer.js` | Alterações no DOM que podem introduzir diagramas já renderizados | `makeDiagramsInteractive()` |

---

## 7. Como os dois arquivos trabalham em conjunto?

Os arquivos possuem responsabilidades distintas e complementares.

O `mermaid-init.js` transforma as definições textuais em elementos SVG.

O `architecture-viewer.js` identifica os SVG gerados e adiciona funcionalidades de visualização ampliada.

O funcionamento pode ser dividido em etapas.

### Etapa 1 — Declaração do diagrama

O desenvolvedor escreve o diagrama no documento Markdown utilizando a sintaxe Mermaid.

Exemplo:

````markdown
```mermaid
flowchart TD
    A[Frontend] --> B[NGINX]
    B --> C[Backend Flask]
    C --> D[PostgreSQL]
```
````

### Etapa 2 — Geração da página

O MkDocs converte o Markdown em HTML e disponibiliza os arquivos JavaScript registrados em `extra_javascript`.

### Etapa 3 — Inicialização do Mermaid

O `mermaid-init.js` identifica os elementos com a classe `.mermaid` que ainda não foram processados.

### Etapa 4 — Preparação e renderização

O script prepara o conteúdo textual, importa a biblioteca Mermaid e executa `mermaid.run()`.

A biblioteca interpreta a definição e gera um SVG.

### Etapa 5 — Identificação dos SVG

O `architecture-viewer.js` identifica os diagramas que possuem SVG.

### Etapa 6 — Registro das interações

São adicionados eventos de clique e teclado, além dos atributos necessários para acessibilidade.

### Etapa 7 — Abertura do diálogo

Quando o usuário interage com o diagrama, o SVG original é movido temporariamente para dentro do elemento `dialog`.

### Etapa 8 — Interação com o diagrama

Na janela ampliada, o usuário pode:

- Ampliar utilizando o botão de zoom.
- Reduzir utilizando o botão de zoom.
- Redefinir a visualização.
- Utilizar a roda do mouse para controlar o zoom.
- Arrastar o diagrama utilizando o ponteiro.

### Etapa 9 — Restauração

Quando o diálogo é fechado, o SVG retorna à posição original e os atributos modificados são restaurados.

---

## 8. Exemplo de utilização na documentação

Depois que os scripts estiverem integrados ao MkDocs, basta declarar um diagrama Mermaid em um arquivo Markdown.

Exemplo:

````markdown
## Arquitetura da aplicação

O diagrama abaixo representa a comunicação entre os principais
componentes da aplicação.

```mermaid
flowchart TD
    A[Usuário] --> B[Frontend React]
    B --> C[NGINX]
    C --> D[API Flask]
    D --> E[PostgreSQL]
```
````

Quando a página for gerada e aberta no navegador:

1. O Mermaid será carregado pelo script personalizado.
2. A definição textual será convertida em SVG.
3. O visualizador identificará o diagrama renderizado.
4. O usuário poderá clicar no diagrama para abrir a janela ampliada.

O conteúdo Mermaid deve estar corretamente formatado para que a biblioteca consiga interpretá-lo.

---

## 9. Boas práticas para JavaScript no MkDocs

### 9.1. Separar responsabilidades

Cada arquivo deve possuir uma responsabilidade bem definida.

No projeto:

- `mermaid-init.js` cuida da renderização.
- `architecture-viewer.js` cuida da visualização ampliada.

Essa separação facilita a manutenção e reduz o acoplamento entre as funcionalidades.

### 9.2. Evitar variáveis globais desnecessárias

O uso de IIFEs permite manter as variáveis e funções dentro de um escopo próprio.

Isso reduz a possibilidade de conflitos com outros scripts carregados na documentação.

### 9.3. Evitar registro duplicado de eventos

O projeto utiliza duas estratégias:

- `dataset.viewerInteractive` identifica diagramas que já receberam os controles de interação.
- `WeakSet` identifica SVG que já receberam os eventos de movimentação.

Esses mecanismos evitam configurações repetidas.

### 9.4. Tratar operações assíncronas

Operações de importação e renderização devem considerar possíveis falhas.

O projeto utiliza `try`, `catch`, `finally`, `async` e `await` para organizar esse fluxo.

### 9.5. Observar alterações no DOM quando necessário

O `MutationObserver` permite identificar elementos adicionados depois do carregamento inicial da página.

Entretanto, os observadores devem ser utilizados com uma finalidade clara, pois alterações frequentes no DOM podem provocar muitas execuções de callbacks.

### 9.6. Considerar acessibilidade

Elementos interativos devem oferecer alternativas para usuários que navegam com teclado ou utilizam tecnologias assistivas.

O visualizador utiliza:

- `role="button"`.
- `tabindex="0"`.
- `aria-label`.
- `aria-haspopup`.
- Eventos `keydown` para as teclas `Enter` e espaço.

### 9.7. Considerar segurança

O projeto configura o Mermaid com:

```javascript
securityLevel: "loose"
```

Essa configuração utiliza um nível de segurança menos restritivo.

Por isso, as definições Mermaid devem ser provenientes de conteúdo confiável.

Também é importante evitar inserir conteúdo arbitrário de usuários por meio de `innerHTML`.

No visualizador, o `innerHTML` é utilizado para criar uma estrutura HTML fixa, definida pelo próprio código do projeto.

### 9.8. Manter a consistência das dependências

A versão da biblioteca Mermaid deve ser mantida consistente entre a configuração do MkDocs e os scripts personalizados.

Atualmente, o `mkdocs.yml` registra Mermaid 11, enquanto `mermaid-init.js` importa Mermaid 10.9.3.

Essa duplicidade deve ser avaliada em uma manutenção futura para evitar carregamento redundante e possíveis incompatibilidades.

---

## 10. Conclusão

JavaScript amplia as funcionalidades da documentação gerada pelo MkDocs, permitindo implementar recursos que vão além da apresentação estática de arquivos Markdown.

No projeto, os dois arquivos personalizados trabalham em conjunto:

- `mermaid-init.js` identifica, prepara e renderiza os diagramas Mermaid.
- `architecture-viewer.js` adiciona uma janela ampliada, controles de zoom, movimentação e restauração dos diagramas.

A implementação utiliza recursos importantes do JavaScript moderno, como IIFEs, funções, manipulação do DOM, eventos, `Promise`, `async`, `await`, importação dinâmica, `MutationObserver` e `WeakSet`.

Com essa organização, a documentação consegue apresentar diagramas interativos sem exigir que o usuário abra ferramentas externas para ampliar ou analisar sua arquitetura.

## Referências

- [Documentação oficial do JavaScript — MDN](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript)
- [Documentação do DOM — MDN](https://developer.mozilla.org/pt-BR/docs/Web/API/Document_Object_Model)
- [MutationObserver — MDN](https://developer.mozilla.org/pt-BR/docs/Web/API/MutationObserver)
- [WeakSet — MDN](https://developer.mozilla.org/pt-BR/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)
- [Element: dialog — MDN](https://developer.mozilla.org/pt-BR/docs/Web/HTML/Element/dialog)
- [SVG — MDN](https://developer.mozilla.org/pt-BR/docs/Web/SVG)
- [Mermaid — Documentação oficial](https://mermaid.js.org/)
- [Mermaid — Usage e API de renderização](https://mermaid.js.org/config/usage.html)
- [MkDocs — Documentação oficial](https://www.mkdocs.org/)