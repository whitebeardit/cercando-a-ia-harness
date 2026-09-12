# Apêndice E — Perfil Node/TypeScript: os mesmos mecanismos, no serviço real e no laboratório Specification

**Status**: Approved
**Type**: Medium

> **v2 (03/09/2026)** — reforma estrutural de um artefato aprovado (v1: 30/08, "o serviço real por dentro", PERF-01..04,
> `validation.md` rodada 1 PASS). Motivo, decisões e plano em `.specs/plans/2026-09-03-reforma-apendice-e.md`. Decisões
> do fundador em 03/09: fontes = serviço real sanitizado (`assets/des/`, nada novo sanitizado) **+** laboratório do kit
> (`kit--v0.5.1:samples/enrichment-lab`); ciclo completo (spec → design → tasks → texto → evidence-checker → leitor-teste →
> book-reviewer até PASS).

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
  implementa — ou remeter, com capítulo e arquivo:linha, ao painel onde ele já está impresso, ou declarar a ausência com
  o comando e o resultado da medição — e, por `snip: kit:`, o arquivo do laboratório que fecha a lacuna.
- **NODE-03** — The appendix SHALL NOT injetar faixa (origem + `start`) já impressa em outro arquivo de `book/`; WHERE o
  arquivo do laboratório é byte a byte o do kit já impresso THEN o texto SHALL dizê-lo em vez de reimprimir.
- **NODE-04** — The appendix SHALL mostrar ao menos uma catraca da Parte II (hook registrado em `PreToolUse` +
  `settings.json`) e dizer, com arquivo:linha, onde se impede a edição de migração.
- **NODE-05** — The appendix SHALL dizer como rodar só os sensores de uma regra no laboratório e o que o serviço real tem
  de equivalente, avisando a diferença `yarn` × `npm`.
- **NODE-06** — The appendix SHALL separar, por peça, o que se copia do que é do exemplo, e dizer em lista **contada** o
  que sobrevive a outra estrutura de pastas.
- **NODE-07** — The appendix SHALL dar cinco passos de começo com a razão de cada posição e citar a armadilha registrada
  no laboratório ("jest verde não é build verde").
- **NODE-08** — Every seção com painel SHALL ter prosa que diga o que vale para qualquer projeto Node/TypeScript e o que é
  do serviço; nenhuma seção só de painel.
- **NODE-09** — The appendix SHALL avisar o idioma dos painéis, NOT usar a notação `kit:` na prosa, e dar `npm i` e versão
  de toda dependência instalável que citar.
- **NODE-10** — O apêndice SHALL declarar o limite de evidência (em caixa `.honesto` só se passar no critério do guia, AD-042): quais dos cinco mecanismos são catraca no
  serviço real e quais só existem no laboratório; e que `oasdiff` é prescrito e não roda em nenhum dos dois.
- **NODE-11** — Zero nome de cliente, pessoa, host, conta ou cifra; `make check` e `make all validate` exit 0; ≤ 10 pp
  reais no PDF (o teto que vale) e ≤ 9,0 pp em `make stats` (a régua superestima painéis com tabela: 9,0 estimadas
  deram 10 reais em 03/09); toda quantidade do texto tem o comando que a contou registrado no `design.md`.

## Acceptance Criteria

| ID | Critério | Como medir |
|---|---|---|
| NODE-01 | cinco linhas terminando em `E.2`…`E.6` | `grep -c 'E\.[2-6] |$' book/94-perfil-node-ts.md` = 5 |
| NODE-02 | E.2–E.6: ≥ 1 `snip: kit:` cada; `snip: des:` ou frase "medido: `cmd` → 0" | `grep -n 'snip: des:\|snip: kit:\|→ 0' book/94-*.md` por seção |
| NODE-03 | nenhuma faixa do E na lista de duplicadas além das quatro pré-existentes fora do E | `grep -ho '<!-- snip: [^\|]*\( \| start: [^\|]*\)\?' book/*.md \| sed 's/ *$//' \| sort \| uniq -d` |
| NODE-04 | `migrations` e `PreToolUse` na E.6 | `grep -c 'migrations\|PreToolUse' build/md/94-*.md` ≥ 2 |
| NODE-05 | `test:regra` e `yarn` na E.4 | `grep -n "test:regra\|yarn" build/md/94-*.md` |
| NODE-06 | tabela de 3 colunas com 5 linhas (laboratório) + parágrafo do serviço real + "seis" itens que sobrevivem | contar linhas `| ` da E.7; contar itens da lista |
| NODE-07 | cinco itens numerados; `isolatedModules` | `grep -c '^[1-5]\. ' book/94-*.md` = 5 |
| NODE-08 | toda seção E.2–E.6 tem ≥ 40 palavras fora de diretiva | leitura + `make stats` |
| NODE-09 | zero `kit:` na prosa (fora de título e de corpo de painel); `npm i traceability` | `grep -n 'kit:' build/md/94-*.md` só em títulos `**kit ·` ou dentro de painel |
| NODE-10 | caixa cita "dois … como catraca" e `oasdiff` | leitura contra `docs/guia-de-estilo.md` |
| NODE-11 | gates verdes; páginas reais | `make check`; `make stats`; `pdftotext -layout` contando de "Apêndice E" a "Apêndice F" |

**Independent Test**: o `leitor-teste` (persona da v1, pergunta dirigida "com um item da checklist do apêndice C na mão,
você acha a ferramenta Node/TS?") responde (a), (b) e (c) em **≤ 3 min cada**, citando seção e arquivo:linha do painel.

## Out of Scope

- Explicar os mecanismos (caps. 4–7) ou repetir o perfil .NET (apêndice F).
- Sanitizar artefato novo do serviço real (`eslint.config.mjs`, `asyncapi.yaml`, validador Ajv, `package.json`) — a
  autorização não muda nesta reforma; onde o arquivo não está em `assets/des/`, o texto diz.
- Captura `sh:` nova do laboratório (exigiria bloco em `tools/capture-tree.sh` + `make saidas`).
- Paridade Cursor (cap. 13); observabilidade como mecanismo (Parte IV; fica uma linha na E.7).
- Fichar `svc-01..08` no inventário (só `svc-09` ganha ficha nesta reforma).

## Assumptions & Open Questions

- Os três hooks do laboratório são byte a byte os do kit (`diff` vazio em 03/09) — por isso o E não os reimprime; o cap. 4
  já os mostra.
- O `package.json` do serviço real não está sanitizado: a resposta a (a) para o serviço fica em "o `-t` funciona por
  assunto, mas o script não existe lá".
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
| NODE-10 | caixa | book-reviewer |
| NODE-11 | todas | `make check`, `make stats`, `make all validate`, hook de nomes |
