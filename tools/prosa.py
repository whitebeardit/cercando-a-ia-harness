#!/usr/bin/env python3
"""prosa.py — extração de prosa compartilhada pelos gates de voz (AD-055, 19/09/2026).

Saiu de `check-apendice.py` sem mudar uma linha de comportamento, para `check-voz.py` medir os capítulos com a
mesma régua dos apêndices. Mede só a prosa: fora front matter, títulos, tabelas, painéis (`<!-- … -->`), blocos de
código, figuras e as cercas `:::` (o texto das caixas conta). O repositório quebra a prosa a ~120 colunas, então
quem mede tem de juntar o parágrafo antes — varrer linha a linha já foi bug em `check-remissoes` e `check-glossario`.
"""
import re

RE_CITACAO = re.compile(r"\[[^\]\n]+?,\s*\d{4}[a-z]?\]")
RE_CODE = re.compile(r"`[^`\n]*`")
ABREV = ["cap.", "caps.", "pp.", "p.", "ex.", "etc.", "sem.", "vs.", "séc."]


def paragrafos(texto):
    """Devolve [(linha_inicial, texto_do_parágrafo)] só com prosa."""
    t = re.sub(r"\A---.*?\n---\s*\n", "", texto, flags=re.S)
    off = texto.count("\n") - t.count("\n")
    # painéis multilinha viram linhas vazias, preservando a contagem
    t = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), t, flags=re.S)
    out, atual, ini, em_codigo = [], [], None, False
    for i, ln in enumerate(t.split("\n"), start=off + 1):
        s = ln.strip()
        if s.startswith("```"):
            em_codigo = not em_codigo
            s = ""
        if em_codigo:
            s = ""
        if s.startswith(("|", ":::", "#", "![")):
            s = ""
        nova_unidade = bool(re.match(r"(\d+\.\s|- |\* )", s))
        if not s or nova_unidade:
            if atual:
                out.append((ini, " ".join(atual)))
            atual, ini = ([s] if s else []), (i if s else None)
            continue
        if not atual:
            ini = i
        atual.append(s)
    if atual:
        out.append((ini, " ".join(atual)))
    return out


def frases(p, corta_dois_pontos=True, min_palavras=3):
    """Frases de um parágrafo. A régua dos apêndices corta também em `:` e descarta fragmento de até duas
    palavras (AD-042); a de voz não corta em `:` e guarda o fragmento — "Funcionou." é um fecho a medir."""
    p = RE_CITACAO.sub("", p)
    p = RE_CODE.sub("X", p)
    for a in ABREV:
        p = p.replace(a + " ", a.replace(".", "\x00") + " ")
    # a régua de voz também corta quando o ponto vem antes de `)`, aspas ou `**` de fecho: sem isso
    # "…quando ela existe.) A descrição…" e "…vale zero.** As quatro…" viram uma frase só, e longa
    corte_voz = r"(?<=[.!?])\s+|(?<=[.!?][)\"”])\s+|(?<=[.!?]\*\*)\s+"
    partes = re.split(r"(?<=[.!?:])\s+" if corta_dois_pontos else corte_voz, p)
    return [s.replace("\x00", ".") for s in partes if len(re.findall(r"\w+", s)) >= min_palavras]
