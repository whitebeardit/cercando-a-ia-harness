# Capítulo 14 — Governança por ondas e multi-repo Specification

> Emenda de 14/09/2026 (bump para a `kit--v0.5.7`/`v0.5.8`, kit #13 e #14): o `AGENTS.root.md` do kit passou a escrever
> as duas ordens (acrescentar e a inversa), a regra "sobe primeiro quem pode mudar sem quebrar quem ainda não mudou", o
> alcance da exceção do legado (tirar a verdade dele é outra mudança; a flag tem dono e data) e os dois portões
> (começar ≠ implantar); o `impact-analyzer` recebe o mapa transversal no pedido e pede `--add-dir` para os irmãos. O
> critério 1 (GOV-01) continua satisfeito, e o capítulo deixa de tratar o MCP do analisador como defeito aberto.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Segundo da Parte V — Escalar

## Problem Statement

O card cruza três serviços. A spec vai para qual repositório? Quem decide em que ordem eles se movem? E o que
impede isso de virar uma reunião semanal de alinhamento — que é a forma que a coordenação assume quando ninguém
escreveu a regra. (Emenda de 15/11/2026: a cena da reunião saiu do capítulo, porque o autor não a confirmou; no lugar entrou o relato dele sobre a mudança de contrato fora de ordem que quebrou produção.) O livro já prometeu a resposta duas vezes: o cap. 06 fechou dizendo "o contrato como código, no
repositório dono", e o cap. 08 pôs "quem é dono do contrato?" na Definition of Ready. Este capítulo cumpre a
promessa: mostra a ordem, o dono, o analisador que descobre os consumidores, e o critério que autoriza uma onda a
avançar — além do que acontece quando a regra existe num repositório e não nos outros.

## Goals

- [ ] O leitor decide a ordem entre serviços **antes** do primeiro PR, e sabe qual é a exceção.
- [ ] O leitor diz qual repositório é dono da spec, e o que os outros recebem no lugar dela.
- [ ] O leitor escreve um critério de passagem de onda que uma pessoa de fora consegue conferir.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| As quatro casas e a regra de decisão | cap. 02 — a tabela de Serviços do `AGENTS.root.md` já foi publicada lá |
| Hooks, permissões, precedência | cap. 04 |
| *Que* o contrato é código e onde ele mora | cap. 06 — este capítulo começa depois |
| Duas rotas de entrega, catálogo, pinar × rastrear | cap. 13 |
| As 7 fases, `fases-checklist.md`, champions, critério de saída por fase | cap. 15 — aqui "onda" é unidade de promoção, nunca fase do roteiro |
| Casos 30 e 31 | autorizados, mas são matéria dos caps. 04/05 e 06 |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Caso de carga | 37 (ondas de adoção, cliente A) | é o único genuinamente entre repositórios e times | y |
| Segunda voz | 28 (ondas de produção, produto C) | dá o critério mecânico; se a §5 estourar, encolhe primeiro | y |
| Casos 30 e 31 | fora, mesmo autorizados | autorização destrava o uso, não muda o capítulo a que o caso pertence | y |
| Caso 16 | não volta como caixa; no máximo remissão | publicado inteiro no cap. 06 | y |
| Segundo repositório do cliente | **descrito, não mostrado** | o sanitizador cobre um repositório só; declarado na Honestidade | y |
| Contagem de repositórios | **dez** versionam um `AGENTS.md`, três têm `.claude/`, **dois** têm o arquivo que configura o bloqueio versionado (recontagem de 10/09/2026, com worktree e URL de remoto normalizada; a de 31/08 dava oito/dois/um) | recontado no artefato com `git ls-files` e estável de `-maxdepth 4` até sem limite (L-007 e L-011); as contagens anteriores eram artefato do parâmetro de busca | y |
| Números | um novo em `numeros.md` em 15/11/2026 (carência de 90 dias, relato do autor, seção 5) | contagens operacionais próprias; nenhum valor comercial (regra de 31/08) | y |

**Open questions:** none - all resolved or logged above.

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | GOV-04 (o analisador recusa inventar consumidor: "não encontrei" é resposta) |
| Failure / partial-failure states | GOV-05 (onda bloqueada com lado e dono declarados, em vez de silêncio) |
| Idempotency / retry | N/A |
| Auth boundaries & rate limits | N/A |
| Concurrency / ordering | GOV-02 e GOV-03 (a ordem entre serviços; uma spec por vez, um repo dono) |
| Data lifecycle / expiry | GOV-06 (o critério canônico vive no repositório; o vault aponta, não duplica) |
| Observability | GOV-05 (matriz de estado por vertical; recertificação depois do go-live) |
| External-dependency failure | GOV-05 (a onda travada por tarefa do outro lado — declarada, com data) |
| State-transition integrity | GOV-05 (`hold → go` só com os cinco itens completos) |
| Personal data | GOV-08 (nenhum nome de pessoa; nenhum nome de cliente; contagens sem caminho) |

---

## User Stories

### P1: Decidir a ordem antes de abrir o primeiro PR ⭐ MVP

**User Story**: As a tech lead com um card que cruza três serviços, I want saber qual repositório é dono da decisão e em que ordem os outros se movem so that a mudança avance por evidência registrada em vez de por reunião de alinhamento.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL apresentar a ordem padrão entre serviços (contrato → produtor → consumidor → legado atrás de flag) **e a exceção** (o legado é a fonte de verdade do dado → vai primeiro), com figura e o artefato real que a declara  <!-- ubiquitous -->
2. The chapter SHALL mostrar que o contexto do diretório-pai **soma** ao do repositório em vez de substituí-lo, e que a regra por repositório continua no `AGENTS.md` dele  <!-- ubiquitous -->
3. WHEN o capítulo trata de um card que cruza serviços THEN the chapter SHALL dizer que a spec vive num repositório só — o dono do contrato — e que os outros recebem o link e a sua própria task, uma task por repositório, um PR por task  <!-- event-driven -->
4. WHEN o capítulo apresenta o analisador de impacto THEN the chapter SHALL mostrar a ordem das fontes que ele consulta (o mapa antes do código) e a guarda que recusa inventar consumidor  <!-- event-driven -->
5. The chapter SHALL narrar duas ondas de naturezas diferentes — adoção entre times (caso 37) e produção por vertical (caso 28) — e dizer explicitamente o que as separa  <!-- ubiquitous -->
6. IF uma regra vale para mais de um repositório THEN the chapter SHALL mostrar o caminho de promoção (decisão leve → ADR quando cruza serviços; lição → kit) e o caso real de uma regra que **ainda não subiu**  <!-- unwanted-behavior -->
7. The chapter SHALL declarar, com medição e não com adjetivo, que o template do diretório-pai não tinha instância em 10/09/2026 e ganhou uma em 15/11/2026 (kit e livro), ainda sem mudança que tenha passado por ela — provado pela **assinatura do conteúdo**, porque a instalação renomeia o arquivo — e que, dos quatorze repositórios que versionam um `AGENTS.md` (recontagem de 15/11/2026), só três versionam o arquivo que configura o bloqueio  <!-- ubiquitous -->
8. The chapter SHALL manter zero nomes de cliente, de produto e de pessoa, e nenhum valor comercial  <!-- ubiquitous -->
9. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0, ≤ 16 páginas, sem repetir trecho já publicado dos caps. 02, 06, 08 e 13  <!-- event-driven -->

**Independent Test**: o leitor pega um card que cruza dois serviços dele, escreve em uma linha qual repositório é
dono da spec e por quê, lista a ordem de implementação com a exceção considerada, e define o critério que autoriza a
segunda onda a começar — tudo antes de abrir o primeiro PR.

---

## Edge Cases

- IF o legado for a fonte de verdade do dado THEN a ordem inverte, e a inversão vai escrita ao lado, não subentendida
- IF o analisador não encontrar consumidores THEN "não encontrei" é resposta válida e vira lacuna para um humano preencher
- WHEN uma onda depender de tarefa de outro lado THEN o bloqueio é declarado com lado, responsável e data — não fica implícito no atraso

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| GOV-01 | P1: ordem entre serviços e a exceção, com figura e artefato | Verified | Verified |
| GOV-02 | P1: o contexto do pai soma ao do repositório | Verified | Verified |
| GOV-03 | P1: uma spec, um repo dono; uma task, um repo, um PR | Verified | Verified |
| GOV-04 | P1: o analisador de impacto e a guarda do "não encontrei" | Verified | Verified |
| GOV-05 | P1: duas ondas de naturezas diferentes, com o que as separa | Verified | Verified |
| GOV-06 | P1: promoção de regra, e a regra que ainda não subiu | Verified | Verified |
| GOV-07 | P1: a medição (template instanciado uma vez em 15/11/2026, sem uso; três com enforcement versionado) | Verified | Verified |
| GOV-08 | P1: zero nomes e zero valor comercial | Verified | Verified |
| GOV-09 | P1: gates verdes, forma e não-repetição | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 9 total, 9 mapped to tasks, 0 unmapped

---

## Success Criteria

- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar.
- [ ] `make chapter N=14` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas.
- [ ] Nenhuma diretiva repete faixa publicada; grep de nomes vazio; nenhuma linha nova em `numeros.md` além da de 15/11/2026 (90 dias, relato do autor).
