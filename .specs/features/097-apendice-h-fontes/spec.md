# Apêndice H — Fontes, atribuições e licenças Specification

**Status**: Approved
**Type**: Small

> Nota de processo: o texto do apêndice existia antes desta spec — foi escrito no mesmo ato dos apêndices A–G
> (02/09) e só ganhou spec depois da leitura de teste (03/09). O desvio está registrado em `.specs/LESSONS.md`
> (sinal `spec_deviation`, feature 097). Os requisitos abaixo são os que o texto tem de cumprir, não uma
> descrição do que já estava lá: dois deles (FON-04 e FON-06) só passaram a valer com a correção da leitura de teste.
>
> Emenda de 13/09/2026 (revisão externa do apêndice H, AD-048; parecer em
> `.specs/plans/2026-09-13-revisao-externa-gpt-apendice-h.md`): FON-02, FON-04, FON-07 e FON-08 reescritos; FON-09 e
> FON-10 novos. A lista impressa passa a trazer só as fichas citadas (D-H2), a confiança composta aparece inteira, a
> H.4 vira tabela de licenças com os direitos do texto (D-H4), e o teto de páginas passa a ser o medido (D-H3).
> A rodada 8 do book-reviewer (reprovada) acrescentou à FON-10 a leitura de célula com escape e a contagem de células.

## Problem Statement

Até 06/09/2026 (histórico; os números de hoje estão na H.1 e na validação), o livro citava 51 fontes (48 até 06/09/2026; `[METR, 2026]` entrou em 06/09, `[GitHub Docs hooks, 2026]` e `[Böckeler, 2026]` em 07/09) na forma `[Chave, ano]`, cada uma com classe de confiança, e afirma que número com confiança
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
- **FON-02** — WHEN `make inject` roda THEN o script SHALL conferir que o número de referências citadas, a contagem
  por confiança das citadas e o número de fichas de leitura de apoio escritos na H.1 batem com a tabela e com as
  citações do livro, e reprovar a construção se não baterem.
- **FON-03** — The appendix SHALL explicar a régua de confiança (alta / média / baixa) como descrição de **como o
  dado foi conferido**, e a regra "média ou baixa não entra no corpo do texto".
- **FON-04** — The appendix SHALL dizer, por material, onde ele está, a licença e o que ela permite: kit e harness
  (MIT, com URL e a condição de manter o aviso de copyright e o de permissão), método de especificação (Tech Leads
  Club, CC BY 4.0, com URL e as condições), serviço real (só leitura, sob autorização registrada, **não** MIT) e o
  texto, as figuras e a capa (todos os direitos reservados; citar com fonte, reproduzir pede autorização, com o canal
  do pedido). A linha de cada material SHALL dizer como o leitor o reconhece no livro: o começo do título do painel (*kit* ou
  *laboratório*, *este livro*, *serviço real*). A H.3 SHALL
  nomear as ferramentas diretas de construção com versão e licença, iguais às do `NOTICE.md`.
- **FON-05** — The appendix SHALL descrever as quatro classes de evidência (A–D) e os quatro atributos que toda caixa
  de caso real carrega, do jeito que o gate `check-evidence` os confere.
- **FON-06** — The appendix SHALL afirmar sobre nomes só o que o hook de nomes garante: clientes, pessoas, produtos
  **de clientes** e cidades — nunca "produtos" em geral, porque ferramentas de terceiros são nomeadas o livro inteiro.
- **FON-07** — IF o apêndice cita uma quantidade (referências, confiança, fichas de apoio, famílias tipográficas)
  THEN ela SHALL ser contada, e as contagens de referências, confiança e apoio SHALL aparecer uma vez só, na H.1,
  conferidas pelo script (FON-02) — nem a H.5 nem o título do painel repetem número.
- **FON-08** — The appendix SHALL passar em `make check` e `make all validate` com exit 0, sem nome de cliente, pessoa,
  host ou cifra, e ocupar no PDF o que for medido depois de cada mudança de fichas, registrado na validação (D-H3: a
  bibliografia é a trilha verificável e cresce com o livro; em 13/09/2026, 13 pp, pp. 301–313).
