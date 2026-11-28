# Capítulo 05 — Regra de negócio com ID rastreável Specification

> **Nota de 23/11/2026 (lote de voz; Bloco J, item 89)**: o capítulo foi reescrito com relatos do autor e ocupa
> entre 17 e 18 páginas no PDF (16,1 na estimativa do `make stats`). O autor aceitou o tamanho nessa data
> ("Aceito o tamanho."), sem cortar os casos 20 e 22. Os critérios aprovados não foram reescritos.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Segundo da Parte II

## Problem Statement

A regra "só pedido aberto admite cancelamento parcial" existe em três cabeças, num card fechado e em dois `if` espalhados.
O agente implementa uma versão, o revisor lembra de outra, o teste — quando existe — prova uma terceira. Ninguém consegue
responder "onde está a regra?" com um caminho de arquivo. O capítulo dá à regra um endereço e um identificador que
aparece no documento, no código, no teste e na exceção — para que o agente ache por `grep`, o revisor rastreie, e a
produção diga qual regra recusou.

## Goals

- [ ] O leitor escreve o documento de regras do próprio domínio no modelo de bloco (ID, EARS, código, teste, confiança, dono, data).
- [ ] O leitor coloca o mesmo ID no nome do teste e na exceção, e entende por que isso muda a vida do agente e do revisor.
- [ ] O leitor distingue regra de negócio (documento) de armadilha (contexto canônico) e de regra transversal (vault).

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Contratos públicos e versionamento | capítulo 06 |
| Testes de caracterização e legado | capítulo 07 |
| Caso 31 (billing como bounded context) | autorização a checar |
| Números operacionais dos casos 8 e 20 | não aprovados |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Exemplo central | RN-ENR-004 no laboratório Node/TS (`kit--v0.5.1`; única regra `verified`, com os quatro lugares verificáveis) — era RN-ORD-012/C# em `kit--v0.2.0` até o rebase de 30/08/2026 (AD-014, rodada 3); `context.md` e `design.md` são do intake original e foram anotados em 07/09/2026 | rastreável na tag | y |
| Alcance das promessas (07/09/2026) | "o teste é a evidência" (não prova); `verified` = evidência no escopo do teste; o `grep` confirma presença, não equivalência; o teste de arquitetura é sensor — bloqueia só como check obrigatório da esteira (cap. 04); serviço real = rastreabilidade parcial; casos motivam, não medem; hipóteses rotuladas (caso 8); ciclo de vida do ID no exercício | revisão externa contra-verificada (plano `2026-09-07-revisao-externa-gpt-cap-05.md`) | y |
| Frase da Thoughtworks no painel da skill | a fonte existe — Böckeler (Thoughtworks), "TDD inside the agent loop", série Exploring Gen AI — e diz o que o kit resume; ficha `[Böckeler, 2026]` e uma frase no §7; issue no kit para a skill citar | política classe C: claim de pesquisa impresso exige ficha, mesmo injetado | y |
| Serviço real | motor de merge: as regras vivem no cabeçalho de uma função pura com referência à spec; os casos dourados são testes nomeados — "o mesmo objetivo, outro mecanismo": rastreabilidade parcial, sem identificador único nos quatro lugares (07/09/2026) | fidelidade | y |
| Casos 8, 20, 22 | curtos, uma lição cada (regra mal lida; operação irreversível sem regra escrita; convenção que virou comando) | ritmo | y |
| Honestidade | as regras `inferred` do laboratório ficam visíveis no painel — é o estado real | não maquiar | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Dar endereço e ID a cada regra de negócio ⭐ MVP

**User Story**: As a engenheiro que pede ao agente para implementar ou mudar uma regra de negócio, I want que a regra tenha um único lugar de verdade e um ID que atravesse documento, código, teste e exceção so that o agente implemente a regra certa, o revisor prove que está certa e a produção diga qual regra falhou.

**Why P1**: sem isso, "conforme a regra" é opinião; com isso, é `grep`.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado os quatro lugares do ID com o exemplo real injetado de cada um (documento, código, teste, exceção) e a figura  <!-- event-driven -->
2. The chapter SHALL mostrar o modelo de bloco do documento de regras (ID, EARS, código, teste, confiança, dono, data) e a diferença card = mudança / documento = estado  <!-- ubiquitous -->
3. WHEN o capítulo cita EARS THEN the chapter SHALL citar `[Mavin et al., 2009]` conforme a confiança registrada  <!-- event-driven -->
4. WHEN o capítulo cita o serviço real THEN the chapter SHALL usar só trechos de `assets/des/src/…` (sanitizados) em caixa `.caso-real`, dizendo que lá os IDs são seções da spec e casos numerados  <!-- event-driven -->
5. WHEN o capítulo narra os casos 8, 20 e 22 THEN the chapter SHALL seguir estritamente as linhas citadas, sem nomes de clientes, provedores ou produtos de terceiros, sem números  <!-- event-driven -->
6. IF o laboratório tem regras sem teste completo (`inferred` = lida do código, sem prova completa) THEN the chapter SHALL mostrar isso como está e explicar a confiança — `verified` como evidência no escopo do teste, não prova da regra —, em vez de esconder  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega uma regra do próprio sistema que hoje só existe em código, escreve o bloco no documento, renomeia o teste (ou cria um) com o ID, faz a exceção carregar o ID — e roda `grep -r RN-` para ver os quatro lugares.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF a regra cruza serviços THEN the chapter SHALL dizer que ela sobe para o vault e o documento local aponta (cap. 02)
- IF uma regra está no `AGENTS.md` THEN the chapter SHALL dizer que é lugar errado (fato de negócio não é gotcha) — "Não faça" da skill
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro os casos 20/22

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| RNID-01 | P1: quatro lugares com exemplo real e figura | Verified | Done |
| RNID-02 | P1: modelo de bloco; card × documento | Verified | Done |
| RNID-03 | P1: EARS citado conforme confiança | Verified | Done |
| RNID-04 | P1: serviço real só sanitizado, com a ressalva | Verified | Done |
| RNID-05 | P1: casos 8/20/22 estritos, sem nomes nem números | Verified | Done |
| RNID-06 | P1: regras `inferred` mostradas como estão | Verified | Done |
| RNID-07 | P1: forma Kindle | Verified | Done |
| RNID-08 | P1: gates verdes | Verified | Done |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=05` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; nenhum mecanismo afirmado sem `arquivo:linha` (L-004).
