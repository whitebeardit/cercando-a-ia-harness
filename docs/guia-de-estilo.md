# Guia de estilo

## Voz
Sênior e experiente, sem arrogância. Escreve quem já quebrou e reconstruiu sistemas; não quem vende. Concreto antes de
abstrato; mecanismo antes de conselho; caso real antes de princípio. Primeira pessoa do plural para a Whitebeard ("nós"),
primeira do singular só na abertura e no "Sobre o autor".

## Estrutura de capítulo
tensão (o que dói) → mecanismo (por que dói) → artefato (o arquivo real) → caso real → honestidade (o que ainda não
sabemos) → "você consegue" (o que fazer hoje). Uma frase-regra citável por capítulo. A ordem dos dois últimos mudou em
16/09/2026 (AD-053): a caixa Honestidade fica colada à evidência que ela qualifica, e o capítulo fecha em ação — nunca
no meio de uma seção, nunca depois do "você consegue".

## Apêndice (12/09/2026, AD-042)
Apêndice é consulta, não leitura: quem chega tem uma pergunta e o terminal aberto. Por isso ele **não** segue a
estrutura de capítulo — sem tensão, sem mecanismo, sem caso real; o único fecho é "Como começar amanhã", quando há
o que fazer. Regras, medidas por `tools/check-apendice.py` na prosa (tabelas, painéis e blocos de código ficam de
fora; caixas contam):
- **Voz**: imperativo, segunda pessoa, presente. Cada seção abre com o que o leitor faz ou recebe — nunca com o que
  um capítulo disse.
- **Remissão**: no máximo uma a capítulo ou apêndice por parágrafo, sempre para onde se aprende mais; ≤ 6 por mil
  palavras no arquivo. Proibido "nenhum capítulo cita", "o capítulo X não imprime", "em lugar nenhum": é
  escrituração da produção, e vai para `docs/`.
- **Frase**: média ≤ 20 palavras; nenhuma acima de 40; no máximo um par de travessões por frase.
- **Prova**: a afirmação fica na prosa; o comando que a mediu entra uma vez, numa tabela "O que medimos" no fim do
  apêndice ou no título do painel. A regra de prova do autor não muda: frase literal só depois de `grep -c`.
- **Ligação** (12/09/2026, AD-044): referência é consulta, mas continua sendo texto, e texto tem de ligar. Cada seção
  abre dizendo o que está em jogo e fecha dizendo o que o leitor leva. A medição que sustenta uma ausência é **narrada
  na frase** ("procurei nos vinte e cinco arquivos e no commit inteiro, e não há nenhum"), nunca delegada a um ponteiro
  seco como "(E.9)" — quem lê corrido para no parêntese e não recebe nada; a tabela fica como consulta, não como
  destino. Cortar para caber em página corta primeiro a oração que explica: quando a conta não fechar, tire um painel
  ou peça a página, não a ligação.
  Coesão **não tem métrica** aqui. Duas foram testadas em 12/09 — frase que abre retomando a anterior, frase que
  repete termo da anterior — e nenhuma separa prosa ligada de prosa picada: pela segunda, a versão reprovada pelo
  fundador pontuava melhor que a reescrita. Quem julga é o `leitor-teste`, na pergunta de leitura corrida (piso 4), e
  o `book-reviewer` no gate B.
- **Honestidade**: só se passar no critério da caixa (muda o que o leitor faz na segunda-feira?); senão, uma linha
  "Limite:" no fim da seção.
