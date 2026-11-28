# Capítulo 15 — Quando (não) escalar Specification

> **Nota de 22/11/2026 (Bloco J, item 83)**: o critério de tamanho passa de 16 para **17 páginas no PDF**, por
> decisão do autor, depois do parágrafo da seção 7 sobre a palestra (`[Tan, 2026]`, `[Tan, 2026b]`). Os critérios
> aprovados não foram reescritos.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · **Último capítulo do livro**

## Problem Statement

O leitor chegou ao fim com um repositório cercado e um método que funciona num time. Falta a decisão que ninguém
escreve: até onde levar isso, e como saber que uma etapa terminou. Sem critério escrito, "terminou" vira opinião de
quem tem mais pressa, e o roteiro de adoção vira calendário — as datas passam, as fases não fecham, e o piloto dura
para sempre. Este capítulo entrega o portão: critério de entrada, critério de saída, e a saída que quase ninguém
escreve — a que autoriza **não** avançar. E fecha o livro pagando duas promessas feitas nos caps. 02 e 04.

## Goals

- [ ] O leitor escreve o critério de saída da fase em que está, numa frase que outra pessoa avalia sem ele.
- [ ] O leitor põe "não avançar" na lista de resultados possíveis, por escrito, antes de começar.
- [ ] O leitor prova que o sensor está recebendo antes de dar uma fase por concluída.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| Caso 1 | já publicado nos caps. 01 e 14 — corte decidido pelo fundador em 31/08; fica remissão de uma linha |
| Onda, matriz `hold → go`, recertificação, owner por vertical | cap. 14 |
| Catálogo de sub-agentes e painel de métricas | caps. 10, 11 e 12 |
| Os sete princípios do método | são a espinha dos caps. 01–10 |
| Managed settings e sandbox explicados | cap. 04 — aqui só a promessa paga |
| A checklist de fases §§ 1–4 na íntegra | apêndice C |
| Um modelo de maturidade com níveis | o capítulo entrega fases com critério, não níveis |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Caso 1 | **cortado** | terceira aparição seria reciclagem visível | y (fundador, 31/08) |
| A pré-condição furada | **publicada**, com data e motivo | um livro que fecha com "nada avança sem critério" vira pregação se omitir que os autores avançaram sem | y (fundador, 31/08) |
| Fonte da tabela de fases | artefato do kit quando houver equivalência; tabela do vault para o que o artefato não traz | o artefato é executável e versionado | y |
| Critério da fase 4 | o arquivo do kit traz a linha de critério desde a v0.5.4 (kit #15), igual à tabela do vault | conferido no artefato na `kit--v0.5.6` | y |
| Second brain | 3 camadas em ~2,7 pp, apoiadas na regra já promovida no kit | o cap. 16 foi cortado e este material foi absorvido | y |
| Causalidade da §6 | as histórias geraram **conserto, não contenção** — declarado na Honestidade | não há evidência de que alguém decidiu não escalar por causa delas | y |
| Contagens | todas da captura, na ref pinada | L-007 e L-011 | y |

**Open questions:** none - all resolved or logged above.

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | FASE-02 (o critério de entrada: quem decide, com que dado) |
| Failure / partial-failure states | FASE-06 (o sensor que não recebe: silêncio lido como saúde) |
| Idempotency / retry | N/A |
| Auth boundaries & rate limits | FASE-06 (falha de acesso não é evidência de ausência) |
| Concurrency / ordering | FASE-01 (fase ≠ onda ≠ fase de card) |
| Data lifecycle / expiry | FASE-07 (check de frescor; o contexto que encolhe) |
| Observability | FASE-06 (provar que o canal recebe, por invariante externo) |
| External-dependency failure | FASE-05 (gatilho escrito que reabre; dependência ociosa adiada) |
| State-transition integrity | FASE-03 (o portão com duas saídas) |
| Personal data | FASE-08 (nenhum nome, e-mail ou valor de contrato das fontes) |

---

## User Stories

### P1: Escrever o critério que autoriza parar ⭐ MVP

**User Story**: As a tech lead que precisa decidir até onde levar o método, I want um portão de fase com critério de entrada, critério de saída e a opção escrita de não avançar so that a adoção avance por evidência conferível em vez de por calendário — e pare quando tiver de parar, com data e motivo.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL distinguir **fase** de **onda** (cap. 14) e de **fase de card** (cap. 09) antes de qualquer outra coisa: onda promove quem e o quê; fase promove a organização inteira, e é a única com critério de saída escrito antes de começar  <!-- ubiquitous -->
2. The chapter SHALL apresentar as sete fases com o critério de saída de cada uma, e **nenhuma linha da tabela pode trazer critério que não esteja em `kit:docs/fases-checklist.md` (ref pinada) ou na tabela de fases do vault**; a tabela SHALL declarar a própria natureza (resumo do roteiro; o executável é o artefato)  <!-- ubiquitous -->
3. The chapter SHALL nomear o que quase todo roteiro não tem — o **critério de entrada** (quem decide, com que dado) — usando o caso 27 como contraexemplo: tem fases, entregáveis, critérios de aceite e plano de verificação, e não anda  <!-- ubiquitous -->
4. WHEN o capítulo trata do portão THEN the chapter SHALL mostrar a saída que autoriza **não avançar**, escrita antes de começar, e SHALL distinguir *parado* de *parado por decisão, com nome e data*  <!-- event-driven -->
5. The chapter SHALL pagar as duas promessas dos caps. 02 e 04, medindo a lacuna da fase 5 por comando na ref pinada, e SHALL registrar que o critério de saída dessa fase **não era aferível** porque a linha de base nunca tinha sido medida (emenda de 20/11/2026, revisão de voz: a primeira rodada foi medida em 19/11/2026 no serviço real e entra na seção 4, com o que ficou sem medir)  <!-- ubiquitous -->
6. IF uma decisão é de não escalar THEN the chapter SHALL exigir o gatilho escrito que a reabre — um evento, com a data de releitura que confere se ele disparou — e SHALL mostrar o avesso: desligar sem registrar data nem motivo  <!-- unwanted-behavior -->
7. The chapter SHALL mostrar que um critério de saída só vale o que valer o sensor que o avalia, nas três camadas (canal de escrita, de leitura e de entrada), e SHALL declarar que essas histórias geraram conserto, não contenção  <!-- ubiquitous -->
8. The chapter SHALL manter zero nomes de cliente, produto e pessoa, zero e-mails e **zero valores de contrato** — as fontes dos casos 40 e 41 são densas neles  <!-- ubiquitous -->
9. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0, ≤ 16 páginas, sem repetir faixa publicada dos caps. 01, 04, 11, 13 e 14, e SHALL fechar o livro ecoando o cap. 00 sem repetir suas palavras  <!-- event-driven -->

**Independent Test**: o leitor escreve, para a fase em que a equipe dele está, o critério de saída e o de entrada; entrega o critério de saída a alguém que não trabalhou na fase; e essa pessoa dá o veredito sem pedir a opinião de quem escreveu.

---

## Edge Cases

- IF a fase depender de uma decisão humana THEN "parado" e "parado por decisão, com nome e data" são estados diferentes, e só o segundo é aceitável
- IF um sensor responder "zero" THEN a pergunta seguinte é se ele podia ver — falha de acesso não é evidência de ausência
- WHEN um "não agora" não tiver gatilho escrito THEN ele vira piloto eterno, que é o modo de falha desta fase

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| FASE-01 | P1: fase ≠ onda ≠ fase de card | Pending | Pending |
| FASE-02 | P1: as sete fases e seus critérios, ancorados no artefato | Pending | Pending |
| FASE-03 | P1: o critério de entrada, e o contraexemplo | Pending | Pending |
| FASE-04 | P1: a saída que autoriza não avançar | Pending | Pending |
| FASE-05 | P1: as duas promessas pagas e a lacuna medida | Pending | Pending |
| FASE-06 | P1: gatilho escrito, e o avesso | Pending | Pending |
| FASE-07 | P1: o critério vale o que vale o sensor | Pending | Pending |
| FASE-08 | P1: zero nomes, e-mails e valores de contrato | Pending | Pending |
| FASE-09 | P1: gates, forma, não-repetição e o fecho do livro | Pending | Pending |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 9 total, 9 mapped to tasks, 0 unmapped

---

## Success Criteria

- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar; **`evidence-checker` rodado sobre as §§ 2 e 6 antes do revisor**.
- [ ] `make chapter N=15` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas.
- [ ] Número novo só com linha em `numeros.md` (emenda de 20/11/2026: a linha de base e os casos do Bloco J que trazem número, itens 40, 43 e 45, têm linha com data na coluna "Aprovado em"); grep de nomes e de valores de contrato vazio; a captura reproduz na ref pinada.
