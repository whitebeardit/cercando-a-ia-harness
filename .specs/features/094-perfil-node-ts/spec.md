# Apêndice E — Perfil Node/TypeScript: os mesmos mecanismos, no serviço real e no laboratório Specification

**Status**: Approved
**Type**: Medium

> **v2 (03/09/2026)** — reforma estrutural de um artefato aprovado (v1: 30/08, "o serviço real por dentro", PERF-01..04,
> `validation.md` rodada 1 PASS). Motivo, decisões e plano em `.specs/plans/2026-09-03-reforma-apendice-e.md`. Decisões
> do fundador em 03/09: fontes = serviço real sanitizado (`assets/des/`, nada novo sanitizado) **+** laboratório do kit
> (`kit--v0.5.1:samples/enrichment-lab`); ciclo completo (spec → design → tasks → texto → evidence-checker → leitor-teste →
> book-reviewer até PASS).
>
> **v3 (12/09/2026)** — revisão externa contra-verificada (parecer
> `.specs/plans/2026-09-12-revisao-externa-gpt-apendice-e.md`) na mesma passada que a voz de referência (AD-042).
> Fontes: `assets/des/` @ `da5c1e3` (**25** arquivos desde 09/09 — `commitlint.config.js` entrou pelo cap. 12) **+**
> `kit--v0.5.2:samples/enrichment-lab`. Toda ausência afirmada sobre o serviço é medida na cópia **e** no commit integral
> (`git grep`), e o comando entra uma vez na tabela E.9 "O que medimos". NODE-02, NODE-04, NODE-09 e NODE-11 reescritos.
>
> **v4 (12/09/2026, mesma data)** — passada de coesão (AD-044), depois da leitura do fundador: "um conjunto de frases
> diretas sem ligação com a seguinte nem com o contexto". A prosa passa a **narrar a medição** em vez de apontar para a
> tabela (nenhum "(E.9)" no corpo), cada seção abre dizendo o que está em jogo e fecha dizendo o que o leitor leva, e a
> caixa `.caso-real` sai: a síntese que ela repetia é agora o parágrafo que fecha a E.1, onde o leitor precisa dela
> (o registro do caso permanece na ficha 43 de `docs/inventario-casos.md`, com fonte, classe e sanitização; `cases: []`,
> como nos outros apêndices — o guia › Apêndice não prevê caso real). NODE-02, NODE-11 e NODE-12 (novo) reescritos.

## Problem Statement

