# Apêndice D — O kit como plugin Specification

**Status**: Approved
**Type**: Small

## Problem Statement

O capítulo 13 argumenta por que o kit virou plugin e mostra as duas rotas do catálogo. O que ele não faz — e não
deve fazer, porque é capítulo e não referência — é dizer **o que vem dentro** e **como se instala**, que é a
consulta de quem está com o terminal aberto.

## User Stories

**US-1** — Como leitor que decidiu instalar, quero os dois comandos e a explicação do que a linha do catálogo
decide, sem reler o capítulo 13.

**US-2** — Como leitor avaliando, quero saber o que vem dentro do plugin em números, e o que ele **não** resolve.

**US-3** — Como leitor cuidadoso, quero saber o que estou dando de permissão a código de terceiro.

## Requirements (EARS)

- **PLG-01** — O apêndice DEVE trazer os dois comandos de instalação e a captura real de uma entrada de catálogo.
- **PLG-02** — O inventário do plugin DEVE ser **contado no artefato**, nunca estimado: sub-agentes, skills, hooks,
  perfis e laboratórios.
- **PLG-03** — O apêndice DEVE dizer quantos sub-agentes podem escrever, conferido no cabeçalho de cada um, e ligar
  isso à tese do livro.
- **PLG-04** — O apêndice DEVE declarar a dependência externa e a consequência prática dela.
- **PLG-05** — O apêndice DEVE listar o que o plugin **não** resolve.
- **PLG-06** — A caixa `.honesto` DEVE aplicar ao próprio kit a regra do capítulo 4: leia o que você instala.
- **PLG-07** — Zero nome de pessoa, e-mail, host ou cifra — atenção: o manifesto do plugin contém um e-mail, e
  **não pode ser injetado inteiro**; `make check` exit 0; ≤ 6 pp.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| PLG-01 | dois comandos + painel do catálogo | `inject.py --check` |
| PLG-02 | cada número da tabela conferido no kit | `git ls-tree` por categoria |
| PLG-03 | "oito de nove não escrevem" conferido | `grep '^tools:'` nos nove agentes |
| PLG-04 | dependência e o hook de aviso de versão | leitura contra `hooks/tlc-version.sh` |
| PLG-05 | tabela do que não resolve | leitura |
| PLG-06 | a regra volta contra nós | leitura |
| PLG-07 | nenhum e-mail; gates verdes | `check-forbidden-names`, `make check` |

## Out of Scope

- Por que o kit virou plugin (capítulo 13) e a árvore que ele instala (apêndice A).
- Os modelos (apêndice B), a checklist (C) e os perfis de stack (E e F).
- A paridade com o Cursor: capítulo 13.

## Assumptions & Open Questions

- **Assumido**: as contagens valem para a ref pinada; qualquer bump do kit exige recontar as cinco linhas da
  tabela D.2 e a divisão de permissões da D.2.

Open questions:

- **Aberta**: se o apêndice deve listar os nove sub-agentes um a um com o que cada um faz. Decisão: não — viraria
  catálogo de produto, e a divisão por permissão é o que muda a decisão do leitor.

## Requirement Traceability

| Requisito | Critério | Onde se cumpre |
|---|---|---|
| PLG-01 | instalar | § D.1 |
| PLG-02 | inventário contado | § D.2 |
| PLG-03 | oito de nove | § D.2 |
| PLG-04 | dependência | § D.3 |
| PLG-05 | o que não resolve | § D.4 |
| PLG-06 | a regra contra nós | caixa `.honesto` |
| PLG-07 | sanitização e gates | `make check` |
