# Apêndice A — A árvore de referência Specification

**Status**: Approved
**Type**: Medium

## Problem Statement

O livro apresenta os arquivos do cerco um por vez, ao longo de dezesseis capítulos. Quem termina de ler sabe o que
cada um faz e não sabe como eles ficam **juntos** no disco, nem por onde começar na segunda-feira. Um desenho de
árvore resolveria mal: envelheceria na primeira mudança do kit e não provaria nada.

## User Stories

**US-1** — Como leitor que terminou o livro, quero ver todos os arquivos do cerco juntos, com uma linha dizendo o
que cada um faz e qual capítulo o ensina, para abrir o editor sem reler.

**US-2** — Como leitor com pressa, quero saber quais arquivos preciso preencher e em que ordem, para não escrever
regra para problema que ainda não tive.

**US-3** — Como leitor cético, quero que a árvore seja o resultado de uma execução real, não um desenho.

## Requirements (EARS)

- **ARV-01** — A árvore DEVE vir de execução real do instalador do kit num diretório vazio, na ref pinada,
  capturada por script; nenhuma linha digitada à mão.
- **ARV-02** — O comando impresso DEVE ser o comando executado (`tools/check-capturas.py`).
- **ARV-03** — Cada arquivo da árvore DEVE ter uma linha dizendo o que é e o capítulo que o ensina.
- **ARV-04** — O apêndice DEVE dizer o que **não** vem na árvore e por quê.
- **ARV-05** — O apêndice DEVE dar a ordem de preenchimento, com a razão de cada posição.
- **ARV-06** — O apêndice DEVE dizer como a árvore cresce, ligando cada crescimento ao capítulo.
- **ARV-07** — O apêndice DEVE declarar que nenhum dos repositórios reais do livro é igual a esta árvore.
- **ARV-08** — Zero nome de cliente, pessoa, host ou cifra; `make check` exit 0; ≤ 8 pp.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| ARV-01 | captura gerada por `capture-tree.sh`, painel injetado por `sh:` | `inject.py --check`; reexecutar o script |
| ARV-02 | comando impresso = executado | `tools/check-capturas.py` |
| ARV-03 | toda linha da árvore na tabela, com capítulo correto | contar arquivos × linhas da tabela |
| ARV-04 | a lista do que não vem está escrita | leitura |
| ARV-05 | três passos com razão | leitura |
| ARV-06 | tabela de crescimento com capítulo por linha | leitura |
| ARV-07 | caixa `.honesto` com a divergência dos repositórios reais | leitura |
| ARV-08 | gates verdes, ≤ 8 pp | `make check`, `make stats` |

## Out of Scope

- Explicar cada mecanismo (é o corpo do livro); o apêndice remete.
- Os perfis de stack (apêndices E e F) e a checklist por fase (apêndice C).
- A árvore de um repositório maduro: a caixa de Honestidade declara que ela não existe aqui.

## Assumptions & Open Questions

- **Assumido**: o perfil padrão do instalador continua sendo `--claude`; se mudar, a captura muda sozinha e a
  tabela precisa ser reconferida.
Open questions:

- **Aberta**: se o apêndice deve mostrar também a árvore com `--cursor`. Decisão: não — o capítulo 13 já trata da
  paridade, e duas árvores dobrariam o tamanho sem dobrar o uso.

## Requirement Traceability

| Requisito | Critério | Onde se cumpre |
|---|---|---|
| ARV-01 | execução real capturada | `assets/saidas/livro-arvore-referencia.txt`, `tools/capture-tree.sh` |
| ARV-02 | comando impresso = executado | `tools/check-capturas.py` |
| ARV-03 | doze linhas | § A.1 |
| ARV-04 | o que não vem | fim da § A.1 |
| ARV-05 | ordem | § A.2 |
| ARV-06 | crescimento | § A.3 |
| ARV-07 | divergência real | caixa `.honesto` |
| ARV-08 | gates | `make check`, `make stats` |
