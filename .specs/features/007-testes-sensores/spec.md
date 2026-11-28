> **Nota de 07/09/2026 (revisão externa contra-verificada, plano `2026-09-07-revisao-externa-gpt-cap-07.md`)**: este
> documento é do intake original (laboratório .NET: "anatomia" do documento de testes como artefato, `.verified.txt`,
> Feathers "baixa-média"). O capítulo foi rebaseado em 30/08 para o laboratório Node/TS (`kit--v0.5.1`: Jest, snapshot
> `.snap`) e, em 07/09, a "anatomia" passou a ser o teste real sanitizado; Feathers subiu a fonte primária. Leia os
> critérios com essa tradução; o registro do que vale está em `validation.md`.

# Capítulo 07 — Testes como sensores; legado: congelar antes de mexer Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Quarto e último da Parte II

## Problem Statement

O agente entrega com "todos os testes passando" e a produção quebra na primeira nota fiscal real; ou a suíte fica
vermelha e verde sem ninguém mexer no código, e o time aprende a desconfiar dela; ou o código de 2014 que ninguém
explica é "modernizado de passagem" e o frete de um estado muda sem que nada acuse. Nos três casos o problema é o mesmo:
não havia sensor — ou havia um sensor que não media nada com nome. O capítulo faz do teste um sensor (nomeado pela regra
ou pelo comportamento, recusado pelo runner se não tiver nome, estável sem depender de ordem) e, no legado, ensina a
congelar o comportamento atual com um baseline aprovado por humano antes de deixar qualquer agente refatorar.

## Goals

- [ ] O leitor nomeia cada teste pelo que ele vigia e faz o runner recusar teste sem nome.
- [ ] O leitor monta teste de integração com stack real e transporte falso, sem dependência de ordem, e sabe por que cobertura é piso.
- [ ] O leitor escreve um characterization test para código que ninguém explica, aprova o baseline à mão e bloqueia a aprovação automática.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Regra de negócio com ID nos testes | capítulo 05 |
| Rules por caminho (`rules/legacy.md`) | capítulo 04 — só referência |
| Telemetria como sensor de produção | capítulo 11 |
| Mutation testing com caso real | lacuna honesta |
| Números operacionais | não aprovados |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Exemplo central do legado | laboratório (`CalculadoraFrete` + characterization test + saídas reais de `make saidas`) | é o único artefato com baseline, rampa e hook | y |
| Exemplo central do sensor em serviço | serviço real: `testing.md` (naming por `testRegex`, anatomia, incidente de ordem, record/replay, coverage) | é onde a lição foi paga | y |
| Caso 19 | narrado como "quatro rodadas de bugs reais num script nunca testado; incidente virou gatilho obrigatório", sem valores, CNPJ, nomes ou IDs de registro | sanitização (inventário: valores/CNPJ removidos) | y |
| `[Feathers, 2004]` | só paráfrase ("legado é código sem teste"; characterization documenta o comportamento atual), sem aspas nem página | confiança baixa-média na ficha | y |
| `[Nagappan et al., 2008]` | números só com as frases exatas da ficha e a ressalva "estudos de caso, sem randomização" | confiança alta com limitação declarada | y |
| Saídas do laboratório | geradas por `make saidas` (dotnet real), nunca digitadas | política: saída real | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Fazer do teste um sensor e congelar o legado antes de mexer ⭐ MVP

**User Story**: As a engenheiro que vai deixar um agente tocar em código com histórico, I want testes que digam o que quebrou pelo nome, que não dependam de ordem, e um baseline do legado aprovado por humano so that "todos os testes passando" signifique alguma coisa antes do merge — inclusive no código que ninguém explica.

