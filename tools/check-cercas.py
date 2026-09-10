#!/usr/bin/env python3
"""Cerca de caixa (`::: {.classe}` / `:::`) tem de estar sozinha na linha.

Colada — `::: {.tech} texto` ou `texto :::` — o pandoc não reconhece a div: a caixa nunca nasce, a sintaxe crua sai
impressa e nenhum outro gate vê (o `check-forma` procura caixa mal renderizada, não caixa que não existe). Aconteceu em
09/09/2026, quando um reenrolamento de parágrafo juntou as cercas do cap. 12 e a sintaxe saiu nas pp. 176-177 do PDF.
Este gate roda no `make check`, antes do build."""
import pathlib, re, sys
erros = 0
for f in sorted(pathlib.Path("book").glob("*.md")):
    for n, l in enumerate(f.read_text(encoding="utf-8").split("\n"), start=1):
        s = l.strip()
        if s.startswith(":::") and s != ":::" and not re.match(r"^::: \{[^}]*\}$", s):
            print(f"{f.name}:{n}: cerca de abertura colada no texto: {s[:70]!r}"); erros += 1
        elif s.endswith(":::") and s != ":::" and not s.startswith(":::"):
            print(f"{f.name}:{n}: cerca de fechamento colada no texto: {s[-70:]!r}"); erros += 1
print(f"check-cercas: {erros} erro(s)")
sys.exit(1 if erros else 0)
