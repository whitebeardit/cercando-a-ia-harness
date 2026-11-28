---
paths:
  - ".specs/**"
---

# Registros do tlc em .specs/

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- **Até o tlc 3.3.0** (plugin trocado para a 4.1.0 em 21/11/2026, AD-057): `validate_state.py` lia a palavra `FAIL` em
  **qualquer** lugar do `validation.md` como veredito e acusava `unfilled`; num registro histórico de rodada anterior
  escrevia-se o resultado por extenso ("reprovado, acima do limite"). Os `validation.md` já escritos ficam como estão.
- **Desde a 4.1.0** (22/11/2026): o `validate_state.py` não existe mais, e nenhum script do método lê o `validation.md`
  dos capítulos, que é o relatório do `book-reviewer` deste livro e não o `verification.md` do Verifier do tlc. O que
  continua valendo para capítulo é `validate_spec.py` da feature com exit 0 (definição de pronto no `AGENTS.md`). O
  veredito do `validation.md` passa a ser conferido por leitura; `FAIL` solto num registro histórico não trava mais
  nada, mas continue escrevendo por extenso, para quem lê não tomar a rodada antiga pelo veredito atual.
