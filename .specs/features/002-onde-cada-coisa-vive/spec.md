# Capítulo 02 — Onde cada coisa vive Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · **Piloto** da 1ª entrega do livro

## Problem Statement

Engenheiros instalam skills, criam um `CLAUDE.md` e param aí: a regra de negócio vai para o prompt, a decisão de
arquitetura fica no chat, o grafo de dependências é escrito à mão e a política de segurança vive na memória de quem
configurou. Sem um critério de onde cada informação vive, o repositório "cercado" apodrece em semanas. O capítulo dá
o critério — quatro casas e uma regra de decisão — com dois repositórios reais para mostrar cada casa.

## Goals

- [ ] O leitor classifica qualquer fato do próprio repositório em REPO, VAULT, GERADO ou ORG e nomeia o arquivo.
- [ ] O leitor sai com a regra de decisão em uma frase e com a árvore de referência dos dois repositórios reais.
- [ ] O capítulo é honesto sobre as casas que o exemplo ainda não exercita.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Conteúdo do `AGENTS.md` linha a linha | capítulo 03 |
| Hooks, permissões e rules em detalhe | capítulo 04 |
| Second brain/GBrain como produto | capítulo 16 (opcional) |
| Nomear o cliente ou o serviço real | AD-004/AD-010: anônimo até autorização escrita |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| As quatro casas bastam | REPO, VAULT, GERADO, ORG — sem quinta casa "pessoal" (`CLAUDE.local.md`, `~/.claude`, a auto memory do Claude Code) | pessoal não é da empresa; citar como nota, não como casa; auto memory acrescentada em 06/09/2026 pela doc oficial | y |
| As casas são modelo do livro | o texto diz "modelo deste livro, não padrão da indústria"; ORG definida por quem pode remover, não pelo tamanho do dano; VAULT consultado por MCP ou pasta compartilhada | revisão externa de 06/09/2026 | y |
| O serviço real aparece anônimo | "um serviço de enriquecimento de dados em produção" | AD-010 | y |
| Caso 33 sem número | usar "o maior cliente" sem valores | números exigem aprovação | y |
| Casa GERADO sem exemplo executado | declarar em caixa Honestidade; mostrar só o que o kit descreve (`docs/generated/`) | não inventar artefato | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Saber onde cada coisa vive ⭐ MVP

**User Story**: As a engenheiro que já usa um agente de código, I want um critério simples para decidir onde cada informação do meu repositório vive so that o agente e o time leiam sempre a mesma versão e nada apodreça no lugar errado.

**Why P1**: é a tese do livro em um capítulo; os demais capítulos assumem este vocabulário.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado as quatro casas com definição, critério e exemplo real de cada uma  <!-- event-driven -->
2. WHEN o leitor consulta a tabela das casas THEN the chapter SHALL listar, para cada artefato citado, casa + quem lê + quando + arquivo real injetado de repositório em referência pinada  <!-- event-driven -->
3. The chapter SHALL conter a regra de decisão em uma frase citável e a sequência de decisão (fato → rules → skill → hook → subagente → MCP → plugin → vault → gerado)  <!-- ubiquitous -->
4. WHEN o capítulo cita o serviço real THEN the chapter SHALL usar apenas trechos de `assets/des/` (sanitizados) e a caixa `.caso-real` com classe, fonte e sanitização  <!-- event-driven -->
5. IF uma casa não tem exemplo executado nos repositórios THEN the chapter SHALL dizer isso em prosa, na seção da casa, em vez de inventar exemplo — sem caixa Honestidade neste capítulo: a confissão da política gerenciada (casa ORG) tem casa única no cap. 4, e a casa GERADO já é exercitada pelo laboratório (AD-053, 16/09/2026)  <!-- unwanted-behavior -->
6. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas com ≤ 4 colunas)  <!-- state-driven -->
7. WHEN `make check` roda THEN the chapter SHALL passar em inject, evidência, palavras proibidas, nomes, largura e links com exit 0  <!-- event-driven -->

**Independent Test**: um leitor pega três fatos do seu repositório (um comando de build, uma regra de negócio, uma decisão de arquitetura) e, com a tabela, diz casa + arquivo de cada um sem consultar mais nada.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF o mesmo fato parece caber em duas casas (regra de negócio de um serviço vs. regra transversal) THEN the chapter SHALL resolver com a pergunta "quem quebra se mudar?" e um exemplo de cada lado
- IF um artefato do serviço real ainda não foi sanitizado THEN the chapter SHALL falhar no `inject --check` (nunca ler o clone)
- WHEN a estimativa passa de 18 páginas THEN the chapter SHALL cortar a seção de menor evidência (registrar em `tasks.md`)

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| VIVE-01 | P1: quatro casas com exemplo real | Done | Verified |
| VIVE-02 | P1: tabela artefato → casa/quem/quando/arquivo | Done | Verified |
| VIVE-03 | P1: regra de decisão citável + sequência | Done | Verified |
| VIVE-04 | P1: serviço real só sanitizado, em caixa de caso | Done | Verified |
| VIVE-05 | P1: casa sem exemplo declarada em prosa, sem caixa (AD-053) | Done | Verified |
| VIVE-06 | P1: forma Kindle | Done | Verified |
| VIVE-07 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 7 total, 7 mapped to tasks, 0 unmapped — `book-reviewer` PASS na rodada 2
(`.specs/features/002-onde-cada-coisa-vive/validation.md`, 2026-08-29)

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=02` e `make all` exit 0; epubcheck 0 erros; ≤ 18 páginas em `make stats`.
- [ ] Zero identificadores do cliente no capítulo e nos trechos.
