# Capítulo 04 — Hooks, permissões e rules: placa vs catraca Specification

> **Nota de 22/11/2026 (lote de voz; Bloco J, itens 86 a 88)**: o capítulo foi reescrito com relatos do autor e
> ficou em cerca de 18 páginas na estimativa do `make stats`. O autor aceitou o tamanho nessa data. Os critérios
> aprovados não foram reescritos.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Abre a Parte II (Garantias)

## Problem Statement

O `AGENTS.md` tem uma seção *Never*: "nunca edite `.env`", "nunca `git push --force`", "nunca aplique migration". O agente
lê — e, numa sessão longa, com um erro de build na frente e uma solução à mão, ignora. Não por malícia: porque texto é
placa, e placa só funciona para quem está prestando atenção. O capítulo separa o que é placa (contexto, rules) do que é
catraca (hook que bloqueia antes da ação, permissão que nem pergunta, configuração que o desenvolvedor não remove, PR que
vale sem agente) e mostra como transformar cada *Never* numa catraca — com o kit, com este livro e com os limites de
cada ferramenta ditos com fonte.

## Goals

- [ ] O leitor distingue placa de catraca e sabe em qual camada cada "nunca" do seu repositório precisa estar.
- [ ] O leitor escreve um hook que bloqueia (exit 2) e uma regra `deny`, e prova que funcionam com uma entrada de teste.
- [ ] O leitor sabe o que a sua ferramenta impede e o que não impede, com data (hook fail-open em timeout e erro; usuário que desabilita hooks; paridade entre ferramentas que muda — o Cursor passou a documentar `preToolUse` para escrita entre 30/08 e 07/09/2026) e o que fazer no lugar.

## Out of Scope

Explicitly excluded. Documented to prevent scope creep.

| Feature | Reason |
| ------- | ------ |
| Conteúdo do `AGENTS.md` | capítulo 03 |
| Regras de negócio com ID | capítulo 05 |
| Contratos e revisor de contrato | capítulo 06 |
| Plugin e marketplace | capítulo 13 |
| Sandbox e managed settings em detalhe | sem caso real; só o que a doc diz (classe B) |

---

## Assumptions & Open Questions

Every ambiguity is resolved or recorded here - nothing is left silently unclear.

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Afirmações sobre ferramentas | só com entrada verificada em `docs/referencias.md` (evidence-checker 2026-08-30; hooks do Claude Code, do Cursor e do Copilot reconferidos em 2026-09-07) e citação inline, com data no texto para o que muda | política classe B; L-023 | y |
| Catraca 4 em produção | **estado em 05/12/2026: existe no kit desde 04/12/2026 (fim desta linha); no serviço real a última leitura é a de 06/09/2026, sem proteção.** Histórico: não existia em repositório nosso nem no serviço real (leituras de 06 e 07/09/2026: serviço real sem proteção; kit público sem regra); desde 04/12/2026 quem conta isso é o relato do autor na §6 ("O repositório do kit está sem proteção de branch…", leitura de 22/11/2026), e a caixa Honestidade do fim da §8 ficou só com o limite da evidência (catraca 3 sem caso nosso, política gerenciada e sandbox pela documentação); o fundador leu a caixa no PDF e disse que ela "tira muito o brilho do livro", e o guia › critério da caixa já tratava como bastidor o que nós ainda não fizemos; em 04/12/2026 o fundador mandou ligar a proteção no kit ("Ligue a proteção. E resolva isso."): ruleset `main protegida` (id 28765087) ativo, lido pela API em 2026-12-04T16:36Z com `deletion`, `non_fast_forward`, `pull_request` e `required_status_checks` (kit, enrichment-lab, orders-sample), e o relato da §6 ganhou esse final; o serviço real segue sem leitura nova; o parágrafo "O PR" é condicional | L-022 | y |
| Hook do livro fail-closed | desde 07/09/2026 nega a escrita quando não consegue ler a entrada (JSON inválido, `file_path` ausente, python3 ausente) e normaliza caminho relativo; a caixa `livro-02` restringe a prova à captura e conta a mudança | revisão externa de 07/09 (GPT04-11), verificada no script | y |
| Paridade com o Cursor | o painel do kit (`kit--v0.5.1`) é da doc de agosto; o texto data a mudança (07/09: `preToolUse` cobre Write, `failClosed`) e anuncia a troca do fallback na próxima versão do kit | decisão do fundador: anotar agora, bump do kit depois | y |
| Caso 14 (wiki) | um caso de "fail-closed por construção" em infraestrutura de conhecimento, dito como tal; sem hosts, SHAs ou nomes de produto de terceiros além do que a política permite | sanitização | y |
| Caso 25 | uma frase, referência ao cap. 01 | não repetir | y |
| Demonstração | captura real do hook deste livro bloqueando (exit 2) — gerada por `make saidas` | evidência executável | y |

