# Apêndice G — Glossário Specification

> Emenda de 13/09/2026 (revisão externa do GPT contra-verificada; parecer em
> `.specs/plans/2026-09-13-revisao-externa-gpt-apendice-g.md`; decisão D-G1 do fundador): a contagem da régua do G.1
> passa a ser gate — `tools/check-glossario.py`, no `make check`, provado com mutante — e o G entra no `check-apendice`.
> Os números abaixo, quando datados, são histórico; os vigentes saem do script (13/09: 56 verbetes em G.1, com `CI` pedido pelo leitor-teste; 23 linhas em G.2).

**Status**: Approved
**Type**: Medium

## Problem Statement

Quinze leituras de teste devolveram, cada uma, uma lista de termos que apareceram sem definição — 85 termos
distintos. O leitor-teste do apêndice C mediu o custo disso: dezesseis termos que **impedem marcar um item** da
checklist, seis deles na fase 0, que é a única irrecuperável. Um glossário escrito de cabeça repetiria o problema:
definiria o que o autor acha difícil, não o que travou alguém.

## User Stories

**US-1** — Como leitor que tropeçou num termo, quero achá-lo em ordem alfabética e sair com uma frase que baste
para continuar lendo, sem ter de voltar capítulos.

**US-2** — Como leitor com a checklist do apêndice C na mão, quero saber o que é a ferramenta que trava o item e
qual mecanismo do livro ela implementa, para trocá-la pela equivalente da minha stack.

**US-3** — Como leitor cético, quero saber por que estes termos e não outros — a régua de inclusão, escrita.

## Requirements (EARS)

- **GLO-01** — O apêndice DEVE declarar a régua de inclusão, e ela DEVE ser mecânica e reproduzível.
- **GLO-02** — A seção G.1 DEVE conter os termos que o autor usa na **própria prosa** (`book/`), medidos por
  contagem de palavra inteira, com ao menos duas ocorrências.
- **GLO-03** — A seção G.2 DEVE conter o vocabulário dos painéis — termos que os painéis do livro imprimem e que
  não são vocabulário de trabalho do texto —, e cada linha DEVE dizer a qual mecanismo do livro ela serve, com o
  capítulo. A régua "só em painel" foi abandonada na rodada 5, porque parte das linhas também aparece de passagem na prosa do autor (o número envelhece; saiu do livro e da spec em 13/09 — é consulta, não gate), e a finalidade real é destravar quem for **usar** o artefato de onde o termo saiu.
- **GLO-04** — Nenhuma entrada DEVE passar de duas frases; onde o livro explica melhor, a entrada remete ao capítulo.
- **GLO-05** — Nenhuma entrada DEVE inventar definição fora do sentido em que o livro usa o termo.
- **GLO-06** — O apêndice DEVE dizer ao leitor o que fazer quando o termo que trava é uma ferramenta: escrever o
  mecanismo na checklist, não a ferramenta.
- **GLO-07** — Zero nome de cliente, pessoa, host ou cifra; `make check` e `make all validate` exit 0; ≤ 10 pp.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| GLO-01 | a régua está escrita na abertura | leitura |
| GLO-02 | toda entrada de G.1 tem ≥ 2 ocorrências na prosa de `book/*.md`, fora dos painéis e do glossário, por palavra inteira e com as formas do título | `tools/check-glossario.py` (no `make check`) |
| GLO-03 | toda linha de G.2 tem mecanismo com capítulo, e o capítulo usa alguma palavra do mecanismo | `tools/check-remissoes.py` |
| GLO-04 | nenhuma entrada > 2 frases | leitura |
| GLO-05 | cada definição confere com o uso no capítulo citado | `book-reviewer` |
| GLO-06 | a instrução final está escrita | leitura |
| GLO-07 | gates verdes, ≤ 10 pp | `make check`, `make stats` |

## Out of Scope

- Termos de linguagem, framework ou ferramenta que o livro nunca usa (não é dicionário de tecnologia).
- Termos que só existem dentro de um painel **e** não travam nenhum item de checklist.
- Definir de novo o que um capítulo inteiro já define (contrato, regra com identificador, revisor independente):
  a entrada remete, não substitui.

## Assumptions & Open Questions

- **Assumido**: a régua de G.1 (duas ocorrências fora dos painéis) separa vocabulário de trabalho do resto porque
  os painéis só existem em `build/md/`, resolvidos pela diretiva `snip`. Se um capítulo passar a digitar código à
  mão, a régua deixa de valer. G.2 **não** tem régua numérica: a rodada 5 mostrou que qualquer contagem ali quebra
  no plural e nos apelidos, e a seção passou a se definir pelo papel.
- **Aberta**: se G.2 deve crescer conforme novos apêndices citarem novas ferramentas. Decisão: cresce, e a régua
  continua sendo "trava um item de checklist".

## Requirement Traceability

| Requisito | Critério | Onde se cumpre |
|---|---|---|
| GLO-01 | régua escrita | abertura de `book/96-glossario.md` |
| GLO-02 | entradas de prosa contadas pelo script (13/09: 56) | § G.1 |
| GLO-03 | linhas com mecanismo contadas pelo script (13/09: 23) | § G.2 |
| GLO-04 | ≤ 2 frases | todas as entradas |
| GLO-05 | sentido do livro | revisor |
| GLO-06 | mecanismo, não ferramenta | fecho de G.2 |
| GLO-07 | gates e tamanho | `make check`, `make stats` |
