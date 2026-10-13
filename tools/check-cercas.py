#!/usr/bin/env python3
"""Cerca de caixa (`::: {.classe}` / `:::`) tem de estar sozinha na linha.

Colada — `::: {.tech} texto` ou `texto :::` — o pandoc não reconhece a div: a caixa nunca nasce, a sintaxe crua sai
impressa e nenhum outro gate vê (o `check-forma` procura caixa mal renderizada, não caixa que não existe). Aconteceu em
09/09/2026, quando um reenrolamento de parágrafo juntou as cercas do cap. 12 e a sintaxe saiu nas pp. 176-177 do PDF.
Este gate roda no `make check`, antes do build.

Cerca também tem de fechar. Abertura sem fechamento não quebra nenhum outro gate: o pandoc engole o resto do arquivo
dentro da div, e o estrago só aparece no PDF. Em 21/09/2026 a epígrafe do cap. 00 estava aberta quatro vezes e fechada
uma — um reenrolamento de parágrafo de novo —, e o livro inteiro saiu em itálico, numa coluna de 2,8 polegadas, com
578 páginas no lugar de ~306. O `check-forma` viu 26 páginas ralas e não soube dizer por quê."""
import pathlib, re, sys
erros = 0
for f in sorted(pathlib.Path("book").glob("*.md")):
    pilha = []
    for n, l in enumerate(f.read_text(encoding="utf-8").split("\n"), start=1):
        s = l.strip()
        if s.startswith(":::") and s != ":::" and not re.match(r"^::: \{[^}]*\}$", s):
            print(f"{f.name}:{n}: cerca de abertura colada no texto: {s[:70]!r}"); erros += 1
        elif s.endswith(":::") and s != ":::" and not s.startswith(":::"):
            print(f"{f.name}:{n}: cerca de fechamento colada no texto: {s[-70:]!r}"); erros += 1
        elif re.match(r"^::: \{[^}]*\}$", s):
            pilha.append((n, s))
        elif s == ":::":
            if pilha: pilha.pop()
            else: print(f"{f.name}:{n}: cerca de fechamento sem abertura"); erros += 1
    for n, s in pilha:
        print(f"{f.name}:{n}: cerca aberta e nunca fechada: {s[:70]!r}"); erros += 1
print(f"check-cercas: {erros} erro(s)")
sys.exit(1 if erros else 0)
