> **Nota de 09/09/2026 (revisão externa contra-verificada, plano `2026-09-09-revisao-externa-gpt-cap-11.md`)**: as
> referências a versões anteriores do kit neste documento são do intake/design original; o capítulo está em
> `kit--v0.5.1`. A rodada de 09/09 corrigiu três contradições internas (o fluxo raro, a lista de spans e a tabela de
> métricas), a unidade de cobrança, o amostrador depreciado e o "agente que só lê". `svc-08` saiu de `cases`: não há
> caixa com esse identificador — o serviço entra por painéis injetados.

# Capítulo 11 — Ruído → sinal: telemetria com dono e custo Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Primeiro da Parte IV

## Problem Statement

O serviço entra em produção instrumentado: traces, métricas e logs ligados porque "observabilidade é boa prática".
Meses depois, a conta de telemetria é uma das maiores da infraestrutura, o painel tem trinta gráficos que ninguém abre,
o alarme que deveria acordar alguém aponta para um tópico sem assinante — e, quando um pedido falha, não há trace dele,
porque o volume amostrado engoliu o raro. O capítulo troca "ligar tudo" por uma regra: cada sinal responde quem consome,
quem é dono e quanto custa; o que não responde é ruído, e cortar ruído é dizer, por escrito, o que se deixa de ver.

## Goals

- [ ] O leitor inventaria o que o sistema emite, com intervalo, destino e unidade cobrada — e mede antes de cortar.
- [ ] O leitor escreve uma regra de amostragem por tipo de fluxo (raro e caro sempre; volume por razão fixa; ruído descartado; investigação sob demanda).
- [ ] O leitor exige consumidor e dono de cada métrica e prova que cada alarme chega a alguém.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Busca por id, `trace_flags` e sub-agentes de log | capítulo 12 |
| Contrato de instrumentação entre aplicações e coletor | capítulo 06 (caso 26) |
| Teste como sensor | capítulo 07 |
| Custo dos próprios agentes de IA | lacuna honesta — sem caso nosso |
| Escolha de fornecedor de observabilidade | fora do eixo (processo, não produto) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Números dos casos 3 e 5 | cifras exatas do vault, com cliente anônimo | aprovadas pelo fundador em 30/08 e registradas em `docs/autorizacoes/numeros.md` | y |
| "Métricas não são amostradas" | afirmado **como o artefato do serviço real diz**, não como regra do OpenTelemetry | o `evidence-checker` não achou isso na documentação oficial | y |
| `suppressTracing` | citado como o que o serviço fez, com o nome que o plano usa | não há prosa oficial documentando a função | y |
| Unidade de cobrança | "série ativa" apresentada como o modelo de um fornecedor, não como padrão | ressalva da ficha `[Grafana Cloud docs, 2026]` | y |
| Caso 6 (assinatura) | narrado como **risco em aberto**: não foi possível confirmar | é o que a fonte diz; a lição é o método, não o desfecho | y |
| Execuções dos auditores | mostradas como execuções reais sobre fixtures **sintéticas** | política de evidência | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | N/A because o capítulo não descreve código do leitor, e sim decisões de emissão |
| Failure / partial-failure states | RUID-05 (alarme que não alcança ninguém é falha silenciosa) |
| Idempotency / retry | N/A because não há operação repetida no escopo |
| Auth boundaries & rate limits | RUID-03 (telemetria só de sessão autenticada, no caso real) |
| Concurrency / ordering | N/A |
| Data lifecycle / expiry | RUID-04 (retenção e amostragem definem o que existirá depois) |
| Observability | é o próprio assunto: RUID-01..08 |
| External-dependency failure | RUID-06 (o alarme nativo do provedor de nuvem já media o que se ia construir) |
| State-transition integrity | N/A |
| Personal data | RUID-08 (o que se corta não pode virar log com dado pessoal; documento mascarado — cap. 12 detalha) |

---

## User Stories

### P1: Trocar ruído por sinal sem ficar cego ⭐ MVP

**User Story**: As a engenheiro responsável por um serviço em produção, I want uma regra escrita de o que emitir, o que amostrar e o que descartar, com dono e consumidor por sinal so that a conta e o ruído parem de crescer sozinhos sem que eu perca a visibilidade do que importa.

**Why P1**: é a fronteira em que o custo de operar o sistema aparece — e onde "ligar tudo" cobra juros.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado as três perguntas por sinal (quem consome, quem é dono, quanto custa) com a figura e um artefato real por pergunta  <!-- event-driven -->
2. The chapter SHALL injetar do serviço real os spans deliberadamente não criados, a política de amostragem por regra, a economia de séries, a tabela de métricas e a tabela de alarmes, e do plano as medições e as decisões de desenho  <!-- ubiquitous -->
3. WHEN o capítulo cita números de custo ou volume THEN the chapter SHALL usar apenas cifras registradas em `docs/autorizacoes/numeros.md`, com `aprovado=` na caixa e cliente anônimo  <!-- event-driven -->
4. The chapter SHALL conter as regras citáveis "medir antes de cortar", "raiz de trace sem pedido é ruído", "o raro e caro é sempre amostrado" e "cortar é dizer o que se deixa de ver"  <!-- ubiquitous -->
5. IF um alarme aponta para um destino sem assinatura confirmada THEN the chapter SHALL tratá-lo como não existente e mostrar o comando que prova o contrário  <!-- unwanted-behavior -->
6. WHEN o capítulo trata de construir instrumentação nova THEN the chapter SHALL mostrar o caso em que a decisão foi **não** construir, porque o alarme nativo já media aquilo e a alternativa exigia mais privilégio em produção  <!-- event-driven -->
7. WHEN o capítulo afirma comportamento de ferramenta (amostragem, cobrança por série ativa, alerta acionável) THEN the chapter SHALL citar `[Chave, ano]` verificada — e usar paráfrase onde a ficha exige  <!-- event-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0 e ≤ 16 páginas  <!-- event-driven -->

**Independent Test**: o leitor lista, para o próprio serviço, o que emite e com que frequência; marca cada família de métrica com consumidor e dono; escreve a regra de amostragem por tipo de fluxo; e abre a lista de alarmes para conferir, um a um, se o destino tem assinante confirmado.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o corte proposto deixa um fluxo raro e caro sem trace THEN the chapter SHALL recusá-lo explicitamente (é o inverso de um corte)
- IF o custo está correndo THEN the chapter SHALL mostrar a contenção que para o envio na origem, com o período de cegueira declarado
- WHEN não há preço unitário THEN the chapter SHALL falar em volume medido, não em custo estimado

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| RUID-01 | P1: três perguntas por sinal, com figura e artefato | Verified | Verified |
| RUID-02 | P1: trechos reais do serviço e do plano injetados | Verified | Verified |
| RUID-03 | P1: números só aprovados, cliente anônimo | Verified | Verified |
| RUID-04 | P1: regras citáveis de emissão e amostragem | Verified | Verified |
| RUID-05 | P1: alarme sem assinante confirmado não conta | Verified | Verified |
| RUID-06 | P1: a decisão de não construir (alarme nativo, menor privilégio) | Verified | Verified |
| RUID-07 | P1: afirmações de ferramenta com fonte verificada | Verified | Verified |
| RUID-08 | P1: gates verdes e forma Kindle/impresso | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar.
- [ ] `make chapter N=11` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; todo número com `aprovado=`; nenhuma afirmação de ferramenta além da ficha (L-004, L-006).