- **FON-09** — The appendix SHALL passar em `tools/check-apendice.py` (voz de referência, AD-042), com exit 0.
- **FON-10** — WHEN `check-citations.py` ou `bibliografia.py` rodam THEN eles SHALL ler a chave só da primeira célula
  das linhas da tabela, pela mesma leitura (`tools/citacoes.py`), e reprovar linha com número de células diferente de sete, chave duplicada, chave citada fora da
  tabela, ficha não citada sem a marca "leitura de apoio" na coluna Caps. e ficha marcada que o texto cite.

## Acceptance Criteria

| ID | Critério | Como medir |
|---|---|---|
| FON-01 | `docs/bibliografia.md` gerado; H.5 o injeta por `snip` com `render: doc` | `grep -c 'snip: docs/bibliografia.md' book/97-fontes.md` = 1; arquivo com cabeçalho "gerado por" |
| FON-02 | alterar um número no H → `make inject` falha com a mensagem do script | teste manual registrado na validação |
| FON-03 | H.1 tem a régua e a regra em negrito | leitura |
| FON-04 | H.4 em tabela Material · Onde está · Licença · O que você pode fazer; H.3 com versões e licenças | leitura contra `LICENSE`, `NOTICE.md` e `tools/node_modules/*/package.json` |
| FON-05 | tabela A–D e os quatro atributos | leitura contra `tools/check-evidence.py` |
| FON-06 | "produtos de clientes" | `grep -c 'os produtos dele' book/97-fontes.md` = 1 |
| FON-07 | 75 citadas / 67 altas / 8 médias / nenhuma baixa / 5 de apoio (16/09, com `[Gloaguen et al., 2026]` e `[Lulla et al., 2026]`, AD-054; antes 73/65 em 13/09); três famílias | saída do script; `grep -c '\*\*[0-9]' book/97-fontes.md` só na H.1 |
| FON-08 | gates verdes; páginas medidas; o que sai impresso | `make check`, `make all validate`, `pdftotext` e `pdffonts` do PDF de impressão (nenhum comentário de gerador impresso; famílias declaradas na H.3 = famílias embutidas) |
| FON-09 | voz de referência | `python3 tools/check-apendice.py book/97-fontes.md` = 0 erro (no `make check`) |
| FON-10 | parser da tabela, células com escape e marca de apoio | 18 mutantes em cópia fora do repositório (validação, correções da rodada 8) |

## Out of Scope

- Reimprimir a tabela inteira de referências (sete colunas, citações de até 475 caracteres) — cabe no repositório,
  não no papel; o apêndice imprime chave, citação e confiança.
- Errata: o apêndice aponta para "a errata do repositório público", e o repositório público só existe no lançamento.
- Autorizações de cliente (`docs/autorizacoes/`): o apêndice diz que existem e onde; não as reproduz.

## Assumptions & Open Questions

- A tabela `docs/referencias.md` é a fonte única, com sete colunas. Uma célula que precisa conter `|` o escreve
  escapado (`\|`); os scripts dividem a linha respeitando o escape (`tools/citacoes.py`), leem as colunas por posição
  e reprovam linha com outro número de células. Até 13/09/2026 sete linhas tinham `|` dentro de célula (quatro
  escapadas, três não) e a divisão ingênua cortava cinco citações impressas.
- Quatro das sete fichas citadas de confiança média estão anotadas "média-alta"; a lista imprime o rótulo inteiro e a
  contagem as põe em média (a regra conta pelo primeiro nível da célula). Célula composta ("alta (…) · média (…)")
  aparece inteira na lista e conta pelo primeiro nível.
- `[Cihan et al., 2025]` passou de média para alta em 13/09/2026 pela régua da própria H.1 (número lido na fonte
  primária); a ressalva de *preprint* fica no "O que NÃO diz" (D-H1).
- Aberto: se a errata deve apontar uma URL antes do lançamento. Decisão do fundador.

## Requirement Traceability

| Requisito | Seção do apêndice | Gate |
|---|---|---|
| FON-01, FON-02, FON-07 | H.1, H.5 | `tools/bibliografia.py` (no `make inject`) |
| FON-03 | H.1 | leitor-teste |
| FON-04 | H.3, H.4 | book-reviewer |
| FON-05, FON-06 | H.2 | `check-evidence`, hook de nomes |
| FON-08 | todas | `make check`, `make all validate`, medição no PDF |
| FON-09 | todas | `tools/check-apendice.py` |
| FON-10 | H.1, H.5 | `tools/citacoes.py`, `check-citations.py`, `bibliografia.py` |
