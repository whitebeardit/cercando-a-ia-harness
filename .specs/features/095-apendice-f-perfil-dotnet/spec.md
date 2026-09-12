# Apêndice F — Perfil .NET Specification

**Status**: Approved
**Type**: Medium

## Problem Statement

O eixo do livro é o processo, e as stacks são perfis. O apêndice E traz o perfil Node/TypeScript do serviço real;
falta o de .NET. E a leitura de teste do apêndice E disse, com todas as letras, que a forma dele **não serve de
molde**: E se organiza pelo repositório, entrega oito seções e responde "o que faço com isto" na última frase. O
leitor .NET chega aqui com um item de checklist travado por um nome de outra stack, e precisa da tradução primeiro.

## User Stories

**US-1** — Como líder técnico de uma casa .NET, quero a tradução mecanismo a mecanismo logo na abertura, para
destravar o item que me trouxe aqui sem ler o apêndice inteiro.

**US-2** — Como quem vai copiar, quero ver o arquivo real que implementa cada mecanismo, e saber o que dele é do
exemplo e não serve para mim.

**US-3** — Como quem vai começar amanhã, quero uma ordem de execução com a razão de cada passo.

## Requirements (EARS)

- **DOT-01** — O apêndice DEVE abrir pela tabela de tradução, injetada do kit, não por descrição de repositório.
- **DOT-02** — Cada mecanismo tratado DEVE trazer o arquivo real do `orders-sample`, por diretiva `snip`.
- **DOT-03** — O apêndice DEVE separar, por peça, **o que se copia** do **o que é do exemplo**.
- **DOT-04** — O apêndice DEVE dar a ordem de começo, com a razão de cada posição, e citar a armadilha registrada
  como lição no exemplo (`--no-build`).
- **DOT-05** — Onde o artefato do kit for internamente inconsistente (o título diz "cinco mecanismos" e a tabela
  tem sete linhas), o apêndice DEVE explicar em vez de repetir ou esconder.
- **DOT-06** — O apêndice DEVE declarar que o `orders-sample` é exemplo sintético e que não há operação real em
  .NET por trás.
- **DOT-07** — Zero nome de cliente, pessoa, host ou cifra; `make check` exit 0; ≤ 10 pp.

## Acceptance Criteria

| ID | Critério | Como se verifica |
|---|---|---|
| DOT-01 | primeira seção = tabela injetada | `inject.py --check`; ordem das seções |
| DOT-02 | um painel por mecanismo tratado, com conteúdo | contar painéis e medir altura |
| DOT-03 | tabela seu × nosso com uma linha por peça | leitura |
| DOT-04 | cinco passos com razão; `--no-build` citado | conferir contra `.specs/LESSONS.md` do exemplo |
| DOT-05 | a divergência 5 × 7 está explicada | contar as linhas da tabela injetada |
| DOT-06 | o limite está escrito — em caixa `.honesto` só se passar no critério do guia (AD-042) | leitura |
| DOT-07 | gates verdes, ≤ 10 pp | `make check`, `make stats` |

## Out of Scope

- Ensinar os mecanismos: são os capítulos 5, 6, 7 e 9; o apêndice traduz.
- O perfil Node/TypeScript (apêndice E) e a árvore comum (apêndice A).
- Cursor: a paridade é assunto do capítulo 13.

## Assumptions & Open Questions

- **Assumido**: o `orders-sample` continua na ref pinada com as mesmas 58 entradas; se mudar, os cinco painéis
  precisam ser reconferidos.

Open questions:

- **Aberta**: se o apêndice E deve ser reformado para o molde deste (mecanismo primeiro, corte seu × nosso, começo
  no início). A leitura de teste do E pede; a decisão é do autor e está registrada no handoff.

## Requirement Traceability

| Requisito | Critério | Onde se cumpre |
|---|---|---|
| DOT-01 | tabela primeiro | § F.1 |
| DOT-02 | quatro arquivos reais | §§ F.2, F.3, F.4 |
| DOT-03 | seu × nosso | § F.5 |
| DOT-04 | ordem de começo | § F.6 |
| DOT-05 | cinco × sete | fim da § F.1 |
| DOT-06 | limite declarado | caixa `.honesto` |
| DOT-07 | gates | `make check`, `make stats` |
