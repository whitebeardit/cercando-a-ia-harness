# Livro "Cercando a IA" (produto) Specification

## Problem Statement

Engenheiros estudam spec-driven e instalam skills prontas, mas não sabem organizar repositórios e projetos, onde cada
informação deve viver em cada arquivo, nem quando e como escalar o que aprenderam. O livro precisa ensinar isso na prática,
com casos reais validados em clientes, e ser publicável na Amazon (Kindle e impresso) sem perder as garantias que ele mesmo
prega — evidência, sanitização, revisor independente.

## Goals

- [ ] Todo capítulo tem tese, caso real com fonte, artefato injetado de repositório pinado e "o leitor consegue…".
- [ ] EPUB passa no epubcheck com 0 erros; PDF de impressão tem todas as fontes embutidas e trim 7 × 10 in.
- [ ] Nenhum nome de cliente/pessoa/identificador fora de `docs/autorizacoes/`; nenhum número sem aprovação.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Tradução para inglês | 2ª edição, depois do lançamento em pt-BR |
| Capítulos por stack além dos apêndices Node/TS e .NET | eixo é o processo (AD-009) |
| Plugin para Cursor detalhado no livro | apêndice na 2ª edição; kit já documenta paridade |
| Site com busca/versionamento | HTML estático basta na 1ª edição |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Formato para a Amazon | EPUB 3 (Kindle) + PDF 7×10 in (paperback), ambos do mesmo Markdown | help do KDP verificado em 2026-08-29 | y |
| Bio do autor | só depois de entrevista transcrita e aprovada | nada registrado no vault; nada inventado | y |
| Autorização do serviço real | acordo verbal registrado; formalizar antes da revisão externa (M6) | decisão do autor | y |
| Tamanho | 230–280 páginas; ≤ 18 por capítulo | leitura em uma semana; custo de impressão | n |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Ler um capítulo e aplicar no meu repositório hoje ⭐ MVP

**User Story**: As a engenheiro que já usa um agente de código, I want ler um capítulo e sair sabendo em que arquivo cada coisa vive e como impor isso so that meu repositório fique cercado para a IA sem eu inventar regra.

**Why P1**: é o gap que motiva o livro.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN um capítulo é marcado `approved` THEN the book SHALL ter `validation.md` com PASS de um `book-reviewer` cujo nome difere do `author` do front matter  <!-- event-driven -->
2. WHEN o texto cita código ou saída THEN the book SHALL tê-lo injetado por diretiva de repositório em referência pinada, nunca digitado  <!-- event-driven -->
3. IF um caso real contém nome de cliente, pessoa, conta, host ou ARN THEN the book SHALL falhar no `make check` e no hook antes do commit  <!-- unwanted-behavior -->
4. IF um caso real contém número (US$, R$, %) sem `aprovado=` THEN the book SHALL falhar no `check-evidence`  <!-- unwanted-behavior -->
5. The book SHALL ter em cada capítulo pelo menos uma caixa `.caso-real` com classe, fonte e sanitização registradas  <!-- ubiquitous -->
6. WHILE o texto é lido no Kindle the book SHALL não depender de mermaid, cor ou tabelas com mais de 4 colunas  <!-- state-driven -->
7. WHEN `make all` roda THEN the book SHALL produzir EPUB (epubcheck 0 erros), PDF 7 × 10 in com fontes embutidas, HTML e DOCX  <!-- event-driven -->

**Independent Test**: rodar `make check all validate` num capítulo aprovado e abrir o EPUB num Kindle via Send to Kindle.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF um artefato do serviço real não foi sanitizado (`assets/des/` ausente) THEN the book SHALL falhar no `inject --check` em vez de ler o clone
- IF um capítulo passa de 18 páginas estimadas THEN the book SHALL registrar isso em `make stats` e exigir decisão do autor (dividir ou cortar)
- WHEN a referência do kit muda THEN the book SHALL exigir re-revisão dos capítulos que injetam do kit

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| LIVRO-01 | P1: revisor independente | Design | Pending |
| LIVRO-02 | P1: código injetado de ref pinada | Design | Pending |
| LIVRO-03 | P1: identificadores bloqueados | Design | Pending |
| LIVRO-04 | P1: números só aprovados | Design | Pending |
| LIVRO-05 | P1: caso real por capítulo | Design | Pending |
| LIVRO-06 | P1: forma Kindle | Design | Pending |
| LIVRO-07 | P1: build completo e validado | Design | Pending |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 7 total, 0 mapped to tasks, 7 unmapped ⚠️

---

## Success Criteria

How we know the feature is successful:
- [ ] Capítulo piloto (02) aprovado com `validation.md` PASS e EPUB lido num Kindle.
- [ ] `make check all validate` verde no CI.
- [ ] Zero identificadores de cliente no repositório fora de `docs/autorizacoes/`.