**Why P1**: sem sensor com nome, todo gate da Parte II (hooks, regra com ID, contrato) fica cego; sem baseline, o agente refatora o legado no escuro.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado a tese "teste é sensor com nome" com a figura, o caso 19 como tensão e a base científica em prosa leve (`[Nagappan et al., 2008]` com ressalva; `[Feathers, 2004]` em paráfrase)  <!-- event-driven -->
2. The chapter SHALL injetar do serviço real a seção Naming (painel), a anatomia do teste de integração (código) e o trecho "Watch out for" do incidente de ordem (painel), e do kit o `CalculadoraFrete.cs`, o characterization test, o cabeçalho do `.verified.txt`, a rampa do `Directory.Build.props` e as linhas do `AGENTS.md` sobre `--no-build` e `*.verified.txt`  <!-- ubiquitous -->
3. WHEN o capítulo mostra a primeira execução e a execução verde do characterization test THEN the chapter SHALL usar as saídas reais `assets/saidas/lab-characterization-*.txt` geradas por `make saidas`  <!-- event-driven -->
4. The chapter SHALL conter as regras citáveis "teste sem nome não é sensor", "suíte que fica vermelha e verde sem mudança de código ensina o time a desconfiar dela", "no legado, congele antes de mexer: `.verified.txt` só humano aprova" e "cobertura é piso, não sensor"  <!-- ubiquitous -->
5. WHEN o capítulo narra os casos 19 e svc-07 THEN the chapter SHALL seguir estritamente as linhas citadas, sem valores, CNPJ, nomes, IDs de registro, hosts ou nomes de ferramenta além do permitido  <!-- event-driven -->
6. IF não há caso real de mutation testing THEN the chapter SHALL dizer isso numa caixa Honestidade no fim da §7, antes do "Você consegue", junto com "cobertura é piso" e "o laboratório nunca sofreu a dependência de ordem" — casa única dessa confissão (AD-053, 16/09/2026)  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas fora de painéis)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega um módulo do próprio sistema que ninguém explica, escreve um characterization test com seed fixo, roda uma vez (falha, gera o recebido), lê o recebido, aprova à mão e faz o CI recusar aprovação automática — e renomeia um teste genérico pelo comportamento que ele vigia.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o characterization test roda sem baseline THEN the chapter SHALL mostrar que ele falha e gera `.received.txt` (saída real), não que "passa e cria o baseline"
- IF o `.verified.txt` muda num PR THEN the chapter SHALL dizer que é mudança de comportamento a explicar, conforme `rules/legacy.md` (cap. 04) e o `AGENTS.md` do laboratório
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro o trecho de record/replay

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| SENS-01 | P1: tese, figura, caso 19 e base científica | Done | Verified |
| SENS-02 | P1: trechos reais do serviço e do kit injetados | Done | Verified |
| SENS-03 | P1: saídas reais do characterization test | Done | Verified |
| SENS-04 | P1: regras citáveis | Done | Verified |
| SENS-05 | P1: casos 19/svc-07 estritos e sanitizados | Done | Verified |
| SENS-06 | P1: honestidade (mutation, cobertura, laboratório) | Done | Verified |
| SENS-07 | P1: forma Kindle | Done | Verified |
| SENS-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=07` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Zero identificadores; nenhum mecanismo afirmado sem `arquivo:linha` (L-004); saídas do laboratório reais (L-001).

## Nota de 27/11/2026 — critérios 4 e 6 depois do lote de voz (AD-055)

O lote de revisão de voz cortou os vereditos em negrito do capítulo. As quatro regras do critério 4 continuam no
texto como conteúdo, sem a redação literal pedida acima: "sensor tem nome" na abertura da seção 2 e na frase para
levar; a suíte que fica vermelha e verde na caixa do caso `svc-07`; "congele antes de mexer" e o baseline aprovado
por humano na frase para levar; "cobertura é piso" na seção 4 e na lista do "Você consegue". No critério 6, a caixa
Honestidade passou a dizer que o *mutation testing* com ferramenta não aparece em caso nosso (as mutações do cap. 9
foram escolhidas à mão), que a dependência de ordem vem do serviço real e que o laboratório não tem piso de
cobertura. Conferido pelo `book-reviewer` na rodada de 27/11/2026 (`validation.md`).

