#!/usr/bin/env python3
"""Front matter de capítulo: bloco YAML fechado, um campo por linha, campos obrigatórios.

Nasceu de um defeito real (09/09/2026): um reenrolamento de parágrafos juntou as linhas do front matter dos caps. 09
e 10 num parágrafo só. O `inject.py` só reconhece `---\\n…\\n---\\n` no começo do arquivo, então o bloco deixou de ser
metadado e virou **texto impresso** — saiu no PDF e no EPUB. Nenhum gate viu: `make check` e `check-forma` deram 0, e
o capítulo 09 foi commitado assim. Este script fecha a porta."""
import pathlib, re, sys
OBRIGATORIOS = ["title", "part", "number", "slug", "status", "author", "reviewer", "kit_ref", "spec"]
errs = 0
for f in sys.argv[1:]:
    p = pathlib.Path(f); linhas = p.read_text(encoding="utf-8").split("\n")
    if linhas[0].strip() != "---":
        print(f"{f}:1: front matter não abre com `---` sozinho na linha (achei: {linhas[0][:60]!r})"); errs += 1; continue
    try:
        fim = linhas.index("---", 1)
    except ValueError:
        print(f"{f}:1: front matter não fecha com `---` numa linha só"); errs += 1; continue
    campos = {}
    for i, ln in enumerate(linhas[1:fim], start=2):
        if not ln.strip():
            print(f"{f}:{i}: linha vazia dentro do front matter"); errs += 1; continue
        m = re.match(r"^([a-z_]+):\s*(.*)$", ln)
        if not m:
            print(f"{f}:{i}: linha do front matter não é `chave: valor` (colapsada?): {ln[:70]!r}"); errs += 1; continue
        campos[m.group(1)] = m.group(2)
    for k in OBRIGATORIOS:
        if k not in campos:
            print(f"{f}:1: front matter sem `{k}:`"); errs += 1
    if len(linhas) > fim + 1 and linhas[fim + 1].strip():
        print(f"{f}:{fim+2}: falta linha em branco depois do front matter"); errs += 1
print(f"check-front-matter: {errs} erro(s), {len(sys.argv)-1} capítulo(s)")
sys.exit(1 if errs else 0)
