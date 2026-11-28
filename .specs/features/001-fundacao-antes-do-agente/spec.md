# Capítulo 01 — IA é amplificador: fundação antes do agente Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Primeiro capítulo da Parte I; introduz a base científica do livro

## Problem Statement

A pergunta que chega primeiro é "qual ferramenta ligo?". A pesquisa e os nossos clientes respondem outra coisa: o agente
amplifica o que o repositório já é. Onde há controle de versão com regras, testes que falham de verdade, CI que bloqueia e
lotes pequenos, ele acelera; onde não há, ele acelera o caos — e o time sente o contrário do que está acontecendo. O
capítulo dá as quatro perguntas da fundação, o que já foi medido sobre isso (com fontes verificadas, em leitura leve) e um
caso real de cliente que fez a fundação antes de ligar o agente de review.

## Goals

- [ ] O leitor responde, com evidência do próprio repositório, às quatro perguntas da fundação e decide o que precisa existir antes de ligar o agente.
- [ ] O leitor sai com a tese "IA é amplificador" sustentada por pesquisa citada — e sabe o que essa pesquisa não diz.
- [ ] O capítulo mostra a fundação em dois lugares reais: o serviço real (gates locais e de CI) e um cliente que sequenciou políticas → migração → treinamento → agente.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Onde cada informação vive (quatro casas) | capítulo 02 |
| Conteúdo do `AGENTS.md` | capítulo 03 |
| Hooks, permissões e rules em detalhe | capítulo 04 |
| Testes de caracterização e legado | capítulo 07 |
| As sete fases completas e os loops | capítulo 15 |
| Nomear clientes | AD-004: anônimo (cliente A, cliente B) até autorização escrita |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Base científica dentro do capítulo, não antes | seção curta "O que já foi medido" (≤ 1,5 pág.) + caixas técnicas; lista no Apêndice H | decisão do fundador (29/08): leitura leve, base necessária | y |
| Número só com confiança "alta" no corpo | 19 % [METR, 2025], 55,8 % [Peng et al., 2023], 26 % [Cui et al., 2026], ~40 % [Pearce et al., 2022], 40–90 % [Nagappan et al., 2008]; os −1,5 %/−7,2 % do DORA 2024 entraram no corpo em 29/08/2026 após verificação nas fontes primárias (post dos autores + página dora.dev/ai); em 06/09/2026 entraram `[METR, 2026]` (atualização da própria METR — só qualitativa no corpo, números na caixa técnica, porque os intervalos incluem zero) e a chave `[Cui et al., 2026]` (publicação definitiva, Crossref) | `docs/referencias.md` | y |
| Síntese entre estudos é hipótese | §3.1 diz que a leitura "amplificador" é hipótese (a mesma que a METR propõe), não resultado; §3.2 e §3.3 marcam inferência do autor e associação de survey | revisão externa de 06/09/2026: os estudos diferem em população, tarefa e métrica | y |
| A esteira "bloqueia" só se a plataforma bloquear | a figura e a caixa `svc-02` da §5 descrevem o serviço como está (a prosa da §5 deixou de repetir a caixa em 14/11/2026): três gates verdadeiros, hook local contornável, esteira que avisa, proteção de branch ausente na leitura de 06/09/2026 — o texto diz isso e registra que a recomendação foi feita ao cliente | leitura na API da plataforma em 06/09/2026 (`main` sem proteção; só regra de organização contra apagar branch), registrada no vault do cliente e citada como `fonte=`; decisão do fundador (06/09, à noite): **o repositório do cliente não se toca** — o livro usa a cópia sanitizada e conta a lacuna | y |
| Caso 1 está em curso | narrar o que a fonte registra até 27/08 (cutover do último time agendado) e dizer que está em curso | não antecipar resultado | y |
| Caso 25 sem identificadores | "kubeconfig apontando para clusters de uma conta antiga, endpoint morto"; sem contas, nomes de cluster, região ou usuário | sanitização classe D | y |
| Linha de base DORA nunca medida | prosa logo depois do painel da fase 0 (critério 6): a checklist pede, nem cliente nem a nossa operação mediu, e o fundador diz por quê (Bloco G, pergunta 7) | lacuna declarada | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Saber o que precisa existir antes de ligar o agente ⭐ MVP

**User Story**: As a engenheiro ou tech lead que quer ligar um agente de código num repositório existente, I want saber quais fundações precisam existir antes e por que so that o agente amplifique acerto, não caos — e eu consiga provar isso com evidência, não com sensação.

**Why P1**: é a tese que dá nome ao livro ("cercar"); os capítulos seguintes assumem que a fundação existe.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado as quatro perguntas da fundação (versionado e protegido? testes rodam e falham? CI bloqueia? lote pequeno?) com um critério verificável para cada  <!-- event-driven -->
2. The chapter SHALL sustentar a tese "IA é amplificador" com citações inline `[Chave, ano]` que existem em `docs/referencias.md`, usando no corpo só números de confiança alta  <!-- ubiquitous -->
3. WHEN o capítulo cita pesquisa THEN the chapter SHALL dizer, na mesma seção ou em caixa, o que a pesquisa NÃO mede (indivíduos em tarefas ≠ organizações com harness)  <!-- event-driven -->
4. WHEN o capítulo cita o serviço real THEN the chapter SHALL usar apenas trechos de `assets/des/` (ci.yml, .husky, commitlint) e a caixa `.caso-real` com classe, fonte e sanitização  <!-- event-driven -->
5. WHEN o capítulo narra o cliente A (caso 1 e 2) THEN the chapter SHALL seguir estritamente as linhas citadas da fonte e marcar o que ainda está em curso  <!-- event-driven -->
6. IF um critério da fundação não tem medição real nos nossos clientes (linha de base DORA) THEN the chapter SHALL declarar isso em prosa, logo depois do painel da fase 0, em vez de inventar número — sem caixa própria: a promessa "quando tivermos, entra aqui" fica só na caixa Honestidade da §3.3 (AD-053, 16/09/2026)  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em inject, evidência, palavras proibidas, nomes, largura, links, figuras e citações com exit 0  <!-- event-driven -->

**Independent Test**: um leitor abre o próprio repositório e, com a checklist do capítulo, responde às quatro perguntas com um comando ou arquivo como evidência para cada — e nomeia a primeira que falha.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF uma citação tem confiança "média" ou "baixa" em `docs/referencias.md` THEN the chapter SHALL usá-la sem número no corpo (ou só em caixa técnica com ressalva)
- IF o leitor está numa empresa sem CI THEN the chapter SHALL apontar a fase 0 da checklist do kit, não pular para a fase 1
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro a seção de menor evidência (registrar em `tasks.md`)

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| FUND-01 | P1: quatro perguntas da fundação com critério | Done | Verified |
| FUND-02 | P1: tese sustentada por citações verificadas | Done | Verified |
| FUND-03 | P1: o que a pesquisa não mede | Done | Verified |
| FUND-04 | P1: serviço real só sanitizado | Done | Verified |
| FUND-05 | P1: cliente A estrito à fonte; em curso marcado | Done | Verified |
| FUND-06 | P1: linha de base declarada em prosa, sem caixa própria (AD-053) | Done | Verified |
| FUND-07 | P1: forma Kindle | Done | Verified |
| FUND-08 | P1: gates verdes (inclui citações) | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=01` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas em `make stats`.
- [ ] Zero identificadores de clientes; toda citação inline existe em `docs/referencias.md`.