**Open questions:** none - all resolved or logged above (required before the spec is confirmed).

---

## User Stories

### P1: Transformar "nunca" em catraca ⭐ MVP

**User Story**: As a tech lead que já escreveu a seção Never do contexto canônico, I want saber quais dessas regras precisam de bloqueio mecânico, em que camada, e como provar que o bloqueio funciona so that o agente não consiga fazer o que não deve — mesmo quando "faz sentido" para ele naquela hora.

**Why P1**: sem catraca, todo o resto do método depende de atenção; e o capítulo 1 mostrou que atenção não é sensor.

**Acceptance Criteria** (each line is one EARS pattern):
1. WHEN o leitor termina o capítulo THEN the chapter SHALL ter apresentado a distinção placa × catraca e as camadas (rule por caminho, hook exit 2, permissão deny, configuração gerenciada, PR) com uma figura estática  <!-- event-driven -->
2. The chapter SHALL injetar os hooks reais do kit (`protect-paths.sh`, `guard-bash.sh`) e o `settings.json` do kit em referência pinada, e o `settings.json` deste livro por captura  <!-- ubiquitous -->
3. WHEN o capítulo afirma comportamento de ferramenta (eventos, exit 2, precedência, managed, bypass, Cursor) THEN the chapter SHALL citar `[Chave, ano]` verificada em `docs/referencias.md` — nada além do verificado  <!-- event-driven -->
4. The chapter SHALL mostrar uma captura real de bloqueio (JSON no stdin → exit 2 com mensagem) gerada por comando  <!-- ubiquitous -->
5. WHEN o capítulo narra os casos 14, 15 e 34 THEN the chapter SHALL seguir estritamente as linhas citadas, sem hosts, contas ou nomes de terceiros  <!-- event-driven -->
6. IF a ferramenta não oferece uma catraca, ou a oferece com falha aberta (hook fail-open em timeout/erro; hooks desabilitáveis pelo usuário; paridade que mudou de data) THEN the chapter SHALL dizer isso com fonte e data e indicar o fallback (fail-closed onde existir; desfazer + registrar; PR como gate)  <!-- unwanted-behavior -->
7. WHILE lido no Kindle the chapter SHALL não depender de mermaid nem de cor (figura estática com alt; tabelas ≤ 4 colunas)  <!-- state-driven -->
8. WHEN `make check` roda THEN the chapter SHALL passar em todos os gates com exit 0  <!-- event-driven -->

**Independent Test**: o leitor pega a seção Never do próprio `AGENTS.md`, classifica cada linha (placa / hook / deny / gerenciada / PR), escreve o hook para uma delas e o executa com uma entrada de teste — vê o exit 2 e a mensagem.

---

## Edge Cases

Edge cases are usually unwanted-behavior (IF/THEN) or boundary (WHEN) criteria:
- IF um hook depende de um script que o próprio agente pode editar THEN the chapter SHALL dizer que o hook do repositório é catraca contra descuido, não contra intenção — a intenção fica para a configuração gerenciada e o PR
- IF o modo de permissão ignora hooks THEN the chapter SHALL dizer isso com fonte, e o que fazer (não usar o modo; configuração gerenciada)
- WHEN a estimativa passa de 16 páginas THEN the chapter SHALL registrar o desvio (teto de 18 do guia) e a decisão do fundador — cortar o trecho do Cursor deixou de ser opção em 07/09/2026, porque a AC 6 exige a seção de ferramentas com data

---

## Requirement Traceability

Each requirement gets a unique ID for tracking across design, tasks, and validation.

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| CATR-01 | P1: placa × catraca e camadas, com figura | Done | Verified |
| CATR-02 | P1: hooks e settings reais injetados | Done | Verified |
| CATR-03 | P1: afirmações de ferramenta com fonte | Done | Verified |
| CATR-04 | P1: captura real do bloqueio | Done | Verified |
| CATR-05 | P1: casos 14/15/34 estritos | Done | Verified |
| CATR-06 | P1: o que a ferramenta não impede, com fallback | Done | Verified |
| CATR-07 | P1: forma Kindle | Done | Verified |
| CATR-08 | P1: gates verdes | Done | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

How we know the feature is successful:
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make chapter N=04` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF — **desvio aceito pelo fundador em 07/09/2026** (16,4 pp estimadas na aceitação; 16,8 depois das ressalvas da passada das fichas — abaixo do teto de 18 do guia; mesmo precedente dos caps. 02 e 03); ver `tasks.md` T4. · 14/09/2026 (bump para a `kit--v0.5.6`): 18 pp medidas no PDF (pp. 60–77), no teto do guia de estilo.
- [ ] Zero identificadores; toda afirmação de ferramenta com citação verificada; nenhum mecanismo afirmado sem fonte (L-004).
