#!/usr/bin/env python3
"""Estimativa de páginas por capítulo a partir do build/md (diretivas resolvidas): prosa + código + figuras."""
import re, sys
for f in sys.argv[1:]:
    t = open(f, encoding="utf-8").read()
    code = re.findall(r"```.*?```", t, flags=re.S); code_lines = sum(max(1, -(-len(l) // 92)) for c in code for l in c.split("\n")[1:-1])  # linhas embrulhadas a ~92 colunas (8,5 pt)
    prose = re.sub(r"```.*?```", "", t, flags=re.S); words = len(prose.split()); figs = len(re.findall(r"!\[", prose))
    pp = words / 330 + code_lines / 42 + figs / 3
    print(f"{f:<42} {words:5d} palavras · {code_lines:3d} linhas de código · {figs} fig ≈ {pp:4.1f} pp")
