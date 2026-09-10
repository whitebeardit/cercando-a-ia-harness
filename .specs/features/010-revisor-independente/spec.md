> **Nota de 09/09/2026 (revisão externa contra-verificada, plano `2026-09-09-revisao-externa-gpt-cap-10.md`)**: este
> documento é do intake/design original (`agents/dotnet-reviewer.md`, `kit--v0.2.0`). O capítulo foi rebaseado para
> `agents/code-reviewer.md` em `kit--v0.5.1`, e em 09/09 corrigiu o que a rodada anterior não pegou: os dois revisores
> declaram `Bash` (não são só-leitura) e o gate de evidência não pega qualquer número. **Dívida registrada**: esta
> feature não tem `leitor-teste.md` (22 das 27 têm) — entra antes do fechamento do M6.

# Capítulo 10 — Revisor independente e evidência Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Fecha a Parte III

## Problem Statement

O PR chega com o relatório do Verifier, e a revisão humana vira o gargalo — ou vira carimbo. Nos dois casos o mesmo
erro se repete: o autor (pessoa ou agente) é quem mais confia no próprio trabalho e quem menos enxerga o que falta. O
capítulo instala um revisor que não escreveu o código, com o checklist do repositório, que devolve achados na forma
"arquivo:linha, severidade, como provar" e diz onde um humano é obrigatório — e fixa a regra que vale para código, para
documentos e para este livro: toda afirmação factual tem uma classe de evidência; sem fonte, é zero.

## Goals

- [ ] O leitor instala um revisor independente (agente com checklist do repo) antes do revisor humano e sabe ler os achados.
- [ ] O leitor classifica afirmações em A/B/C/D e recusa a que não tem fonte.
- [ ] O leitor entende, com casos, por que "quem escreveu não confere" — e por que isso vale para o próprio livro.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Verifier e sensor de discriminação | capítulo 09 |
| Hooks que bloqueiam | capítulo 04 |
| Telemetria, custo de séries | capítulo 11 |
| Números do caso 4 (séries, custo) | não aprovados (`docs/autorizacoes/numeros.md`) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| O livro como caso | placar real de rodadas por capítulo, gerado por comando (`make saidas`), e o Summary real de um relatório | caso classe D da própria operação, verificável no repo | y |
| Casos 13 e 23 reaproveitados | um parágrafo cada, com o ângulo "o autor não viu" — sem repetir as narrativas dos caps. 03 e 09 | mesmo fato, lição diferente | y |
| Evidência científica | citada sem números onde a confiança é média; Bacchelli & Bird só como achado qualitativo | política de evidência | y |
| Caso 4 sem números | "dois stacks; produção no antigo; label gerando séries" | números não aprovados | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Instalar um revisor que não escreveu e exigir evidência ⭐ MVP

**User Story**: As a tech lead que aprova PRs escritos com agentes, I want um revisor independente que devolva achados verificáveis e uma regra clara para o que conta como evidência so that eu aprove com prova, não com confiança — a minha ou a do agente.

**Why P1**: fecha o ciclo card → PR; sem isso, o método termina num carimbo.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado o revisor independente do kit (checklist por severidade, formato do achado, "precisa de humano em") com o agente injetado em ref pinada  <!-- event-driven -->
2. The chapter SHALL conter a regra citável "evidência ou zero" e as quatro classes de evidência (A–D) com o que cada uma exige  <!-- ubiquitous -->
3. WHEN o capítulo cita pesquisa sobre revisão THEN the chapter SHALL respeitar a confiança registrada em `docs/referencias.md` (sem número onde é média)  <!-- event-driven -->
4. WHEN o capítulo usa o próprio livro como caso THEN the chapter SHALL injetar capturas reais (placar de rodadas; Summary de um relatório) geradas por `make saidas`  <!-- event-driven -->
5. WHEN o capítulo narra os casos 4, 13 e 23 THEN the chapter SHALL seguir estritamente as linhas citadas, sem números do caso 4  <!-- event-driven -->
6. IF não há medição de defeitos evitados por revisão de agente THEN the chapter SHALL dizer isso numa caixa Honestidade  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega o último PR aprovado do time, roda o revisor do kit (ou aplica o checklist à mão) e produz uma lista de achados com `arquivo:linha`, severidade e como provar — e classifica cada afirmação da descrição do PR em A/B/C/D.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o revisor-agente é o mesmo que escreveu o código THEN the chapter SHALL dizer que o achado não vale como revisão
- IF um achado vem sem `arquivo:linha` THEN the chapter SHALL tratá-lo como opinião, não como achado
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro a seção do livro como caso

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| REV-01 | P1: revisor do kit com checklist, formato e "precisa de humano" | Verified | Verified |
| REV-02 | P1: "evidência ou zero" e classes A–D | Verified | Verified |
| REV-03 | P1: pesquisa citada conforme confiança | Verified | Verified |
| REV-04 | P1: o livro como caso, por captura real | Verified | Verified |
| REV-05 | P1: casos 4/13/23 estritos, sem números | Verified | Verified |
| REV-06 | P1: honestidade sobre medição | Verified | Verified |
| REV-07 | P1: forma Kindle | Verified | Verified |
| REV-08 | P1: gates verdes | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=10` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; zero números não aprovados.
