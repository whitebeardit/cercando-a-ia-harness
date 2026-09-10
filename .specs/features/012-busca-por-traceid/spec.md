> **Nota de 09/09/2026 (revisão externa contra-verificada, plano `2026-09-09-revisao-externa-gpt-cap-12.md`)**: as
> referências a `kit--v0.4.0` neste documento são do intake/design original; o capítulo está em `kit--v0.5.1`. A
> rodada de 09/09 corrigiu o aviso que faltava no replay (o serviço reprocessa e grava), os "sempre" que só valem
> no caminho instrumentado deste serviço, a guarda de 11/14 dígitos como arame de tropeço, o `Bash` no agente e o
> comando da captura do laboratório. Ver também AD-036: documento que passa na validação não vai para artefato de
> exibição — o sanitizador passou a mascarar CPF/CNPJ válidos em `assets/des/`.

# Capítulo 12 — Sub-agentes de logs e traceId Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Segundo e último da Parte IV

## Problem Statement

Um cliente reporta um erro e manda um identificador. O engenheiro abre a ferramenta de traces, não encontra nada, e
conclui "retenção" — quando o trace nunca foi exportado porque o próprio chamador pediu que não fosse. Ao lado, três
pessoas do time têm três jeitos diferentes de fazer a mesma busca, e cada correção conserta um só. O capítulo troca isso
por um procedimento com ordem fixa — logs primeiro, `trace_flags`, traces depois, linha do tempo pelos nomes de evento —
implementado **uma vez**, com testes, e consumido por todos os canais, incluindo o agente.

## Goals

- [ ] O leitor sabe por onde começar quando um id "não abre", e por que o 404 pode ser a resposta correta.
- [ ] O leitor reconstrói a linha do tempo de um pedido pelos nomes de evento e diz onde ele parou, pela regra.
- [ ] O leitor força um trace sob demanda sem transformar isso em configuração, e mantém uma implementação só da busca.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Custo, amostragem e alarmes | capítulo 11 |
| Regra de negócio com ID | capítulo 05 |
| Contrato de instrumentação | capítulo 06 |
| O script canônico em si (código interno) | não é do kit — lacuna honesta |
| Ferramenta específica de traces ou de logs | fora do eixo (processo, não produto) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Casos 8 e 4 | reusados com ângulo novo (a busca; verificar produção antes de concluir), com remissão explícita aos caps. 05 e 10 | decisão do fundador em 30/08 | y |
| Números dos casos 7 e 24 | cifras exatas, registradas em `docs/autorizacoes/numeros.md` | aprovados em 30/08 | y |
| Demonstração executável | laboratório: `x-cid` → descarte por regra → linha de log achada pelo `cid` (saída real por `make saidas`) | é o que o laboratório consegue provar sem nuvem | y |
| Diferença lab × serviço real | declarada: o laboratório não tem `trace_flags` nem nomes de evento; `trace_id` é o `cid` | honestidade | y |
| Execução do `trace-finder` | mostrada como real sobre fixture **sintética** | política de evidência | y |
| Nome de ferramentas internas | não aparecem: "backend de traces", "serviço de logs", "canal do time" | sanitização | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | TRAC-06 (guarda: 11/14 dígitos é documento, não id; teto de janela) |
| Failure / partial-failure states | TRAC-02 (404 correto × 404 problemático) |
| Idempotency / retry | TRAC-04 (replay exige id de evento novo por causa da deduplicação) |
| Auth boundaries & rate limits | TRAC-05 (a busca bloqueada por permissão — caso 8) |
| Concurrency / ordering | N/A |
| Data lifecycle / expiry | TRAC-02 (retenção como hipótese a descartar, não como conclusão) |
| Observability | é o próprio assunto |
| External-dependency failure | TRAC-05 (falha do provedor depois do 202) |
| State-transition integrity | TRAC-03 (linha do tempo pelos nomes de evento) |
| Personal data | TRAC-06 (documento mascarado no log; nunca buscar por documento) |

---

## User Stories

### P1: Achar um pedido, com procedimento ⭐ MVP

**User Story**: As a engenheiro de plantão, I want um procedimento fixo e uma implementação única para achar o que aconteceu com um pedido so that eu responda com evidência em minutos, sem inventar causa e sem vazar dado pessoal.

**Why P1**: é o que separa "temos observabilidade" de "conseguimos responder".

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado a ordem do procedimento (logs → `trace_flags` → traces → linha do tempo → um próximo movimento) com a figura e um artefato real por etapa  <!-- event-driven -->
2. IF o log da requisição mostra a flag de não amostrado THEN the chapter SHALL dizer que o 404 no backend de traces é o resultado correto, e que o caso contrário (flag ligada e 404) é outro problema, a escalar  <!-- unwanted-behavior -->
3. The chapter SHALL mostrar a trilha de descartes do serviço real — a linha estruturada com `ruleId`/`motivo` e a consulta que a encontra — honrando a promessa feita no capítulo 05  <!-- ubiquitous -->
4. WHEN o capítulo trata de forçar um trace THEN the chapter SHALL apresentar o replay como uma requisição única, com id de evento novo e origem de payload que não seja o log, e SHALL registrar que ligar a flag por padrão recria o ruído do capítulo 11  <!-- event-driven -->
5. The chapter SHALL narrar os casos 8 e 4 com ângulo novo (a busca; verificar produção antes de concluir), remetendo aos capítulos em que já apareceram  <!-- ubiquitous -->
6. WHEN o capítulo mostra o agente de busca THEN the chapter SHALL incluir a guarda que recusa documento de pessoa como identificador e o teto de janela  <!-- event-driven -->
7. WHEN o capítulo demonstra o procedimento no laboratório THEN the chapter SHALL usar a saída real de `assets/saidas/lab-trace-finder.txt` e declarar o que o laboratório **não** tem  <!-- event-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0 e ≤ 16 páginas  <!-- event-driven -->

**Independent Test**: o leitor pega um id de um pedido do próprio sistema, encontra a linha de log correspondente, diz se o trace deveria existir, reconstrói a linha do tempo pelos nomes de evento e escreve — em uma frase — onde o pedido parou e qual é o próximo movimento.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o identificador tem 11 ou 14 dígitos THEN the chapter SHALL recusá-lo como id e pedir o id de correlação
- IF a reentrega em massa (redrive) for proposta como forma de investigar THEN the chapter SHALL dizer que ela não liga trace
- WHEN a permissão para consultar a fonte falta THEN the chapter SHALL mostrar o caminho alternativo e o que ele custa

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| TRAC-01 | P1: procedimento em ordem, com figura e artefato por etapa | Verified | Verified |
| TRAC-02 | P1: `trace_flags` antes de culpar retenção | Verified | Verified |
| TRAC-03 | P1: trilha de descartes e a consulta (promessa do cap. 05) | Verified | Verified |
| TRAC-04 | P1: replay sob demanda, uma requisição, id novo | Verified | Verified (rodada 2: P-1 da rodada 1 fechado — ver validation.md) |
| TRAC-05 | P1: casos 8 e 4 com ângulo novo | Verified | Verified |
| TRAC-06 | P1: guardas do agente (documento, janela, token) | Verified | Verified (rodada 2: P-3 da rodada 1 fechado — ver validation.md) |
| TRAC-07 | P1: demonstração real no laboratório, com limites declarados | Verified | Verified |
| TRAC-08 | P1: gates verdes e forma | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar.
- [ ] `make chapter N=12` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Saída do laboratório real (L-001); nenhum mecanismo sem `arquivo:linha` (L-004); números com `aprovado=`.
