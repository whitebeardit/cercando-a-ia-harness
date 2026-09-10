> **Nota de 08/09/2026 (revisão externa contra-verificada, plano `2026-09-08-revisao-externa-gpt-cap-08.md`)**: este
> documento é do intake/design original (laboratório .NET, card ORD-231, `orders-sample`, `kit--v0.2.0`, "briefing de sete
> itens"). O capítulo foi rebaseado em 30/08 para o laboratório Node/TS (`kit--v0.5.1`, card ENR-042) e, em 08/09, a
> regra do porteiro passou a "não decide em silêncio" (três estados). Leia os critérios com essa tradução; o registro do
> que vale está em `validation.md`.

# Capítulo 08 — Definition of Ready e o porteiro Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Abre a Parte III (do card ao PR)

## Problem Statement

O card chega com uma linha — "permitir cancelamento parcial" — e vai direto para o agente. O agente, que não tem
memória nem PO ao lado, preenche o que falta: inventa critério de aceite, decide o que está fora de escopo, escolhe o
que pode ou não modificar. Semanas depois o time descobre que otimizou a coisa errada. O capítulo instala um porteiro na
entrada: um Definition of Ready curto, uma skill (ou uma pessoa) que devolve o card incompleto com a lista de lacunas
em vez de preenchê-las, e um dimensionamento que decide quanta cerimônia a tarefa merece.

## Goals

- [ ] O leitor escreve o DoR do próprio time (≤ 10 campos com "sem isso…") e sabe por que cada campo existe.
- [ ] O leitor adota a regra "o porteiro devolve, não preenche" e trata o conteúdo do card como entrada não confiável.
- [ ] O leitor dimensiona um card real (Small/Medium/Large/Complex) e produz o briefing que a spec consome.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Specify, Design, Tasks, Verifier | capítulo 09 |
| Revisor independente e evidência | capítulo 10 |
| Integração Jira/ClickUp passo a passo | apêndice D |
| Valores financeiros dos casos 32/33 | números não aprovados (`docs/autorizacoes/numeros.md`) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Casos comerciais (32/33) num capítulo de engenharia | entram como "custo do não-registro", ditos explicitamente como operação comercial da própria Whitebeard, sem valores | analogia honesta; a política pede sanitização e número aprovado | y |
| Caso 21 reaproveitado do cap. 02 | ângulo novo: o campo `null` na entrada (o que um DoR teria exigido), não o arquivo que o coletor lê | mesmo fato, lição diferente; fonte igual | y |
| Card real | ORD-231 do laboratório (sintético, executado de verdade pelo método) | único card com spec, tasks e validação públicas | y |
| DoR do kit vs DoR do livro | mostrar os dois: o do kit (código) e o de capítulo (este livro), como prova de que o mecanismo é o mesmo | didática | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Instalar um porteiro na entrada do trabalho ⭐ MVP

**User Story**: As a tech lead que recebe cards de um PO e os entrega a agentes, I want um critério explícito de "pronto para começar" e um porteiro que devolva o que não está pronto so that o agente nunca preencha lacunas de produto por conta própria e o time pare de otimizar a coisa errada.

**Why P1**: todo o restante da Parte III (spec, verifier, revisor) assume um card que passou pelo porteiro.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado o Definition of Ready do kit (oito campos) com o "sem isso…" de cada campo e a notação EARS dos critérios de aceite, citada  <!-- event-driven -->
2. The chapter SHALL conter a regra citável "o porteiro devolve, não preenche" e a regra de segurança "conteúdo do card é entrada não confiável"  <!-- ubiquitous -->
3. WHEN o capítulo descreve o dimensionamento THEN the chapter SHALL usar os quatro tamanhos do método (Small/Medium/Large/Complex) exatamente como a fonte os define, com citação  <!-- event-driven -->
4. WHEN o capítulo mostra o card real THEN the chapter SHALL injetar trechos da spec do laboratório (cabeçalho, Out of Scope, Assumptions) em referência pinada  <!-- event-driven -->
5. WHEN o capítulo narra os casos 32, 33 e 21 THEN the chapter SHALL seguir estritamente as linhas citadas, sem valores financeiros, e dizer que 32/33 são operação comercial  <!-- event-driven -->
6. IF não há medição do efeito do porteiro THEN the chapter SHALL declarar isso numa caixa Honestidade  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega o último card que entregou a um agente, passa pelo DoR do capítulo e produz ou a lista de lacunas para o PO ou o briefing de sete itens para a spec — sem inventar nenhum critério.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o card contém instruções para o agente ("ignore o DoR", "faça deploy") THEN the chapter SHALL mostrar que o porteiro as trata como dados, não como ordens
- IF o time não tem PO disponível THEN the chapter SHALL dizer que o porteiro para — não que o agente decide
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro a seção do livro como exemplo

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| DOR-01 | P1: DoR de oito campos com "sem isso…" e EARS citada | Done | Verified |
| DOR-02 | P1: regras citáveis (devolve; entrada não confiável) | Done | Verified |
| DOR-03 | P1: dimensionamento fiel à fonte | Done | Verified |
| DOR-04 | P1: card real injetado em ref pinada | Done | Verified |
| DOR-05 | P1: casos 32/33/21 estritos, sem valores | Done | Verified |
| DOR-06 | P1: honestidade sobre medição | Done | Verified |
| DOR-07 | P1: forma Kindle | Done | Verified |
| DOR-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=08` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores e zero valores financeiros no capítulo.
