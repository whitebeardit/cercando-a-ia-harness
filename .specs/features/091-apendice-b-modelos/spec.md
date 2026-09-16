# Apêndice B — Os modelos Specification

**Status**: Approved
**Type**: Medium

## Problem Statement

O roadmap prevê um apêndice de modelos. A apuração desmontou a forma óbvia: **sete dos oito modelos do kit já foram
impressos nos capítulos que os ensinam** (medido por `grep` das diretivas `snip` em `book/`). Reimprimi-los seria
repetição — o que o gate B da revisão reprova — e faria o leitor ler duas vezes o que já leu. O que falta ao leitor
não é o texto dos modelos: é saber onde cada um está e receber as partes que nenhum capítulo precisou — que são quatro, não três.

## User Stories

**US-1** — Como leitor que quer começar, quero um índice de onde cada modelo foi impresso, para não procurar.

**US-2** — Como leitor que já leu tudo, quero receber só o que não vi: o modelo de decisão de arquitetura, o bloco
que liga hook a momento, as coordenadas do roteiro de produção e a cauda dele.

**US-3** — Como leitor prático, quero saber quais modelos preciso preencher antes de usar e quais funcionam como
vêm.

## Requirements (EARS)

- **MOD-01** — O apêndice DEVE declarar, na abertura, que é índice e não reimpressão, e por quê.
- **MOD-02** — A tabela DEVE listar os oito modelos com o número de linhas e o capítulo onde cada um foi impresso,
  medidos, não estimados — na ref pinada, e remedidos a cada bump do kit (a revisão por diff dos painéis não vê
  contagem que vive em prosa; a 0.5.2 passou com três números da 0.5.1).
- **MOD-03** — O apêndice DEVE imprimir **inteiro** o que nenhum capítulo imprimiu, por diretiva `snip` — e o
  que ele imprime tem de ser lido no painel, não descrito de memória (três rodadas caíram nisso).
- **MOD-04** — Cada trecho novo DEVE vir com a leitura que o torna útil, não com paráfrase do conteúdo; comportamento
  de ferramenta ou de padrão afirmado nessa leitura DEVE ter chave `[Fonte, ano]` e não prometer mais que a fonte.
- **MOD-05** — O apêndice DEVE dizer o que se preenche e o que fica como está, com a razão.
- **MOD-06** — O apêndice DEVE declarar o modelo que o kit **não** tem e que o livro defende (regra de negócio com
  identificador).
- **MOD-07** — Zero nome de cliente, pessoa, host ou cifra; `make check` exit 0; ≤ 8 pp.
- **MOD-08** — Voz de referência (guia de estilo › Apêndice, AD-042): `tools/check-apendice.py` exit 0; B.6 não repete a
  tabela A.2; sem escrituração da produção na prosa.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| MOD-01 | a razão do formato está na abertura | leitura |
| MOD-02 | oito linhas, contagens conferidas contra o kit na ref pinada, a cada bump | `git show kit--<ref>:<arquivo> \| wc -l` por arquivo |
| MOD-03 | quatro painéis resolvidos, com conteúdo | `inject.py --check`; medir altura |
| MOD-04 | cada painel seguido de leitura, não de resumo; garantias com chave e dentro da fonte | revisor; `check-citations` |
| MOD-05 | remissão à tabela A.2 mais as duas razões que ela não traz (regras carregam sozinhas; ADR nunca se edita) | leitura |
| MOD-06 | a lacuna do kit está escrita — em caixa `.honesto` só se passar no critério do guia (AD-042) | leitura |
| MOD-07 | gates verdes, ≤ 8 pp | `make check`, `make stats` |
| MOD-08 | voz de referência | `python3 tools/check-apendice.py book/91-modelos.md` exit 0; leitura |

## Out of Scope

- Reimprimir os sete modelos já publicados: é o defeito que este apêndice existe para evitar.
- Ensinar os mecanismos (capítulos 3, 4, 6, 8 e 12); o apêndice remete.
- O plugin (apêndice D) e os perfis de stack (E e F).

## Assumptions & Open Questions

- **Assumido**: as faixas injetadas nos capítulos não mudam; se um capítulo passar a imprimir mais de um modelo,
  a tabela B.1 e as lacunas de B.2–B.4 precisam ser remedidas.

Open questions:

- **Aberta**: se o modelo de regra de negócio com identificador deve subir para o kit, fechando a lacuna que a
  prosa que fecha a B.6 declara (AD-053: sem caixa). Decisão adiada: é mudança no kit, não no livro.

## Requirement Traceability

| Requisito | Critério | Onde se cumpre |
|---|---|---|
| MOD-01 | formato declarado | abertura de `book/91-modelos.md` |
| MOD-02 | índice medido | § B.1 |
| MOD-03 | quatro lacunas impressas | §§ B.2, B.3, B.4, B.5 |
| MOD-04 | leitura por painel | §§ B.2, B.3, B.4, B.5 |
| MOD-05 | preencher × deixar | § B.6 |
| MOD-06 | lacuna do kit | prosa que fecha a B.6 (AD-053) |
| MOD-07 | gates | `make check`, `make stats` |
| MOD-08 | voz de referência | § B.6; `check-apendice` |
