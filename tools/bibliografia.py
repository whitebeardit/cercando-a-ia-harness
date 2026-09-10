#!/usr/bin/env python3
"""Gera docs/bibliografia.md a partir de docs/referencias.md — a lista impressa no apêndice H — e confere o apêndice.

Até a leitura de teste do apêndice H, o livro citava 48 fontes como [Chave, ano] e não imprimia a bibliografia em
lugar nenhum: a tabela vivia só no repositório. Este script tira dela as colunas que o leitor precisa (chave, citação
e confiança) e as escreve como lista, na ordem da tabela. Nada é digitado à mão: mudar uma referência é editar
docs/referencias.md e rodar isto. Depois confere que o apêndice H declara o mesmo total e a mesma contagem de
confiança que a tabela tem (AGENTS.md › Never: quantidade que não foi contada).

Uso: python3 tools/bibliografia.py   (roda no `make inject`, antes da injeção)
"""
import collections, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONF = re.compile(r"^(Alta|Média|Baixa)\b", re.I)

def confianca(cols):
    """A célula de confiança começa por Alta/Média/Baixa; uma linha da tabela tem um `|` a mais numa célula, então
    procura-se a célula em vez de fixar a coluna."""
    for c in cols[4:]:
        m = CONF.match(c)
        if m: return m.group(1).lower()
    return None

src = (ROOT / "docs/referencias.md").read_text(encoding="utf-8")
linhas = [l for l in src.split("\n") if l.startswith("| `[")]
if not linhas:
    sys.exit("bibliografia: nenhuma referência encontrada em docs/referencias.md")
fora = ["<!-- gerado por tools/bibliografia.py a partir de docs/referencias.md — não edite à mão -->", ""]
tally = collections.Counter()
for l in linhas:
    c = [x.strip() for x in l.strip("|").split("|")]
    chave = c[0].strip("`"); cit = re.sub(r"\s+", " ", c[1]); conf = confianca(c)
    if conf is None:
        sys.exit(f"bibliografia: {chave} sem célula de confiança reconhecível")
    tally[conf] += 1
    fora.append(f"**{chave}** — {cit} *({conf})*"); fora.append("")
(ROOT / "docs/bibliografia.md").write_text("\n".join(fora).rstrip() + "\n", encoding="utf-8")

h = (ROOT / "book/97-fontes.md").read_text(encoding="utf-8")
m = re.search(r"São \*\*(\d+)\*\*\s+referências.*?(\d+) altas?, (\d+) médias?, (\d+) baixas?", h, re.S)
if not m:
    sys.exit("bibliografia: não achei no apêndice H a frase 'São **N** referências … N altas, N médias, N baixas'")
dito = tuple(int(x) for x in m.groups()); medido = (len(linhas), tally["alta"], tally["média"], tally["baixa"])
if dito != medido:
    sys.exit(f"bibliografia: o apêndice H diz {dito} (total, altas, médias, baixas) mas a tabela tem {medido}")
print(f"bibliografia: {len(linhas)} referência(s) → docs/bibliografia.md · confiança {dict(tally)} · apêndice H confere")
