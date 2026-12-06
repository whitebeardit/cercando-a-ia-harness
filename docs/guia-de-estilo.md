# Guia de estilo

## Voz
Sênior e experiente, sem arrogância. Escreve quem já quebrou e reconstruiu sistemas; não quem vende. Concreto antes de
abstrato; mecanismo antes de conselho; caso real antes de princípio. Primeira pessoa do plural para a Whitebeard ("nós"),
primeira do singular só na abertura, no "Sobre o autor" e, desde a revisão de voz (AD-055), onde o capítulo traz fala ou
caso do fundador com fonte em `docs/autorizacoes/entrevista-voz.md` (em 20/11/2026: fecho e capítulos 1, 2, 8, 9, 13, 14 e 15).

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

## A régua do autor (19/09/2026, resposta V9 da entrevista de voz)
O que faz o fundador **parar de ler** um texto sobre IA, nas palavras dele: texto sem semântica; texto sem fluidez;
erro em citação; invenção de resultado sem base e sem referência; hype sem fundamento científico verificável, que
diz que uma coisa é melhor que outra ou vende facilidade que na prática não escala e não tem performance; falta de
experiência prática e relato sem base real; falta de coerência e de coesão. E, "mais que tudo", **texto feito para
outra IA ler, não para humanos lerem**. Cada item tem um gate ou um leitor deste repositório: citação em
`check-citations.py` e no `evidence-checker`; resultado sem base na política de evidência; fluidez e coesão no
`leitor-teste` (leitura corrida, piso 4); texto-para-IA no `detector-de-voz`. Quando um gate e essa lista
discordarem, vale a lista.

## Marcas de texto de máquina (19/09/2026, AD-055)
O texto deste livro é escrito por agentes, e prosa de agente se reconhece pela sintaxe antes do vocabulário. Em
19/09/2026 a lista proibida acima passava limpa e, mesmo assim, 33 % das frases dos capítulos 00–16 tinham travessão
(675 de 2 070; 20,3 por mil palavras) e "A cena é composta" estava em 8 capítulos (01–06, 08 e 10). Os tetos
são decisão editorial calibrada no piloto aprovado pelo fundador, não medição de corpus alheio. As marcas
abaixo são medidas por `tools/check-voz.py` (`make voz` para o relatório; `make check` barra só os arquivos de
`docs/voz-revisados.txt`). As caixas `.caso-real` ficam fora: evidência não se reescreve por voz.

**Conferência externa (27/09/2026).** A régua daqui nasceu de dentro, medindo o próprio livro, e por isso foi
conferida contra uma lista feita por outra gente: a skill **no-ai-slop**, de Peter Yang (MIT,
`github.com/petergyang/no-ai-slop`), registrada no vault em `dicas-de-ia/no-ai-slop`. Ela lista dezoito famílias. Sete já eram
medidas pelo `check-voz.py` (antítese, dois-pontos de revelação, listagem negativa, fragmentação dramática, ritmo
robótico, fecho aforístico, travessão) e uma é da política de evidência, que é mais dura que ela (atribuição vaga:
aqui a afirmação sem fonte não entra). Seis mediam **zero** no livro em 27/09/2026 e viraram catraca na lista
proibida acima, para não voltarem no rollout. Duas não eram medidas e viraram as duas linhas novas desta tabela.
Sobram duas que nenhum script pega e ficam com o `detector-de-voz` e o gate B: o gerúndio que finge explicar
("evidenciando", "reforçando") e o **revezamento de sinônimos** — chamar a mesma coisa de "o agente", "o revisor",
"a ferramenta" e "o arquivo" em parágrafos seguidos, por medo de repetir a palavra certa.

Uma regra dela confirma palavra por palavra o que a rodada 9 do detector achou sozinha, sobre o fecho aforístico:
*"delete it, don't rewrite it into a better metaphor, do not preserve the rhythm"*. É a L-071 escrita por outra
pessoa, em outro idioma.

