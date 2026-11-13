---
paths:
  - ".specs/**"
---

# Registros do tlc em .specs/

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- `validate_state.py` do tlc lê a palavra `FAIL` em **qualquer** lugar do `validation.md` como veredito e acusa `unfilled`:
  num registro histórico de rodada anterior, escreva o resultado por extenso ("reprovado, acima do limite").
