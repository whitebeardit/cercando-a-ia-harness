#!/usr/bin/env python3
"""Gate de citações: toda citação inline `[Chave, AAAA]` em book/*.md existe na primeira coluna da tabela de
docs/referencias.md, e cada chave aparece nela uma vez só. Aceita várias chaves num colchete separadas por `;`.
Ignora blocos de código e links markdown. A leitura (regex e parser da tabela) vive em `tools/citacoes.py`."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from citacoes import PARTIDA, chaves_da_tabela, citacoes

ROOT = pathlib.Path(__file__).resolve().parents[1]
chaves, errors = chaves_da_tabela((ROOT / "docs/referencias.md").read_text(encoding="utf-8"))
known, total = set(chaves), 0
for md in sorted((ROOT / "book").glob("*.md")):
    texto = md.read_text(encoding="utf-8")
    for m in PARTIDA.finditer(texto):
        ln = texto[:m.start()].count("\n") + 1
        errors.append(f"{md.name}:{ln}: citação partida entre linhas: {m.group(0)!r} — junte numa linha só")
    for key in citacoes(texto):
        total += 1
        if key not in known: errors.append(f"{md.name}: citação [{key}] não está em docs/referencias.md")
for e in errors: print(f"check-citations: ERRO — {e}")
print(f"check-citations: {len(errors)} erro(s), {total} citação(ões), {len(known)} chave(s) na tabela")
sys.exit(1 if errors else 0)