Leitor-teste de apêndice responde a duas perguntas: consulta ("acho o que vim buscar?") e leitura corrida ("leio
de ponta a ponta sem tropeçar?").

## Caixas (fenced divs)
`.caso-real` (com atributos da política de evidência) · `.tech` "Para quem é técnico" · `.analogia` · `.honesto` "Honestidade".
O rótulo é inserido pelo filtro como texto — não depende de CSS.

**Critério da caixa `.honesto` (31/08/2026).** Ela existe para o leitor saber onde o método ainda não se sustenta —
não para prestar contas da produção do livro. Antes de escrever uma, responda: *isto muda o que o leitor faz na
segunda-feira, ou é bastidor da nossa operação?* Entra: lacuna do método que o capítulo ensina ("não fechamos essa
fase e eis o que falta"), limite da evidência ("um caso não prova o padrão"), e regra que nós mesmos furamos.
**Não entra**: pendência administrativa nossa (autorização a anexar, artefato a arquivar, tarefa em aberto), nem
contabilidade de rodadas de revisão. O fundador removeu a caixa do cap. 80 por esse motivo: era verdadeira e não
interessava a quem lê para aprender. Se a caixa não sobrevive à pergunta, a informação vai para `docs/`, não para
o livro.
**Três regras a mais (16/09/2026, AD-053), tiradas da leitura das 24 caixas como leitor** (parecer em
`.specs/plans/2026-09-16-revisao-caixas-honestidade.md`):
- **A caixa boa diz o que o leitor não vai ver rodando** (laboratório × serviço real: "o laboratório não emite
  traces", "cinco de seis regras ainda `inferred`") **ou o que a evidência não prova e o que provaria** ("uma taxa
  exigiria grupo sem revisor, falso positivo e defeito escapado"). A caixa ruim diz o que nós ainda não fizemos —
  isso é bastidor, mesmo quando é verdade.
- **Uma casa por confissão.** Cada lacuna é confessada num capítulo só — o que ensina o mecanismo —, e os outros
  remetem em meia frase ou nada: política gerenciada no cap. 4; diff de contrato no CI no cap. 6; *mutation testing*
  no cap. 7; "a pesquisa não mede o cerco" no cap. 1.
- **O refrão "quando tivermos, o número entra aqui" só no cap. 1.** Repetido, ele vira placeholder de segunda edição
  e o leitor sente que comprou um rascunho. Dito uma vez, é a promessa do livro.
Epígrafe (só na abertura e no "Sobre o autor"): `::: {.epigrafe}` com assinatura em `[— …]{.assinatura}` (sem assinatura no "Sobre o autor", onde o capítulo já identifica o autor); itálico, sem borda, sem rótulo (CSS em `styles/`).

## Palavras e construções proibidas
Enchimento: "nos dias de hoje", "cada vez mais", "é importante destacar", "nesse contexto", "com foco em resultados",
"soluções inovadoras", "transformação digital", "gerar valor". Guru: "isso vai mudar tudo", "ninguém está falando disso",
"o segredo", "você está fazendo tudo errado", "a IA vai substituir". Marketing: "revolucionário", "disruptivo",
"potencialize", "jornada", "o futuro chegou". Abstratas sem mecanismo: inovação, eficiência, escalabilidade, excelência,
potencial, valor. Também proibido no texto final: ```mermaid (figura estática no lugar).

## Forma (Kindle + impresso)
Código ≤ 88 colunas, sempre injetado. Tabelas ≤ 4 colunas (5+ viram lista no EPUB). Sem cor semântica: P&B. Figuras com
`alt`. Capítulo ≤ 18 páginas. Títulos: sentence case. Números: "US$ 8 mil", "1,63 s" (vírgula decimal).

## Figuras e ilustrações
- **Diagrama de estrutura** (casas, fluxos, sequências) nasce de código: `assets/figuras/<nome>.mmd`, tema neutro, caixas brancas com traço
  preto, rótulos em português, fonte ≥ 20 px no init (legível a 5,5"). Nunca ```mermaid no texto.
- **Ilustração conceitual** (abertura de capítulo, analogia) pode ser gerada por IA, com o bloco de estilo da série (tinta P&B, fundo
  branco puro, **zero texto** na imagem, paisagem 3:2). Entra só depois de `node tools/trace-figure.mjs` (limiar → vetor) e com
  ferramenta, data e termos registrados em `assets/figuras/README.md`. Uma abertura por capítulo, no máximo três figuras por capítulo.
- Toda figura tem legenda (vira alt text no EPUB) que diz o que a imagem **mostra**, não o que ela "representa". Rejeitar: foto
  realista, cor, cartoon, texto em inglês dentro da imagem, gradiente, área grande de preto chapado.

## Citações no texto
No máximo quatro citações `[Chave, ano]` por seção **em prosa**; tabelas que citam uma fonte por linha (ferramentas, estudos) são
estruturais e não entram na conta — o gate é a leitura, não o número.

## Documentos injetados
Documento Markdown real (contexto canônico, spec, tasks, relatório do Verifier, skill, agente) entra como **painel renderizado** (`render: doc`): cabeçalho com repositório · caminho, conteúdo formatado, sem entrar no sumário. Código (bash, yaml, python, C#) continua como bloco de código. Cru só o trecho em que a sintaxe é a lição — a linha de
import `@AGENTS.md`, um cabeçalho `paths:` isolado —, e o corpo do mesmo documento vai renderizado num painel ao lado;
o painel renderizado já preserva front matter como bloco YAML, então `paths:` e `enforced-by` continuam visíveis
(decisão do fundador, 07/09/2026: nenhum documento Markdown inteiro sai cru).
