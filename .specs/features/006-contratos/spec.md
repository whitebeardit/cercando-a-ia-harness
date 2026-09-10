# Capítulo 06 — Contratos: o que o runtime valida e o que o CI diff-a Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Terceiro da Parte II

## Problem Statement

O agente adiciona um campo na resposta da API "porque o front precisava", renomeia outro "para ficar consistente" e
publica o evento com um atributo a mais. Nenhum teste quebra — os testes são do produtor. Quebram os consumidores, dias
depois, em outro repositório, em outro time. O contrato existia como um arquivo YAML que ninguém validava e como uma
página de wiki que ninguém lia. O capítulo faz do contrato código: no repositório dono, validado em runtime nos dois
sentidos, comparado no CI a cada mudança, e alterado só por versão.

## Goals

- [ ] O leitor liga validação de request e response contra o contrato em runtime e entende o que isso pega (e o que custa).
- [ ] O leitor roda um diff de contrato no CI e adota a regra "compatível ou versionado; remoção = deprecação com prazo".
- [ ] O leitor sabe que decisão sem enforcement é opinião — e o que "enforced-by" quer dizer num ADR.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Revisor de contrato (agente) em detalhe | capítulo 10 |
| Multi-repo, quem é dono do contrato, ondas | capítulo 14 |
| Pact em CI com caso real | lacuna honesta |
| Números operacionais | não aprovados |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Exemplo central | o serviço real (contrato validado em runtime, request e response; schema 2020-12 na borda) | único com validação de resposta em produção | y |
| Laboratório | evento como contrato (record + regra de versão) e ADR com `enforced-by`; sem API — dito | fidelidade | y |
| Caso 26 | contrato de instrumentação: endpoints/CORS/atributos/onboarding, sem URLs nem nomes de ferramenta além do que a política permite | sanitização | y |
| Caso 16 | "decisão de não construir, com gatilhos" como ADR sem enforcement técnico — o enforcement é o registro + os gatilhos | ângulo: contrato de decisão | y |
| Ferramentas | só o que o evidence-checker confirmou (oasdiff, validateResponses, Pact, AsyncAPI, Ajv, OAS 3.0/3.1) | política classe B | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Fazer do contrato código com enforcement ⭐ MVP

**User Story**: As a engenheiro cujo serviço tem consumidores fora dele, I want que o contrato seja validado em runtime, comparado no CI e versionado so that um agente (ou uma pessoa) não consiga quebrar um consumidor sem que algo fique vermelho antes do merge.

**Why P1**: é a fronteira onde o dano do agente sai do repositório; sem enforcement, todo o resto da Parte II protege só o produtor.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado os três mecanismos (runtime valida, CI compara, revisor lista) com a figura e um artefato real por mecanismo  <!-- event-driven -->
2. The chapter SHALL injetar trechos do contrato real (`service.yaml`), das convenções e do schema do evento, e a rule de contratos do kit (renderizada; o cabeçalho `paths:` está no cap. 02 — AD-029, 07/09/2026), o record do evento público e o ADR com `enforced-by`  <!-- ubiquitous -->
3. WHEN o capítulo afirma comportamento de ferramenta (validateResponses, oasdiff, Pact, AsyncAPI, Ajv, OAS 3.0/3.1) THEN the chapter SHALL citar `[Chave, ano]` verificada — nada além  <!-- event-driven -->
4. The chapter SHALL conter as regras citáveis "compatível ou versionado; remoção = deprecação com prazo", "contrato → produtor → consumidor" e "consumidor não encontrado não é 'não existe'"  <!-- ubiquitous -->
5. WHEN o capítulo narra os casos 26 e 16 THEN the chapter SHALL seguir estritamente as linhas citadas, sem URLs, hosts ou nomes de ferramenta de terceiros além do permitido  <!-- event-driven -->
6. IF não há caso real de diff de contrato/Pact em CI THEN the chapter SHALL dizer isso numa caixa Honestidade  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega um endpoint ou evento do próprio serviço, liga a validação de resposta (ou o schema na borda), roda um diff contra a versão anterior do contrato e lista quem consome — antes de mudar um campo.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF a resposta não conforma ao contrato THEN the chapter SHALL dizer o que acontece em produção segundo o artefato real — o que o validador pega e o que não pega, conferido rodando a ferramenta na versão em uso (AD-030, 07/09/2026) —, não segundo a intuição
- IF o serviço não tem API HTTP (só eventos) THEN the chapter SHALL mostrar o contrato como schema/record versionado
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro o caso 16

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| CONT-01 | P1: três mecanismos com artefato real e figura | Done | Verified |
| CONT-02 | P1: trechos reais do serviço e do kit injetados | Done | Verified |
| CONT-03 | P1: ferramentas só com fonte | Done | Verified |
| CONT-04 | P1: regras citáveis | Done | Verified |
| CONT-05 | P1: casos 26/16 estritos e sanitizados | Done | Verified |
| CONT-06 | P1: honestidade sobre diff/Pact em CI | Done | Verified |
| CONT-07 | P1: forma Kindle | Done | Verified |
| CONT-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=06` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; nenhum mecanismo afirmado sem `arquivo:linha` (L-004).
