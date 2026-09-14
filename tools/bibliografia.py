#!/usr/bin/env python3
"""Gera docs/bibliografia.md a partir de docs/referencias.md — a lista impressa no apêndice H — e confere o apêndice.

Até a leitura de teste do apêndice H, o livro citava 48 fontes como [Chave, ano] e não imprimia a bibliografia em
lugar nenhum: a tabela vivia só no repositório. Este script tira dela as colunas que o leitor precisa (chave, citação
e confiança) e as escreve como lista, na ordem da tabela. Nada é digitado à mão: mudar uma referência é editar
docs/referencias.md e rodar isto. Depois confere que o apêndice H declara as mesmas contagens que a tabela tem
(AGENTS.md › Never: quantidade que não foi contada).

Desde 13/09/2026 (revisão externa do apêndice H, decisão D-H2), a lista traz só as fichas que o texto cita. Cinco
fichas nunca citadas entravam no total impresso como se sustentassem o texto; agora cada ficha não citada tem de estar
marcada "leitura de apoio" na coluna Caps., e uma ficha marcada não pode ser citada — as duas coisas reprovam. Na
mesma data, a confiança composta ("alta (…) · média (…)") deixou de virar selo único: a lista mostra todos os níveis,
e a contagem usa o primeiro. E as colunas passaram a ser lidas por posição, com a barra escapada respeitada
(`citacoes.celulas`): a divisão ingênua em `|` cortava cinco citações no PDF.

Uso: python3 tools/bibliografia.py   (roda no `make inject`, antes da injeção)
"""
import collections, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from citacoes import celulas, chaves_da_tabela, citadas, linhas_da_tabela

ROOT = pathlib.Path(__file__).resolve().parent.parent
NIVEL = re.compile(r"^(alta|média-alta|média-baixa|média|baixa)\b(?:\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\))?", re.I)
APOIO = "leitura de apoio"


def confianca(celula):
    """Devolve (nível que conta, rótulo impresso) da célula de confiança (sexta coluna). Célula composta separa as
    partes com ` · `, cada uma com o seu nível e o que ele cobre entre parênteses."""
    if not NIVEL.match(celula):
        return None, None
    partes = [m for m in (NIVEL.match(p.strip()) for p in celula.split(" · ")) if m]
    conta = partes[0].group(1).lower().split("-")[0]
    if len(partes) == 1:
        return conta, partes[0].group(1).lower()
    return conta, " · ".join(f"{m.group(1).lower()}: {m.group(2)}" if m.group(2) else m.group(1).lower() for m in partes)


def numero(s):
    return 0 if s == "nenhuma" else int(s)


src = (ROOT / "docs/referencias.md").read_text(encoding="utf-8")
linhas = linhas_da_tabela(src)
chaves, erros = chaves_da_tabela(src)
if not linhas:
    sys.exit("bibliografia: nenhuma referência encontrada em docs/referencias.md")
no_texto = citadas(ROOT)
fora = ["<!-- gerado por tools/bibliografia.py a partir de docs/referencias.md — não edite à mão -->", ""]
tally, apoio = collections.Counter(), 0
for l in linhas:
    c = celulas(l)
    if len(c) != 7:
        continue  # o erro já veio de chaves_da_tabela
    chave = c[0].strip("`"); cit = re.sub(r"\s+", " ", c[1]).replace("\\|", "|"); conta, rotulo = confianca(c[5])
    if conta is None:
        erros.append(f"{chave} sem célula de confiança reconhecível")
        continue
    marcada = APOIO in c[-1].lower()
    citada = chave.strip("[]") in no_texto
    if citada and marcada:
        erros.append(f"{chave} é citada no texto mas está marcada '{APOIO}' na coluna Caps.")
    if not citada and not marcada:
        erros.append(f"{chave} não é citada no texto: cite-a ou marque '{APOIO}' na coluna Caps.")
    if not citada:
        apoio += 1
        continue
    tally[conta] += 1
    fora.append(f"**{chave}** — {cit} *({rotulo})*"); fora.append("")
if erros:
    sys.exit("bibliografia: " + "\nbibliografia: ".join(erros))
(ROOT / "docs/bibliografia.md").write_text("\n".join(fora).rstrip() + "\n", encoding="utf-8")

h = (ROOT / "book/97-fontes.md").read_text(encoding="utf-8")
# \s+ entre as palavras: o parágrafo é reenrolado a 120 colunas e a quebra de linha cai onde cair (a primeira versão, com
# espaço literal, não achou a frase no arquivo real porque "7 de" e "média" ficaram em linhas diferentes).
m = re.search(r"São\s+\*\*(\d+)\*\*\s+referências\s+citadas[^:]*:\s*(\d+|nenhuma)\s+de\s+confiança\s+alta,\s+(\d+|nenhuma)\s+"
              r"de\s+média\s+e\s+(\d+|nenhuma)\s+de\s+baixa", h)
a = re.search(r"mais\s+\*\*(\d+)\*\*\s+fichas?\s+de\s+leitura\s+de\s+apoio", h)
if not m or not a:
    sys.exit("bibliografia: não achei no apêndice H as frases 'São **N** referências citadas …: N de confiança alta, N de "
             "média e N de baixa' e 'mais **N** fichas de leitura de apoio'")
dito = tuple(numero(x) for x in m.groups()) + (int(a.group(1)),)
medido = (sum(tally.values()), tally["alta"], tally["média"], tally["baixa"], apoio)
if dito != medido:
    sys.exit(f"bibliografia: o apêndice H diz {dito} (citadas, altas, médias, baixas, apoio) mas a tabela tem {medido}")
print(f"bibliografia: {sum(tally.values())} citada(s) → docs/bibliografia.md · confiança {dict(tally)} · "
      f"{apoio} de leitura de apoio fora da lista · apêndice H confere")