| Marca | Como aparece | A reescrita que resolve | A que só disfarça |
|---|---|---|---|
| Travessão de revelação ou inciso | "Decidi não fazer isso — e essa recusa é o assunto deste livro." | duas frases, ou vírgula quando o inciso é curto; teto de 6 por mil e um par por frase | trocar `—` por `:` ou `;` (a soma dos três também tem teto) ou por vírgula + "e" (teto de 25 % das frases): dois fatos pedem ponto, e ", e" fica para consequência |
| Antítese corretiva | "É uma alegação a verificar, não uma fonte de verdade." · "O problema não é X. É Y." · "Não porque A; porque B." | afirmar Y direto; se X é um engano que o leitor de fato comete, X ganha frase própria com quem o comete | "em vez de X, Y" · "mais do que X, Y" · "longe de ser X" |
| Anúncio numerado | "Três propriedades o definem." · "Primeira: …" | entrar na primeira coisa; o leitor conta sozinho. Lista de verdade vira lista | "Algumas propriedades o definem" |
| Fecho aforístico | parágrafo que termina em "Gate lido é gate testado." | terminar no fato ou na consequência; a **frase-regra** do capítulo é uma, em negrito | alongar o aforismo até dez palavras |
| Avaliação de estrutura vazada no texto | "O caminho do card ao PR termina neste capítulo. **Falta pôr nele** alguém que não escreveu o código…" — o texto fala do capítulo como quem o revisa, dizendo o que ele ainda não tem | cortar: quem é o revisor está na seção que o apresenta, e a regra, na que a define | trocar por outro anúncio ("Este capítulo fecha X com duas coisas: …"), que é o mesmo gesto com outra roupa |
| Molde entre capítulos | "A cena é composta; …" · "Repare no que…" · "É por isso que…" · "cabe numa frase" | cada capítulo abre de um jeito: cena, número, arquivo, pergunta de leitor. Que as cenas de abertura são compostas diz-se **uma vez**, no "como ler" da abertura | sinônimo fixo ("A cena é inventada; …") em todos |
| Dois-pontos de revelação | "Sobra uma regra de processo: …" · "O rigor tem motivo: …" — estava em 24 % a 45 % das frases dos capítulos em 19/09/2026 | dizer a coisa na frase; `:` fica para chamar painel, lista ou citação. Teto de 10 % das frases | pendurar o veredito por ", que é", ", a de que", ", o que" (também tem teto) |
| Rótulo em negrito abrindo parágrafo | "**O checklist é do repositório.** …" três parágrafos seguidos | prosa comum; negrito só na frase-regra e em termo definido | tirar o negrito e deixar a frase-tese curta no mesmo lugar |
| Staccato | "Os dois medem revisão humana." "Aqui basta o princípio." — frase curta de veredito em série, o que sobra quando se parte frase para tirar travessão | cortar o veredito | **soldar** as frases com "porque", "então", "cujo", gerúndio — é a fusão, e deixa tudo entre 15 e 25 palavras |
| Recapitulação | a mesma ideia em toda seção (as frases da descrição do PR analisadas três vezes no cap. 10) | decidir onde a ideia mora e dizer uma vez | trocar as palavras e repetir |
| Regra de três e máxima | "lê, procura, executa e aponta" · "quem aprova o merge é gente" | dois itens, ou quatro, ou a lista de verdade; máxima, só a frase-regra | esconder a máxima numa subordinada |
| Negrito decorativo no meio da frase | "permitir o uso de IA **aumentou** o tempo" · "**cerca de 95 %** do tráfego" — em 27/09/2026 o piloto aprovado media 0,4 e 0,0 por mil, e o cap. 12 media 9,2 | tirar o negrito: se a frase precisa dele para o leitor ver o ponto, o ponto está na frase errada. Negrito é rótulo que abre parágrafo, frase-regra do capítulo ou termo sendo definido | trocar por itálico, versalete ou aspas |
| Metadiscurso interpretativo | "Repare no que o gate não faz" · "Vale notar que" · "Em outras palavras" · "O ponto aqui é" — a frase sai do assunto para dizer ao leitor o que notar | cortar; se o ponto não estivesse claro, o conserto é o fato que falta, não o aviso. "Como se vê **no** resumo da rodada 2" é remissão e fica | trocar o verbo ("perceba", "note", "veja bem") |

