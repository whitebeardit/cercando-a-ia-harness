# Apêndice A — A árvore de referência Specification

**Status**: Approved
**Type**: Medium

## Problem Statement

O livro apresenta os arquivos do cerco um por vez, ao longo de dezessete capítulos. Quem termina de ler sabe o que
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
  capturada por script; nenhuma linha digitada à mão. O script DEVE clonar da mesma origem que imprime, DEVE
  falhar à vista se o clone, o instalador ou a listagem falharem, DEVE conferir que a listagem é o que o instalador
  disse ter criado, e DEVE registrar o commit para o qual a tag resolveu.
- **ARV-02** — O comando impresso DEVE ser o comando executado — programa, argumentos e origem
  (`tools/check-capturas.py`, que reprova um mutante com URL impressa e caminho executado antes de conferir).
- **ARV-03** — Cada arquivo da árvore DEVE ter uma linha dizendo o que é e onde se aprende (capítulo ou apêndice).
- **ARV-04** — O apêndice DEVE dizer o que **não** vem na árvore e por quê.
- **ARV-05** — O apêndice DEVE dar a ordem de preenchimento, com a razão de cada posição.
- **ARV-06** — O apêndice DEVE dizer como a árvore cresce, ligando cada crescimento ao capítulo.
- **ARV-07** — O apêndice DEVE declarar que nenhum dos repositórios reais do livro é igual a esta árvore.
- **ARV-08** — Zero nome de cliente, pessoa, host ou cifra; `make check` exit 0; ≤ 8 pp.
- **ARV-09** — Cada um dos treze arquivos DEVE ter ação (manter, ler, testar, preencher, ajustar, copiar) e momento
  declarados; o texto DEVE mandar ler o `settings.json` e os hooks antes da primeira sessão; e DEVE dizer o que o
  instalador não entrega do cerco (catracas 3 e 4 do capítulo 4, testes, esteira) sem chamar a árvore de cerco inteiro.
- **ARV-10** — Voz de referência (guia de estilo › Apêndice, AD-042): `tools/check-apendice.py` exit 0; abertura em
  três parágrafos curtos e três avisos antes do painel; sem escrituração da produção na prosa.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| ARV-01 | captura gerada por `capture-tree.sh` da URL pública, com commit, sem `\|\| true`; painel injetado por `sh:` | `inject.py --check`; reexecutar o script; ler o bloco |
| ARV-02 | comando impresso = executado, argumentos inclusos | `tools/check-capturas.py` (mutante embutido; a versão anterior do script reprova) |
| ARV-03 | toda linha da árvore na tabela, com remissão correta | contar arquivos × linhas da tabela; `check-remissoes.py` |
| ARV-04 | a lista do que não vem está escrita | leitura |
| ARV-05 | três passos com razão | leitura |
| ARV-06 | tabela de crescimento com capítulo por linha | leitura |
| ARV-07 | a divergência dos repositórios reais está escrita — em caixa `.honesto` só se passar no critério do guia (AD-042) | leitura |
| ARV-08 | gates verdes, ≤ 8 pp | `make check`, `make stats` |
| ARV-09 | tabela dos treze com ação e momento; `settings.json` lido no dia 1; o que falta do cerco | leitura; contar linhas × arquivos |
| ARV-10 | voz de referência | `python3 tools/check-apendice.py book/90-arvore-referencia.md` exit 0; leitura |

## Out of Scope

- Explicar cada mecanismo (é o corpo do livro); o apêndice remete.
- Os perfis de stack (apêndices E e F) e a checklist por fase (apêndice C).
- A árvore de um repositório maduro: a linha "Limite:" no fim da A.3 declara que ela não existe aqui (AD-053: sem caixa).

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
| ARV-02 | comando impresso = executado, com argumentos | `tools/check-capturas.py` |
| ARV-03 | treze linhas, onde aprender | § A.1 |
| ARV-04 | o que não vem | fim da § A.1 |
| ARV-05 | ordem | § A.2 |
| ARV-06 | crescimento | § A.3 |
| ARV-07 | divergência real | linha "Limite:" no fim da A.3 (AD-053) |
| ARV-08 | gates | `make check`, `make stats` |
| ARV-09 | ação e momento; o que falta | § A.2 (tabela e passo 2); fim da § A.1 |
| ARV-10 | voz de referência | abertura; `check-apendice` |
