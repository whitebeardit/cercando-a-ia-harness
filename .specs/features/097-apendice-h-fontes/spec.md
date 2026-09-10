# Apêndice H — Fontes, atribuições e licenças Specification

**Status**: Approved
**Type**: Small

> Nota de processo: o texto do apêndice existia antes desta spec — foi escrito no mesmo ato dos apêndices A–G
> (02/09) e só ganhou spec depois da leitura de teste (03/09). O desvio está registrado em `.specs/LESSONS.md`
> (sinal `spec_deviation`, feature 097). Os requisitos abaixo são os que o texto tem de cumprir, não uma
> descrição do que já estava lá: dois deles (FON-04 e FON-06) só passaram a valer com a correção da leitura de teste.

## Problem Statement

O livro cita 51 fontes (48 até 06/09/2026; `[METR, 2026]` entrou em 06/09, `[GitHub Docs hooks, 2026]` e `[Böckeler, 2026]` em 07/09) na forma `[Chave, ano]`, cada uma com classe de confiança, e afirma que número com confiança
média ou baixa não entra no corpo do texto. Até a leitura de teste, essa política era invisível para o leitor: a
tabela de referências vivia só no repositório, o livro **não imprimia bibliografia nenhuma**, e as contagens de
confiança do apêndice estavam escritas de cabeça (34/12/2; a tabela tem 35/11/2). Um apêndice de fontes que não lista
as fontes e erra a própria contagem contradiz o que o capítulo 10 ensina sobre evidência.

## User Stories

- Como leitor, quero achar no livro a citação completa de cada `[Chave, ano]`, para conferir a fonte sem o repositório.
- Como leitor técnico, quero saber **como** cada dado foi conferido (classe, confiança, data), para calibrar o quanto
  confio em cada número do livro.
- Como quem vai reutilizar o material, quero saber o que é do kit (MIT), o que é do método de terceiros (CC BY 4.0) e
  o que é do serviço real (só leitura, sob autorização), para não copiar o que não posso.

## Requirements (EARS)

- **FON-01** — WHEN o livro é construído THEN o apêndice SHALL imprimir as referências geradas de
  `docs/referencias.md` por script (`tools/bibliografia.py`), sem nenhuma entrada digitada à mão.
- **FON-02** — WHEN `make inject` roda THEN o script SHALL conferir que o total e a contagem por confiança escritos
  no apêndice batem com a tabela, e reprovar a construção se não baterem.
- **FON-03** — The appendix SHALL explicar a régua de confiança (alta / média / baixa) como descrição de **como o
  dado foi conferido**, e a regra "média ou baixa não entra no corpo do texto".
- **FON-04** — The appendix SHALL distinguir três origens de material com as suas licenças: kit (MIT, com URL do
  repositório), método de especificação (Tech Leads Club, CC BY 4.0, com URL) e serviço real (apêndice E: só
  leitura, sob autorização registrada, **não** MIT).
- **FON-05** — The appendix SHALL descrever as quatro classes de evidência (A–D) e os quatro atributos que toda caixa
  de caso real carrega, do jeito que o gate `check-evidence` os confere.
- **FON-06** — The appendix SHALL afirmar sobre nomes só o que o hook de nomes garante: clientes, pessoas, produtos
  **de clientes** e cidades — nunca "produtos" em geral, porque ferramentas de terceiros são nomeadas o livro inteiro.
- **FON-07** — IF o apêndice cita uma quantidade (referências, confiança, famílias tipográficas, linhas da tabela de
  atribuições) THEN ela SHALL ser contada, e a contagem de referências e confiança SHALL vir do script (FON-02).
- **FON-08** — The appendix SHALL passar em `make check` e `make all validate` com exit 0, sem nome de cliente, pessoa,
  host ou cifra, e ocupar ≤ 8 pp no PDF com a bibliografia impressa.

## Acceptance Criteria

| ID | Critério | Como medir |
|---|---|---|
| FON-01 | `docs/bibliografia.md` gerado; H.5 o injeta por `snip` com `render: doc` | `grep -c 'snip: docs/bibliografia.md' book/97-fontes.md` = 1; arquivo com cabeçalho "gerado por" |
| FON-02 | alterar um número no H → `make inject` falha com a mensagem do script | teste manual registrado na validação |
| FON-03 | H.1 tem a régua e a regra em negrito | leitura |
| FON-04 | H.3 tem as duas URLs; H.4 separa E de F | `grep -c 'github.com/' book/97-fontes.md` ≥ 2; H.4 menciona "apêndice E" com "autorização" |
| FON-05 | tabela A–D e os quatro atributos | leitura contra `tools/check-evidence.py` |
| FON-06 | "produtos de clientes" | `grep -c 'os produtos dele' book/97-fontes.md` = 1 |
| FON-07 | 51 / 39 / 10 / 2 / três famílias / quatro linhas | script + `grep -c '^| ' book/97-fontes.md` na tabela H.3 |
| FON-08 | gates verdes, ≤ 8 pp | `make check`, `make stats` |

## Out of Scope

- Reimprimir a tabela inteira de referências (sete colunas, citações de até 475 caracteres) — cabe no repositório,
  não no papel; o apêndice imprime chave, citação e confiança.
- Errata: o apêndice aponta para "a errata do repositório público", e o repositório público só existe no lançamento.
- Autorizações de cliente (`docs/autorizacoes/`): o apêndice diz que existem e onde; não as reproduz.

## Assumptions & Open Questions

- A tabela `docs/referencias.md` é a fonte única; uma linha dela tem um `|` a mais numa célula, e o script procura a
  célula de confiança em vez de fixar a coluna.
- Cinco das onze referências médias estão anotadas "média-alta" na tabela; o apêndice as conta como médias, que é a
  régua declarada (a fonte primária traz a afirmação, não o número exato).
- Aberto: se a errata deve apontar uma URL antes do lançamento. Decisão do fundador.

## Requirement Traceability

| Requisito | Seção do apêndice | Gate |
|---|---|---|
| FON-01, FON-02, FON-07 | H.1, H.5 | `tools/bibliografia.py` (no `make inject`) |
| FON-03 | H.1 | leitor-teste |
| FON-04 | H.3, H.4 | book-reviewer |
| FON-05, FON-06 | H.2 | `check-evidence`, hook de nomes |
| FON-08 | todas | `make check`, `make stats` |
