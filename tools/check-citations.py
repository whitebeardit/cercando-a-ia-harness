#!/usr/bin/env python3
"""Gate de citações: toda citação inline `[Chave, AAAA]` em book/*.md existe em docs/referencias.md.
Aceita várias chaves num colchete separadas por `;`. Ignora blocos de código e links markdown."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
refs = (ROOT / "docs/referencias.md").read_text(encoding="utf-8")
known = set(re.findall(r"`\[([^\]`]+)\]`", refs))
# A chave pode começar por minúscula: `[tlc-spec-driven, 2026]`, `[ts-jest, 2026]`, `[dotnet test, 2026]`. Até 13/09/2026
# a regex exigia maiúscula, e onze citações do livro nunca foram conferidas contra a tabela — o gate dizia 0 erro
# sobre o que não lia (achado na revisão do apêndice F, quando a contagem não subiu com as fichas novas).
CIT = re.compile(r"(?<!\]\()\[([A-Za-z][^\[\]\n]*?,\s*\d{4}[a-z]?(?:;\s*[A-Za-z][^\[\]\n]*?,\s*\d{4}[a-z]?)*)\](?!\()")
errors, total = [], 0
# Citação partida entre linhas passa despercebida aqui e reprova só depois do inject, com mensagem confusa:
# `[W3C Trace Context,\n2021]`. Aconteceu em 09/09/2026, quando um reenrolamento de parágrafo quebrou a linha.
PARTIDA = re.compile(r"\[[A-Za-z][^\[\]]{0,80}?\n[^\[\]]{0,80}?\d{4}[a-z]?\]")
for md in sorted((ROOT / "book").glob("*.md")):
    for m in PARTIDA.finditer(md.read_text(encoding="utf-8")):
        ln = md.read_text(encoding="utf-8")[:m.start()].count("\n") + 1
        errors.append(f"{md.name}:{ln}: citação partida entre linhas: {m.group(0)!r} — junte numa linha só")
    text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8"), flags=re.S)
    for m in CIT.finditer(text):
        for key in [k.strip() for k in m.group(1).split(";")]:
            total += 1
            if key not in known: errors.append(f"{md.name}: citação [{key}] não está em docs/referencias.md")
for e in errors: print(f"check-citations: ERRO — {e}")
print(f"check-citations: {len(errors)} erro(s), {total} citação(ões), {len(known)} chave(s) conhecidas")
sys.exit(1 if errors else 0)