A v1 juntava as peças do serviço real **na ordem em que existem no repositório**: oito seções, nove painéis, ~56 % das
palavras impressas dentro de painel. A leitura de teste de 01/09 (`leitor-teste-v1-2026-09-01.md`) achou cinco
bloqueios estruturais — sem índice problema → seção; uma seção sem prosa; **nenhuma catraca da Parte II** ("a lacuna mais
grave" de um livro cuja Parte II é "placa vs catraca"); "sete arquivos" que eram documentos; "comece por" em três lugares e
"cinco mecanismos" que o texto nunca nomeava — e três perguntas de leitor que o apêndice não respondia ou respondia na
última frase: (a) rodar só os testes que importam, (b) impedir que o agente edite migração, (c) minha estrutura de pastas
é outra, o que ainda vale? Além disso, três dos nove painéis repetiam faixas já impressas nos caps. 03, 06 e 07.

O apêndice F foi escrito no molde que essa leitura pediu (tabela de tradução primeiro, um mecanismo por seção com o
arquivo real, seu × nosso, comece amanhã). O E passa a segui-lo, com a diferença que só ele pode ter: para cada mecanismo,
**o que o serviço em produção tem — ou declara não ter, com o comando que mediu — e, ao lado, o arquivo do laboratório
que fecha a lacuna.**

## User Stories

- Como leitor com um item da checklist do apêndice C na mão, quero achar em uma tabela qual seção traz a ferramenta
  Node/TypeScript daquele mecanismo, para não ler o apêndice inteiro.
- Como leitor que vai adaptar um serviço existente, quero saber o que sobrevive à minha estrutura de pastas e o que é do
  exemplo, em lista contada, para copiar o mecanismo e não o repositório.
- Como leitor com um agente rodando, quero saber onde se impede a edição de uma migração e como rodar só os testes de
  uma regra, com arquivo e linha, em menos de três minutos.

## Requirements (EARS)

- **NODE-01** — The appendix SHALL abrir por uma tabela de **cinco** linhas, uma por mecanismo, na ordem dos capítulos
  (regra com identificador · contrato · sensor e characterization · rampa e ADR · gate no hook), cada linha dizendo a
  seção, o que o serviço real tem e o arquivo do laboratório.
- **NODE-02** — WHEN uma seção trata de um mecanismo THEN ela SHALL trazer, por `snip: des:`, o artefato real que o
  implementa — ou remeter, com capítulo e arquivo:linha, ao painel onde ele já está impresso, ou declarar a ausência na
  prosa, com o universo em que foi medida, e o comando e o resultado na tabela "O que medimos" (E.9) — uma ausência
  **no serviço** só se afirma medida também no commit integral, com o comando registrado no `design.md` — e, por
  `snip: kit:`, o arquivo do laboratório que fecha a lacuna.
- **NODE-03** — The appendix SHALL NOT injetar faixa (origem + `start`) já impressa em outro arquivo de `book/`; WHERE o
  arquivo do laboratório é byte a byte o do kit já impresso THEN o texto SHALL dizê-lo em vez de reimprimir.
- **NODE-04** — The appendix SHALL mostrar ao menos uma catraca da Parte II (hook registrado em `PreToolUse` +
  `settings.json`) e dizer, pelo arquivo e pela âncora que o capítulo 4 imprime (o `case` do `protect-paths.sh`), onde se
  impede a edição de migração — sem número de linha, que envelhece a cada bump (L-036: era 14 na 0.5.1, é 43 na 0.5.2).
- **NODE-05** — The appendix SHALL dizer como rodar só os sensores de uma regra no laboratório e o que o serviço real tem
  de equivalente, avisando a diferença `yarn` × `npm`.
- **NODE-06** — The appendix SHALL separar, por peça, o que se copia do que é do exemplo, e dizer em lista **contada** o
  que sobrevive a outra estrutura de pastas.
- **NODE-07** — The appendix SHALL dar cinco passos de começo com a razão de cada posição e citar a armadilha registrada
  no laboratório ("jest verde não é build verde").
- **NODE-08** — Every seção com painel SHALL ter prosa que diga o que vale para qualquer projeto Node/TypeScript e o que é
  do serviço; nenhuma seção só de painel.
- **NODE-09** — The appendix SHALL avisar o idioma dos painéis, NOT usar a notação `kit:` na prosa, e, para a dependência que o
  texto manda o leitor instalar (só `traceability`), dar `npm i` com a versão fixada, a licença, o vínculo com o autor
  do livro e o escopo do pacote; ferramentas do laboratório citadas em painel não exigem versão na prosa — vivem no
  lockfile do laboratório.
- **NODE-12** — A prosa SHALL ligar: cada seção abre dizendo o que está em jogo e fecha dizendo o que o leitor leva, e
  a medição que sustenta uma ausência é narrada na frase. The appendix SHALL NOT usar ponteiro seco de seção na prosa
  (`tools/check-apendice.py` reprova "(E.9)" e afins). A coesão em si não tem métrica — quem julga é a pergunta de
  leitura corrida do `leitor-teste`, com piso 4, e o gate B do `book-reviewer`.
- **NODE-10** — O apêndice SHALL declarar, **na prosa que fecha a E.1**, quais dos cinco mecanismos são catraca no
  serviço real e quais ficaram no papel; e SHALL declarar o limite de evidência na prosa que fecha a E.9 (AD-053: sem
  caixa): o que só existe no laboratório e que a prova de escala é parcial. A confissão do `oasdiff` tem casa única no
  cap. 6.
  A síntese saiu da caixa `.caso-real` na v4 e o AC acompanhou.
- **NODE-11** — Zero nome de cliente, pessoa, host, conta ou cifra; `make check` e `make all validate` exit 0; ≤ 11 pp
  reais no PDF (o teto que vale; era 10 até a v3 — a passada de coesão da v4 gastou uma página em ligações e o fundador
  decidiu pagá-la: "preciso que esteja bom para o leitor") e ≤ 11,0 pp em `make stats` (a régua superestima painéis com tabela: 9,0 estimadas deram 10 reais
  em 03/09; 9,5 deram 10 reais na v3; **11,0 deram 11 reais** na v4, medido depois da reverificação da rodada 5); toda quantidade do texto tem o comando que a contou registrado no `design.md`; `tools/check-apendice.py` em zero
  (AD-042: ≤ 1 remissão por parágrafo, ≤ 6 por mil, frase ≤ 40, média ≤ 20).

## Acceptance Criteria

| ID | Critério | Como medir |
|---|---|---|
| NODE-01 | cinco linhas terminando em `E.2`…`E.6` | `grep -c 'E\.[2-6] |$' book/94-perfil-node-ts.md` = 5 |
| NODE-02 | E.2–E.6: ≥ 1 `snip: kit:` cada; `snip: des:` ou ausência **narrada na prosa com o universo** ("procurei … na cópia e no commit inteiro"); E.9 com as colunas cópia e commit integral; zero "(E.9)" no corpo | `grep -n 'snip: des:\|snip: kit:\|[Pp]rocurei' book/94-*.md` por seção; `grep -c '(E.9)' book/94-*.md` = 0; `design.md` › comandos do commit integral |
| NODE-03 | nenhuma faixa do E na lista de duplicadas além das quatro pré-existentes fora do E | `grep -ho '<!-- snip: [^\|]*\( \| start: [^\|]*\)\?' book/*.md \| sed 's/ *$//' \| sort \| uniq -d` |
| NODE-04 | `migrations` e `PreToolUse` na E.6; nenhum "linha NN do arquivo" | `grep -c 'migrations\|PreToolUse' build/md/94-*.md` ≥ 2; `grep -c 'linha [0-9]* do arquivo' book/94-*.md` = 0 |
| NODE-05 | `test:regra` e `yarn` na E.4 | `grep -n "test:regra\|yarn" build/md/94-*.md` |
| NODE-06 | tabela de 3 colunas com 5 linhas (laboratório) + parágrafo do serviço real + "seis" itens que sobrevivem | contar linhas `| ` da E.7; contar itens da lista |
| NODE-07 | cinco itens numerados; `isolatedModules` | `grep -c '^[1-5]\. ' book/94-*.md` = 5 |
| NODE-08 | toda seção E.2–E.6 tem ≥ 40 palavras fora de diretiva | leitura + `make stats` |
| NODE-09 | zero `kit:` na prosa (fora de título e de corpo de painel); `npm i traceability@3.2.3`, MIT, "do autor deste livro", "não cria nem exporta *spans*" | `grep -n 'kit:' build/md/94-*.md` só em títulos `**kit ·` ou dentro de painel; `grep -c 'traceability@3.2.3' book/94-*.md` = 1 |
| NODE-10 | a prosa da E.1 diz quais dois são catraca e quais três ficaram no papel; a prosa que fecha a E.9 diz o que só existe no laboratório e que a prova é parcial (AD-053) | leitura contra `docs/guia-de-estilo.md` |
| NODE-11 | gates verdes; páginas reais; voz de referência | `make check` (inclui `check-apendice.py book/94-*.md`); `make stats`; `pdftotext -layout` contando de "Apêndice E" a "Apêndice F" |
| NODE-12 | zero ponteiro seco no corpo; cada seção abre e fecha dizendo o que o leitor leva; leitura corrida ≥ 4 | `check-apendice.py` (regra 6); leitura do `book-reviewer` (gate B); `leitor-teste.md` |

**Independent Test**: o `leitor-teste` (persona da v1, pergunta dirigida "com um item da checklist do apêndice C na mão,
você acha a ferramenta Node/TS?") responde (a), (b) e (c) em **≤ 3 min cada**, citando seção e arquivo:linha do painel —
e, desde a AD-042, às duas perguntas de apêndice: consulta ("acho o que vim buscar?") e leitura corrida ("leio de ponta
a ponta sem tropeçar?").

## Out of Scope

- Explicar os mecanismos (caps. 4–7) ou repetir o perfil .NET (apêndice F).
- Sanitizar artefato novo do serviço real (`eslint.config.mjs`, `asyncapi.yaml`, validador Ajv, `package.json`) — a
  autorização não muda nesta reforma; onde o arquivo não está em `assets/des/`, o texto diz.
- Captura `sh:` nova do laboratório (exigiria bloco em `tools/capture-tree.sh` + `make saidas`).
- Paridade Cursor (cap. 13); observabilidade como mecanismo (Parte IV; fica uma linha na E.7).
- Fichar `svc-01..08` no inventário (só `svc-09` ganha ficha nesta reforma).

## Assumptions & Open Questions

- Os três hooks do laboratório são byte a byte os do kit (`diff` vazio em 03/09 na 0.5.1 e em 12/09 na 0.5.2) — por isso
  o E não os reimprime; o cap. 4 já os mostra, pela âncora do `case`.
- O `package.json` do serviço real não está sanitizado: a resposta a (a) para o serviço fica em "o `-t` funciona por
  assunto, mas nenhum dos quatro scripts de teste filtra por nome" — conferido no commit integral em 12/09 (E.9).
- Aberto: o gate `check-remissoes` não confere "(N)" na primeira coluna de uma tabela nem "(apêndice X)" em prosa — as
  remissões da E.1 são conferidas à mão e registradas no `validation.md`.

## Requirement Traceability

| Requisito | Seção | Gate / verificação |
|---|---|---|
| NODE-01 | E.1 | grep + leitor-teste |
| NODE-02 | E.2–E.6 | `inject.py --check`, evidence-checker |
| NODE-03 | E.2–E.6 | script de faixas, evidence-checker |
| NODE-04 | E.6 | grep + leitor-teste (b) |
| NODE-05 | E.4 | grep + leitor-teste (a) |
| NODE-06 | E.7 | leitor-teste (c) |
| NODE-07 | E.8 | grep |
| NODE-08 | todas | book-reviewer |
| NODE-09 | todas | book-reviewer |
| NODE-10 | E.1 + prosa que fecha a E.9 (AD-053) | book-reviewer |
| NODE-12 | todas | `check-apendice.py` (ponteiro), leitor-teste (leitura corrida), book-reviewer (gate B) |
| NODE-11 | todas | `make check`, `make stats`, `make all validate`, hook de nomes |