**O teste da portabilidade (27/09/2026, do `no-ai-slop`).** Se a frase pode mudar de pessoa, de empresa, de país ou
de produto sem precisar de uma palavra diferente, ela é enchimento. O conserto não é reescrevê-la melhor: é trocá-la
por um fato, um exemplo, um mecanismo, uma consequência ou um juízo que só valha para este assunto. É a régua mais
barata que existe contra a frase que passa em todos os gates e não diz nada, e é a versão em uma linha do que o
detector repete desde a rodada 4: "a seção tem 787 palavras e ninguém dentro". Vale para prosa, para legenda de
figura e para a frase que abre uma seção.

**Cortar, nunca substituir — e, se o corte pedir substituição, o que devia sair era a frase inteira, não a moldura
(21/09/2026, rodada 9 do detector).** A moldura que anuncia o valor de uma coisa antes da coisa já apareceu em seis
roupas na mesma frase do cap. 10, em nove rodadas: travessão, dois-pontos, `, que é`, ponto final, frase declarativa
inteira e, por fim, `, que é` **com** dois-pontos. Quem corrige preenche o buraco que abriu, e o gesto sobrevive.
Duas regras práticas, medidas na mesma rodada: **comprimir uma avaliação de estrutura a promove a máxima** (o
parágrafo que explicava o leiaute da seção virou doze palavras citáveis), e **absorver uma frase curta numa vizinha
paga fluidez com o ponto final** — a seção ficou com quarenta frases, a mais curta de nove palavras, 38 % soldadas
por ", e" ou ";". Molde visível trocado por molde audível ainda é molde.

**Parágrafo que é lista disfarçada vira lista (19/09/2026, leitura do piloto pelo fundador).** Quando o conteúdo
tem campos, passos ou casos — "onde, severidade, problema, como provar" —, escrever isso em prosa corrida obriga o
leitor a remontar a lista de cabeça. Ele leu o cap. 10 e devolveu: "está mal diagramado… uns boilerpoints com o
Onde, quando… e com os textos melhor explicados tendo cadência e sequência não seria melhor?". Régua: item por
linha, nome do campo em negrito, **uma ou duas frases explicando cada um** (lista sem explicação é índice, não
texto), e a prosa em volta dizendo o que a lista resolve. Nenhum script vê isso; é achado de gate B.

