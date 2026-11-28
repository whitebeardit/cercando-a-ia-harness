# Capítulo 03 — AGENTS.md: o que o agente não adivinha Specification

> **Nota de 22/11/2026 (lote de voz; Bloco J, itens 84 e 85)**: o capítulo foi reescrito com cinco relatos do autor e
> ficou em cerca de 18,6 páginas na estimativa do `make stats`. O autor aceitou o tamanho nessa data. Os critérios
> aprovados não foram reescritos.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Fecha a Parte I

## Problem Statement

Todo repositório tem documentação para pessoas: um README de onboarding, prosa sobre a arquitetura, uma wiki. O agente
lê tudo isso e continua adivinhando o comando de build, rodando a suíte inteira quando bastava um filtro, criando o
arquivo na pasta errada e chamando de pronto o que ainda não passou no gate — porque nada disso estava escrito de um
jeito que uma máquina sem memória consiga obedecer. O capítulo mostra o que vai no contexto canônico (`AGENTS.md`) e o
que não vai, com o arquivo de um serviço real, o do laboratório do kit e o deste próprio livro.

## Goals

- [ ] O leitor escreve o `AGENTS.md` do próprio repositório com as sete seções, cada uma respondendo uma pergunta que o agente não adivinha.
- [ ] O leitor sabe distinguir instrução (comando, custo, armadilha, endereço) de prosa, e sabe onde a prosa vai (cap. 02).
- [ ] O leitor adota a regra "o código real precede o documento" e um jeito de mantê-la (revisão independente, mesma mudança).

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Hooks, permissões, rules em detalhe | capítulo 04 |
| Regras de negócio com ID | capítulo 05 |
| Skills, sub-agentes e plugin | capítulo 13 |
| O `Agents.md` de padrões (383 linhas) linha a linha | apêndice E (perfil Node/TS) |
| Nomear o cliente ou o serviço | AD-004/AD-010 |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Nome do arquivo | `AGENTS.md` canônico; `CLAUDE.md` = `@AGENTS.md` + só-Claude; outras ferramentas apontam para ele | formato aberto lido por várias ferramentas (classe B, verificado) | y |
| Tamanho | "curto o bastante para caber inteiro no começo do contexto" — sem número mágico no corpo; o kit usa < 150 linhas como alvo próprio | não há fonte para um limite; `[Liu et al., 2024]` só sustenta "o importante no começo" | y |
| Serviço real com dois arquivos | `CLAUDE.md` (165 linhas, canônico de fato) e `Agents.md` (383, padrões + stubs) | mostrar como caso: o canônico é o curto; o longo é a casa dos padrões | y |
| Caso 13 | narrar só o que a nota do vault registra (revisão de consistência independente; alinhamento) | estrito à fonte | y |
| Memória do agente | "o que ele guarda não é do time": contexto novo por sessão, instrução persistente, auto memory local (Claude Code) e fonte versionada, distinguidos numa caixa técnica | doc oficial do Claude Code (auto memory, conferida em 06/09/2026): "não guarda nada" ficou falso; a tese fica mais forte — memória local não é do time | y |
| Teste de sessão limpa | critério = comando certo + saída verde + repositório sem mudança indevida, em branch descartável; silêncio não é aprovação | revisão externa de 06/09/2026 | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Escrever o contexto canônico que o agente obedece ⭐ MVP

**User Story**: As a engenheiro que já usa um agente de código, I want saber exatamente o que escrever no `AGENTS.md` e o que deixar de fora so that o agente builde, teste e siga o padrão do repositório sem perguntar — e sem que eu tenha que repetir tudo no prompt.

**Why P1**: é o artefato mais barato e mais lido de todo o método; os capítulos seguintes assumem que ele existe.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado as sete seções do contexto canônico, cada uma com a pergunta que responde e um exemplo real injetado (serviço real, kit ou este livro)  <!-- event-driven -->
2. The chapter SHALL distinguir instrução de prosa com um critério citável ("o que o agente não adivinha") e dizer para onde a prosa vai  <!-- ubiquitous -->
3. WHEN o capítulo cita o serviço real THEN the chapter SHALL usar apenas trechos de `assets/des/CLAUDE.md` e `assets/des/Agents.md` (sanitizados) em caixa `.caso-real` com classe, fonte e sanitização  <!-- event-driven -->
4. WHEN o capítulo afirma algo sobre uma ferramenta (nome de arquivo lido, hierarquia, import, rules) THEN the chapter SHALL citar `[Chave, ano]` de `docs/referencias.md` com produto e data  <!-- event-driven -->
5. WHEN o capítulo narra os casos 11 e 13 THEN the chapter SHALL seguir estritamente as linhas citadas da fonte  <!-- event-driven -->
6. The chapter SHALL citar, na caixa Honestidade da §7, duas medições de 2026 do efeito de um arquivo de contexto — `[Gloaguen et al., 2026]` (benchmark: sem ganho na taxa de sucesso, mais custo, instruções seguidas) e `[Lulla et al., 2026]` (124 PRs reais: menos tempo e tokens de saída, corretude fora do escopo) —, dizendo o que cada uma mede, que medem coisas diferentes, que nenhuma das duas mede o arquivo que o capítulo pede (curto, só o que o agente não adivinha) e que só a primeira mediu o mecanismo (adesão às instruções; em Lulla é hipótese dos autores), com números só de confiança alta e ≤ 4 citações na seção; sem afirmar ausência de medição nem que as duas são as únicas — a busca de 16/09 achou outras (arXiv 2605.10039, 2606.20512, 2607.27250), candidatas a rodada futura (AD-054, 16/09/2026; antes, AD-053)  <!-- ubiquitous -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em inject, evidência, palavras proibidas, nomes, largura, links, figuras e citações com exit 0  <!-- event-driven -->

**Independent Test**: o leitor escreve o `AGENTS.md` do próprio repositório com a checklist do capítulo, abre uma sessão limpa de agente e pede "builde e rode os testes desta feature": o agente roda o comando certo, com a saída verde, sem perguntar comando, filtro ou pasta e sem mudar o que não devia.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF um repositório tem README longo e útil para pessoas THEN the chapter SHALL orientar a não copiá-lo: o canônico aponta, não repete
- IF o repositório usa mais de uma ferramenta de agente THEN the chapter SHALL mostrar o padrão "um canônico + adaptadores finos" sem inventar suporte não verificado
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL cortar primeiro a seção de ferramentas (registrar em `tasks.md`)

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| AGMD-01 | P1: sete seções com pergunta e exemplo real | Done | Verified |
| AGMD-02 | P1: instrução × prosa com critério citável | Done | Verified |
| AGMD-03 | P1: serviço real só sanitizado | Done | Verified |
| AGMD-04 | P1: afirmações sobre ferramentas com fonte + data | Done | Verified |
| AGMD-05 | P1: casos 11 e 13 estritos à fonte | Done | Verified |
| AGMD-06 | P1: duas medições de 2026 na caixa Honestidade, com o que cada uma mede, o que nenhuma mede e qual mediu o mecanismo (AD-054) | Done | Verified |
| AGMD-07 | P1: forma Kindle | Done | Verified |
| AGMD-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=03` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas em `make stats` — **desvio aceito pelo fundador em 06/09/2026** (16,7 pp estimadas, abaixo do teto de 18 do guia; mesmo precedente do cap. 02); ver `tasks.md` T3.
- [ ] Zero identificadores; toda afirmação sobre ferramenta com citação verificada.
