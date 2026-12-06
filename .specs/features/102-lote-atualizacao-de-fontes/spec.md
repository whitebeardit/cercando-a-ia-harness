# Lote de atualização de fontes Specification

**Intake**: `.specs/plans/2026-12-04-lote-atualizacao-de-fontes.md` (lista aprovada) · **Tamanho**: Medium · Revisão de capítulos existentes

## Problem Statement

A conferência de 03/12/2026 comparou 16 capítulos com fontes primárias e achou 37 pontos em que o texto envelheceu
ou afirma mais do que a fonte. A releitura em texto bruto, de 04/12/2026, confirmou 29. O fundador aprovou a lista
inteira em 04/12/2026 ("Siga com tudo, inclusive o exemplo inventado, que aconteceu realmente. Todas essas
recomendações", `docs/autorizacoes/entrevista-voz.md`, item 101). Este lote aplica os pontos de texto, sem mexer em
relato dele, em caixa de caso real, em painel ou em figura.

## Goals

- [ ] Cada ponto aprovado da lista está no capítulo, com a fonte relida em texto bruto e ficha em `docs/referencias.md`.
- [ ] Nenhum fato novo além do que a lista traz; nenhuma frase verbatim do fundador alterada.
- [ ] O livro continua passando em todos os gates, e os capítulos tocados continuam em `docs/voz-revisados.txt`.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| A12 (documentação do Cursor) e C4 (campo `autoUpdate`) | dependem de tag nova do kit; entram no bump (ordem Kit → Livro) |
| B6 (trocar a medição de revisor de máquina) | pede leitura de PDF; o fundador não pediu |
| Os 6 achados que caíram na releitura | o livro já dizia, ou o método instalado desmentiu o achado |
| Versão enxuta | deriva destes capítulos depois do lote; branch `versao-enxuta` |
| Painéis, capturas, figuras e caixas de caso real | nenhum ponto da lista os toca |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Lista de pontos | os 27 de texto da lista aprovada | fala do fundador de 04/12/2026 | y |
| Relato do cap. 14 (C11) | entra a frase com o que ele confirmou, e uma frase de ligação do editor | "que aconteceu realmente", item 101 | y |
| Nome do produto no A12 | "Cursor" | recomendação seguida por ele | y |
| A2, frase proposta | corrigida na escrita: o arquivo do desenvolvedor rendeu 2,4 % sem significância | o texto integral da v3 desmentiu a proposta da lista; número já estava na ficha | y |
| C2, classificação | "analogia" | a régua do cap. 16 reserva "indireta" para medição, e a fonte é relato de caso | y |
| A10, terceira frase | ficou sem a ressalva "forma da curva e não o número" proposta na lista; as duas primeiras frases ganharam a data | o detector de voz apontou a ressalva simétrica nas três frases, e o cap. 01 já a dá onde a conta é feita | y |
| B3, frase proposta | corrigida na revisão: o passo 5 cita o aviso da doc e diz que o gate do método só passa com um commit em cada achado; o checklist voltou ao texto da `main` | o `validate_verification.py` do tlc que o kit adota reprova achado sem commit em `Closed`, e a frase da lista ("não procede, com o motivo escrito") deixava o leitor com o gate vermelho | y |
| A7, lugar e alcance | o fato foi para o parágrafo do sandbox e o passo 4 remete a ele; a frase traz as duas metades da doc (sandbox ligado e nova tentativa desligada) | detector de voz (lugar) e revisor, rodada 2 (a doc pede as duas coisas) | y |
| Três trechos em primeira pessoa (caps. 03, 04, 15) | entram no lote, texto do editor confirmado pelo autor | item 102 de `docs/autorizacoes/entrevista-voz.md`; depois só cortes | y |
| Revisão | um `detector-de-voz` e um `book-reviewer` sobre o diff do lote, e não um por capítulo | são frases pontuais em 13 capítulos e no apêndice H | y |

**Open questions:** none - all resolved or logged above.

---

## User Stories

### P1: O livro diz o que as fontes dizem em dezembro de 2026 ⭐ MVP

**User Story**: As a leitor que vai aplicar o método, I want que cada afirmação sobre ferramenta e sobre pesquisa esteja de acordo com a fonte na data de fechamento, so that eu não configure o meu cerco por uma página que já mudou.

**Why P1**: o livro fecha edição, e `.claude/rules/evidencia.md` manda procurar o que cada fonte publicou depois da data citada.

**Acceptance Criteria** (each line is one EARS pattern):
1. The lot SHALL aplicar no texto os pontos A1, A2, A3, A4, A5, A6, A7, A8, A10, A11, A13, A14, A15, B1, B2, B3, B5, B7, B9, C1, C2, C3, C5, C7, C8, C9 e C11 da lista aprovada  <!-- ubiquitous -->
2. IF uma frase nova cita fonte THEN the lot SHALL ter a chave em `docs/referencias.md` com a frase lida em texto bruto e a data  <!-- unwanted-behavior -->
3. The lot SHALL deixar intactas as frases verbatim do fundador, as caixas de caso real, os painéis e as figuras  <!-- ubiquitous -->
4. WHEN `python3 tools/check-voz.py --invariantes main` compara cada capítulo THEN toda diferença de número ou de citação SHALL corresponder a um ponto da lista  <!-- event-driven -->
5. WHEN `make check`, `make all` e `make validate` rodam THEN the lot SHALL passar com zero erro e epubcheck sem erro  <!-- event-driven -->
6. The lot SHALL atualizar no apêndice H as contagens de fichas que a tabela passa a ter  <!-- ubiquitous -->
7. The lot SHALL registrar a ficha `[tlc-spec-driven, 2026]` com a nota de que a página pública ainda mostra a versão 3 (ponto B10)  <!-- ubiquitous -->

**Independent Test**: um revisor em contexto limpo lê o diff contra a `main`, abre a ficha de cada chave nova e diz se
cada frase nova está sustentada pela frase citada na ficha, sem afirmar mais do que ela.

---

## Edge Cases

- IF a releitura da fonte desmente a frase proposta na lista THEN vale a fonte, e a mudança fica registrada nas premissas acima
- IF uma frase nova fizer um capítulo falhar no gate de voz THEN a frase se reescreve; o capítulo não sai de `docs/voz-revisados.txt`
- WHEN a frase entra num trecho de relato do fundador THEN ela vem depois da frase dele, nunca dentro

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| LAF-01 | P1: os 27 pontos de texto aplicados | Execute | Implementing |
| LAF-02 | P1: chave com frase lida e data | Execute | Implementing |
| LAF-03 | P1: verbatim, caixas, painéis e figuras intactos | Execute | Implementing |
| LAF-04 | P1: invariantes contra a main | Execute | Implementing |
| LAF-05 | P1: gates e epubcheck | Execute | Implementing |
| LAF-06 | P1: contagens do apêndice H | Execute | Implementing |
| LAF-07 | P1: ficha do método com a nota da versão | Execute | Implementing |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 7 total, 7 mapped to tasks (tarefas implícitas, Medium), 0 unmapped

---

## Success Criteria

- [ ] `leitor-teste-voz.md` do `detector-de-voz` sobre as frases novas, com as correções aplicadas.
- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make check`, `make all` e `make validate` com exit 0.
- [ ] Leitura do fundador sobre o diff antes do PR.
