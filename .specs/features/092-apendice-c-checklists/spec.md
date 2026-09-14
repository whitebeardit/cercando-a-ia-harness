# Apêndice C — Checklists por fase Specification

**Status**: Approved
**Type**: Medium

## Problem Statement

O capítulo 15 imprime as sete fases numa tabela de três colunas e manda o leitor aqui: *"o apêndice C traz a
checklist inteira"*. Hoje essa promessa não tem destino — é uma remissão para um artefato que não existe, e o
`evidence-checker` a marcou como não ancorada. O capítulo 1 publicou a fase 0; o 15 publicou as fases 5 e 6. As
fases 1, 2, 3 e 4 nunca apareceram no livro, e são justamente as que o leitor vai executar primeiro.

## Requirements (EARS)

- **CHK-01** — Quando o leitor abrir o apêndice, ele DEVE encontrar as **sete** fases do roteiro, cada uma como
  painel injetado do artefato do kit na ref pinada, sem nenhuma linha digitada à mão.
- **CHK-02** — O apêndice DEVE dizer, em uma frase por fase, **o que aquela fase compra** — não repetir a checklist
  em prosa.
- **CHK-03** — Cada painel DEVE caber em ≤ 25 linhas impressas e ser injetado por diretiva `snip` com `render: doc`.
- **CHK-04** — O apêndice DEVE marcar quais linhas o livro **demonstrou** (com o capítulo, e onde: caso, capítulo ou laboratório) e quais são promessa não demonstrada, para o leitor não confundir roteiro com relato; as contagens da tabela e da prosa DEVEM sair da mesma régua (uma linha por item do roteiro, contadas por `grep`).
- **CHK-05** — O apêndice DEVE declarar a relação com o capítulo 15: lá está a régua e o critério de entrada; aqui
  está a lista executável.
- **CHK-06** — Onde a checklist do kit e a tabela do vault divergirem, o apêndice DEVE registrar a divergência. Na
  `kit--v0.5.6` não há: a fase 4 ganhou a linha de critério na v0.5.4 (kit #15) e diz o mesmo que a tabela do capítulo 15.
- **CHK-07** — Zero nome de cliente, pessoa, host ou cifra; `make check` e `make all validate` exit 0; ≤ 12 pp.
- **CHK-08** — Comportamento de ferramenta ou de plataforma afirmado na prosa (`/context`, telemetria, `CODEOWNERS`, as métricas da DORA) DEVE ter chave `[Fonte, ano]` e não prometer mais que a fonte.
- **CHK-09** — Voz de referência (guia de estilo › Apêndice, AD-042): `tools/check-apendice.py` exit 0; preâmbulo em quatro
  itens curtos; DORA + rework e os nomes da fase 4 em tabela, não em frase; sem escrituração da produção na prosa.

- **CHK-10** — Quando o apêndice indicar um scanner de harness (C.0, AD-045), ele DEVE fixar a versão no comando,
  dizer que o scanner conta presença de arquivo e o que ele não vê, com o capítulo que confere cada lacuna; cada
  linha dessa tabela DEVE ter sido provada rodando a CLI na versão impressa (mutante em repositório de teste), e
  nenhum nível ou porcentagem DEVE ser impresso.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| CHK-01 | sete painéis, um por fase, todos de `kit:docs/fases-checklist.md` | `inject.py --check` exit 0; contar painéis |
| CHK-02 | uma frase de "o que compra" por fase, nenhuma parafraseando a lista | leitura |
| CHK-03 | nenhum painel > 25 linhas impressas | medição no `build/md/` |
| CHK-04 | tabela demonstrado × prometido, com o capítulo de cada item demonstrado | conferir contra `docs/sumario.md` |
| CHK-05 | remissão explícita ao cap. 15 e o inverso | `grep` nos dois arquivos |
| CHK-06 | divergência registrada quando houver (na 0.5.6, nenhuma) | leitura |
| CHK-07 | gates verdes, ≤ 12 pp | `make check`, `make stats` |
| CHK-08 | chaves nas afirmações de produto, dentro da fonte | `check-citations`; revisor |
| CHK-09 | voz de referência | `python3 tools/check-apendice.py book/92-checklists.md` exit 0; leitura |
| CHK-10 | scanner com versão fixada, presença × efeito, lacunas com capítulo, sem número impresso | `.specs/plans/2026-09-13-harness-score/mutantes-harness-score.md`; `grep` da versão no comando; leitura |

## User Stories

**US-1** — Como líder técnico que acabou de ler o capítulo 15, quero a lista executável da fase em que estou, para
transformar a régua daquele capítulo em itens que eu marco esta semana.

**US-2** — Como leitor que vai conduzir a adoção, quero saber quais linhas deste roteiro o livro demonstrou e quais
são promessa, para não apresentar como prática o que ainda é plano.

**US-3** — Como quem já usa o kit, quero a checklist na versão exata que o livro cita, para conferir contra o
arquivo que está no meu repositório.

## Out of Scope

- A régua ("um critério de saída é uma frase que outra pessoa avalia sem você"), o critério de entrada e o "não
  avançar" — são o capítulo 15, e o apêndice remete a ele.
- A tabela de três colunas do capítulo 15: aqui entra o artefato, não o resumo.
- Explicar cada mecanismo citado nas linhas (hooks, contratos, caracterização): são os capítulos 4 a 7.
- Os perfis de stack (apêndices E e F) e o plugin (apêndice D).

## Assumptions & Open Questions

- **Assumido**: a ref pinada é `kit--v0.5.6` (bump de 14/09); a fase 4 tem a linha de critério desde a v0.5.4 (kit #15), e a nota de divergência saiu. **Toda linha de C.7 que descreve o estado da tag é remedida a cada bump**: a 0.5.2 marcou o gerador como feito no laboratório e a linha ficou para trás até a revisão externa de 11/09 (L-036).
- **Assumido**: o leitor chegou aqui do capítulo 15, mas pode ter caído direto — a abertura precisa se sustentar.
- **Aberta**: se o apêndice C deve numerar as fases como C.0…C.6 (espelhando o artefato) ou C.1…C.7. Decisão do
  autor na escrita: espelhar o artefato, porque o leitor vai comparar lado a lado.

## Requirement Traceability

| Requisito | Critério de aceite | Onde se cumpre |
|---|---|---|
| CHK-01 | sete painéis injetados | `book/92-checklists.md` §§ C.0–C.6 |
| CHK-02 | "o que a fase compra" | parágrafo de abertura de cada seção |
| CHK-03 | ≤ 25 linhas impressas | medição em `build/md/92-*.md` |
| CHK-04 | demonstrado × prometido | seção final do apêndice |
| CHK-05 | remissão ao cap. 15 | abertura do apêndice e `book/15:45` |
| CHK-06 | divergência, quando houver | preâmbulo e seção da fase |
| CHK-07 | gates e tamanho | `make check`, `make all validate`, `make stats` |
| CHK-08 | chaves e limite da fonte | §§ C.0, C.1, C.3, C.4 |
| CHK-09 | voz de referência | preâmbulo; tabelas de C.0 e C.4; `check-apendice` |
| CHK-10 | scanner de harness | § C.0, parágrafo e tabela depois da linha de base |