**Comprimir cortando o objeto, nunca o sujeito (20/09/2026, achado do `detector-de-voz`).** Toda vez que o
redator encurta uma frase do autor, a primeira coisa que cai é a pessoa: "**Se eu** tenho um processo melhor, **eu**
acelero muito bem ele" virou "com um processo bom, acelera o processo bom"; "**Você** tem que cercar ela ao máximo"
virou "é para cercar ao máximo"; cinco "você" em quatro perguntas viraram "com regras, hooks e convenções". Prova por
contraste: as três melhores frases novas do piloto são as três em que a compressão manteve o pronome ("se um humano
fizesse uma PR daquele tamanho, **eu** também iria rejeitar", "**Respondi** que ela não sabia usar IA", "**Mostrei**
na prática"). Ao encurtar, corte o complemento, o advérbio, o segundo exemplo — nunca o "eu", o "a gente" ou o
"você". O pronome é a única coisa da fala do autor que a sintaxe não reinstala depois.

**A caixa de caso real também se lê (20/09/2026).** As caixas ficaram fora do gate porque fato, fonte, número e
atributo não se reescrevem por voz. Só que a **sintaxe** delas se reescreve, e ninguém tinha olhado: em 20/09 as 65
caixas do livro mediam **21,9 travessões por mil palavras**, a mesma densidade da prosa não revisada, enquanto a
prosa do piloto ia a zero — ilhas de texto de máquina dentro do artefato de prova, e foi o fundador quem viu. Régua:
- O `make voz` mostra a coluna `cx —/mil` (travessão dentro das caixas, fora do rótulo em negrito). **Não é gate**,
  é sinal: número de caixa perto do da prosa não revisada quer dizer caixa não revisada.
- Na passada da caixa muda **só a sintaxe**: inciso entre travessões vira frase própria, dois-pontos de revelação
  vira ponto. Não mudam fato, número, ênfase em negrito, ordem dos fatos, fonte nem atributo.
- Toda caixa reescrita passa pelo `evidence-checker` contra a fonte original, e o `--invariantes` tem de continuar
  sem diferença.
- O travessão do rótulo ("**Caso real — a prova de escala.**") é estrutura da casa e fica.

**Introdução de capítulo não é tique (21/09/2026, decisão do fundador).** "Este capítulo é sobre a diferença entre
dizer 'nunca' e garantir 'nunca'" é **introdução**: diz ao leitor o que ele vai encontrar, e fica. A ponte entre
capítulos também fica ("O capítulo 5 protegeu o que o serviço decide; este protege o que ele promete"), porque o
livro se lê em ordem. O que sai é a **avaliação de estrutura**: frase que fala do capítulo como quem o revisa, em
vez de falar do assunto — "falta pôr nele", "este capítulo fecha X com duas coisas", "o que este capítulo ainda não
tem". A régua: se a frase ajuda o leitor a saber o que vem, fica; se ela só relata o que o autor pôs ou deixou de
pôr, é nota de revisor vazada para dentro do texto e sai. Nas palavras dele: "esses anúncios me parecem uma
introdução do que o leitor espera ou encontrará no capítulo, não vejo motivo pra cortar — o que pedi para cortar era
uma avaliação de um revisor sobre estrutura do capítulo, o que é diferente, e não está contribuindo com o
entendimento do leitor".

**Método (piloto do cap. 10, 19/09/2026).** O script em zero não prova nada sobre a voz: o cap. 10 passou com zero
erro, 4/5 do `leitor-teste` e PASS do revisor, e o fundador leu "parece não ter passado pela revisão de detecção".
O `detector-de-voz`, em contexto limpo, achou 104 sinais; a cada passada a marca trocava de roupa. O que rendeu foi
**cortar o veredito em vez de pendurá-lo**, deixar uma frase sair do parágrafo em vez de reconectá-la, e terminar
parágrafo em fato ou em exemplo. O que sintaxe não conserta — cena, opinião com dono, atenção desigual — vem do
autor, por entrevista registrada em `docs/autorizacoes/`.

Três regras que pesam mais que a tabela:
- **Passada de forma é passada de conteúdo disfarçada (L-040).** A reescrita corta, parte e reordena. Oração nova que
  explique um porquê exige a fonte aberta, como um número. `python3 tools/check-voz.py --invariantes <ref> <arquivo>`
  confere que citações, números, diretivas, caixas e figuras não mudaram; o que mudar de propósito vai justificado
  no `validation.md`.
- **O gate tem piso, e coesão continua sem métrica (AD-044).** A variação do tamanho de frase (desvio-padrão ÷
  média) não pode cair abaixo do piso: texto em que toda frase tem o mesmo fôlego é outra marca de máquina, e já foi reprovado pelo
  fundador uma vez. Ligação entre frases quem julga é o `leitor-teste` (leitura corrida, piso 4).
- **Material verbatim do fundador não se "corrige".** Frase aprovada em entrevista (`docs/autorizacoes/`) fica como
  ele disse, mesmo quando o gate a acusaria; os tetos têm folga para isso. O melhor antídoto contra a marca de
  máquina é o que só ele tem — detalhe vivido, opinião com dono —, e agente não inventa esse material.

## Forma (Kindle + impresso)
Código ≤ 88 colunas, sempre injetado. Tabelas ≤ 4 colunas (5+ viram lista no EPUB). Sem cor semântica: P&B. Figuras com
`alt`. Capítulo ≤ 18 páginas. Títulos: sentence case. Números: "US$ 8 mil", "1,63 s" (vírgula decimal).

## Figuras e ilustrações
- **Diagrama de estrutura** (casas, fluxos, sequências) nasce de código: `assets/figuras/<nome>.fig.html` com `styles/figuras.css`,
  gerado por `node tools/build-figures.mjs` (desde 05/12/2026; antes, `.mmd` pelo mermaid). Cada caixa tem faixa de título separada do
  texto, nas fontes do livro, P&B, rótulos em português, texto ≥ 15 px numa largura de 740 px (legível a 5,5"). Nunca ```mermaid no texto.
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

**Painel se lê, não se despeja (19/09/2026, AD-055 — leitura do fundador no piloto do cap. 10).** Arquivo de agente,
skill ou rule é escrito para o agente: telegráfico, cheio de termo de stack. Impresso inteiro, vira um muro no meio do
capítulo — o fundador leu o `code-reviewer.md` do cap. 10 e achou "sem fluidez, sem boa organização e explicação que o
leitor entenda", e nenhum termo do bloco "Perfil" daquele arquivo era explicado no livro. Regra:
- **Um trecho por vez, cada um seguido da prosa que o explica**, na ordem do próprio arquivo (`start:`/`end:` na
  diretiva). A frase antes do painel diz o que o leitor vai ver; a de depois, o que ele leva.
- **Termo do painel que o livro não explica** ganha glosa de meia frase na prosa, tem verbete no glossário, ou sai do
  recorte. Lista de armadilhas de stack (`async void`, `NoWarn`…) sai: a prosa diz que o arquivo a tem e que é a parte
  que o leitor troca pela do seu stack.
- **Figura não separa painel de explicação**: vai para onde a legenda já faz sentido.
- O que ficar fora do recorte é dito na prosa, numa frase — o leitor não pode sentir que lhe esconderam algo.
- Diretiva sem `end` continua sob a regra do bump (`AGENTS.md`): olhar o painel renderizado a cada tag nova.

**O leitor precisa saber onde acaba o arquivo e começa o livro (21/09/2026, AD-055 — segunda leitura do fundador no
cap. 10).** O painel renderizado resolveu o muro de Markdown cru, e criou o defeito oposto: a prosa de um arquivo de
agente sai na fonte do corpo, dentro de uma caixa igual às outras, e o fundador leu a §3 do cap. 10 como "misturado
com a prosa", "não está formatado", "não está explicando direito cada trecho". Regra:
- **Um painel, um registro.** Cabeçalho YAML e instrução em prosa não dividem painel. Front matter sai sozinho, e
  `render: doc` já o entrega como bloco de código — que é o sinal de "isto é o arquivo". A instrução, a lista e o
  formato da resposta vêm cada um no seu recorte, com `start:`/`end:` na fronteira do arquivo.
- **A frase antes do painel diz o que é aquele trecho**, não que ele existe. "O arquivo começa assim" não serve;
  "o cabeçalho é a parte que você escreve ao criar um agente seu" serve.
- **A prosa depois do painel não repete o painel.** Repetir apaga a fronteira: o leitor deixa de saber quem está
  falando. Ela nomeia campo a campo o que o trecho traz e diz o que ele custa.
- **Antes do primeiro painel, o conceito do arquivo**: o que é, quantas linhas tem, de que partes é feito e em que
  ordem elas aparecem. Quantidade só depois de contar no arquivo (`Never` do `AGENTS.md`).
- **O que não couber vai para o anexo**, com o ponteiro na prosa (o apêndice D, para o kit). O leitor tem de saber
  onde está o arquivo inteiro.
- O painel `.documento` leva filete grosso à esquerda nos três alvos (`styles/`), para não se confundir com caixa
  escrita pelo livro.
- **A convenção em si se declara uma vez**, no "como ler" da abertura, junto com a cena composta e a caixa de caso
  real. Repetida dentro do capítulo, ela é avaliação de leiaute, e comprimi-la em duas orações gêmeas a promove a
  máxima (21/09/2026, rodada 9 do detector — L-071).
