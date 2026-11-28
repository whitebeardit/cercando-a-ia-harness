> **Nota de 22/11/2026 (bump para `kit--v0.6.0`, tlc-spec-driven 4.1.0; AD-057; Bloco J, itens 78 e 79)**: os
> critérios abaixo que falam de `validation.md` do Verifier, de três mutações e de sensor de discriminação valem hoje
> para `proofs.md` e `verification.md`, para as treze e dezoito mutações do laboratório e para a mutação pedida pelo
> kit. O critério de tamanho passa de 16 para **17 páginas no PDF**, por decisão do autor em 22/11/2026. Os critérios
> aprovados não foram reescritos; o registro do que vale está em `validation.md` (rodadas 6 e 7).
>
> **Nota de 08/09/2026 (revisão externa contra-verificada, plano `2026-09-08-revisao-externa-gpt-cap-09.md`)**: este
> documento é do intake/design original (laboratório .NET: ORD-231, `orders-sample`, CANC-0n, RN-ORD-012, `kit--v0.2.0`).
> O capítulo foi rebaseado em 30/08 para o laboratório Node/TS (`kit--v0.5.1`, feature ENR-042, critérios ING-01..07) e,
> em 08/09, corrigiu o que a rodada de 30/08 herdou do .NET: a tabela "evidência ou zero" existe no laboratório antigo,
> não no atual, e o gate determinístico do método foi testado com um mutante (L-030). Leia os critérios com essa
> tradução; o registro do que vale está em `validation.md`.

# Capítulo 09 — Do plano ao Verifier Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Meio da Parte III

## Problem Statement

Com o card pronto, a tentação é pedir "implementa" e olhar o PR no fim. O que se perde nesse salto é o lugar onde as
decisões caras acontecem: o "o quê" (critérios de aceite que viram teste), o "como" (tarefas pequenas o bastante para
serem verificadas uma a uma) e o "pronto" (alguém que não escreveu o código confere que ele faz o que a spec diz, e
tenta quebrá-lo). O capítulo mostra o caminho com dois gates humanos e um Verifier obrigatório, num serviço real
construído a partir de um pacote de handoff e no laboratório do kit executado de ponta a ponta pelo método.

## Goals

- [ ] O leitor executa uma feature Large com spec (EARS + IDs), gate 1, design/tasks, gate 2, execução tarefa a tarefa e Verifier independente.
- [ ] O leitor lê um `validation.md` distinguindo evidência (`arquivo:linha`, exit code, mutação morta) de opinião.
- [ ] O leitor entende por que uma lição vai para um arquivo gerado e uma armadilha para o contexto canônico.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Definition of Ready e porteiro | capítulo 08 |
| Revisor de PR e política de evidência classe D | capítulo 10 |
| Regras de negócio com ID (RN-ORD-012 em detalhe) | capítulo 05 |
| Mutation testing completo | lacuna honesta do livro (sem caso real) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| O serviço real não usou o método formal | dizer isso: o pacote de handoff e o plano de bugfix mostram os mesmos mecanismos (ordem, invariantes, "não invente", validador, ground rules, critérios de aceite) com outros nomes | honestidade; evita retroprojetar o método | y |
| Trechos do plano de bugfix | só *ground rules* (itens 3–7) e critérios de aceite da fatia 1 | ≤ 25 linhas por trecho; 862 linhas no total | y |
| Sensor de discriminação | descrito como mutação leve (3 mutações comportamentais), nunca como mutation testing | fiel ao `validation.md` do laboratório | y |
| Caso 23 (editorial) | um parágrafo: mesmo princípio autor ≠ revisor em outro domínio, estrito às linhas | analogia de mecanismo, não de conteúdo | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Executar uma feature com gates e verificador independente ⭐ MVP

**User Story**: As a tech lead que vai executar a primeira feature com um agente pelo método, I want saber onde ficam os gates humanos, como se parte o trabalho em tarefas verificáveis e quem confere o resultado so that "pronto" signifique "verificado por quem não escreveu", com evidência que eu possa ler.

**Why P1**: é o miolo da Parte III; o cap. 10 assume o `validation.md` produzido aqui.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado as quatro fases (Specify, Design, Tasks, Execute) com os dois gates humanos e o Verifier obrigatório, com citação do método  <!-- event-driven -->
2. The chapter SHALL mostrar uma tarefa atômica real com "Done when" verificável e tabela evidência-ou-zero (`arquivo:linha` + asserção) injetada do laboratório em ref pinada  <!-- ubiquitous -->
3. WHEN o capítulo descreve o Verifier THEN the chapter SHALL injetar o relatório real (sensor de discriminação, gate check, summary) e explicar cada parte sem inflar (3 mutações = sensor leve)  <!-- event-driven -->
4. WHEN o capítulo cita o serviço real THEN the chapter SHALL usar apenas trechos de `assets/des/docs/features/plan/…` e `assets/des/docs/fixes/…` (sanitizados) em caixa `.caso-real`, dizendo que o método formal não foi usado ali  <!-- event-driven -->
5. WHEN o capítulo narra os casos 11 e 23 THEN the chapter SHALL seguir estritamente as linhas citadas  <!-- event-driven -->
6. IF o livro não tem caso de mutation testing completo THEN the chapter SHALL dizer isso na prosa da §6 (o sensor de discriminação não substitui *mutation testing*), remetendo ao cap. 7, que é a casa única dessa confissão — sem caixa Honestidade neste capítulo: o gate mudo já está narrado na §3 e o serviço real sem o método formal na §7 (AD-053, 16/09/2026)  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor abre o `validation.md` do laboratório e, com o capítulo, aponta para cada critério CANC-0n a linha de teste que o prova e para cada mutação o teste que a matou — sem ajuda.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o autor da feature é o mesmo agente que verifica THEN the chapter SHALL dizer que o relatório não vale (autor ≠ verificador é regra do método, não preferência)
- IF um gate é julgado com binário velho THEN the chapter SHALL apontar L-001 e o gate do Verifier com build fresco
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro o trecho do plano de bugfix

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| VERF-01 | P1: quatro fases, dois gates, Verifier obrigatório | Done | Verified |
| VERF-02 | P1: tarefa atômica real com evidência-ou-zero | Done | Verified |
| VERF-03 | P1: relatório do Verifier real, sem inflar | Done | Verified |
| VERF-04 | P1: serviço real só sanitizado, com a ressalva do método | Done | Verified |
| VERF-05 | P1: casos 11 e 23 estritos | Done | Verified |
| VERF-06 | P1: mutation testing declarado na prosa da §6, sem caixa (AD-053) | Done | Verified |
| VERF-07 | P1: forma Kindle | Done | Verified |
| VERF-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=09` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; nenhum mecanismo afirmado sem `arquivo:linha` (L-004).
