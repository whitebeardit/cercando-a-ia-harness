#!/usr/bin/env python3
"""Compõe o texto da contracapa sobre a arte do verso, na tipografia do livro.

O texto vem de `assets/capa/contracapa.md` (seção "## Proposta"), não daqui: o arquivo é a fonte, e
mudar a contracapa é mudar aquele markdown e rodar isto de novo.

Regras que a peça tem de respeitar e que estão codificadas:
- 0,25 pol de zona segura em todas as bordas (exigência do KDP);
- a área do código de barras fica intocada — o KDP imprime o dele ali;
- corpo em Source Serif 4, que é a fonte do miolo. Não há face bold no repositório, então o destaque
  é feito com `stroke_width`, e não com uma segunda família que o livro não usa.

Uso: python3 tools/compor-contracapa.py
"""
import pathlib, re, sys
from PIL import Image, ImageDraw, ImageFont

DPI, TW, TH = 300, 2100, 3000
SEGURA = round(0.25 * DPI)
MARGEM_X = round(0.75 * DPI)               # respiro maior que a zona segura, por legibilidade
LARG = TW - 2 * MARGEM_X
BARRAS = (1423, 2432, 2072, 2945)          # x0,y0,x1,y1 da área reservada ao código de barras
CLARO, SUAVE, ACENTO = "#EDEEEE", "#A8B6C4", "#4FB0EA"


def blocos(md):
    """Parágrafos da seção '## Proposta', com o negrito do markdown marcado."""
    corpo = md.split("## Proposta", 1)[1].split("\n---", 1)[0]
    fora = []
    for p in [x.strip() for x in corpo.split("\n\n") if x.strip()]:
        p = re.sub(r"\s+", " ", p)
        destaque = p.startswith("**") and p.endswith("**")
        limpo = re.sub(r"\*\*(.+?)\*\*", r"\1", p).replace("*", "").replace("`", "")
        limpo = limpo.replace('"', "\u201d").replace("\u201d n", "\u201c n")  # aspas tipográficas
        fora.append((limpo, destaque))
    return fora


def quebra(d, txt, fonte, larg):
    linhas, atual = [], ""
    for w in txt.split():
        teste = f"{atual} {w}".strip()
        if d.textlength(teste, font=fonte) <= larg:
            atual = teste
        else:
            linhas.append(atual); atual = w
    if atual:
        linhas.append(atual)
    return linhas


def main():
    md = pathlib.Path("assets/capa/contracapa.md").read_text(encoding="utf-8")
    arte = Image.open("assets/capa/verso-impresso-2100x3000.png").convert("RGB")
    d = ImageDraw.Draw(arte)
    serif = lambda t: ImageFont.truetype("assets/fonts/SourceSerif4.ttf", t)
    corpo, forte, autor = serif(43), serif(49), serif(36)

    # véu em gradiente sob a coluna de texto: transparente em cima, onde a arte já é limpa, e
    # crescendo para baixo, onde os traços de circuito ficam densos e engolem o texto.
    blocos_ = blocos(md)
    y = 360
    alt_texto = 0
    for texto, destaque in blocos_:
        f = forte if destaque else corpo
        n = len(quebra(d, texto, f, LARG))
        if destaque and len(re.findall(r"\. ", texto)) == 1:
            n = len(quebra(d, texto.split(". ")[0] + ".", f, LARG)) + \
                len(quebra(d, texto.split(". ", 1)[1], f, LARG))
        alt_texto += n * round(f.size * 1.42) + round(f.size * 1.42 * 0.55)
    veu = Image.new("RGBA", arte.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(veu)
    topo, base = 300, 360 + alt_texto + 60
    for yy in range(topo, min(base, TH)):
        a = round(190 * max(0.0, (yy - topo) / max(1, base - topo)) ** 1.6)
        vd.line([(MARGEM_X - 60, yy), (MARGEM_X + LARG + 60, yy)], fill=(2, 8, 19, a))
    arte.paste(Image.alpha_composite(arte.convert("RGBA"), veu).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(arte)

    for texto, destaque in blocos_:
        f = forte if destaque else corpo
        alt = round((f.size) * 1.42)
        cor = CLARO if destaque else SUAVE
        # bloco de destaque com duas frases quebra na fronteira delas: evita a órfã de uma
        # palavra ("junto.") e dá duas linhas de peso parecido, que é como a frase é dita.
        if destaque and len(re.findall(r"\. ", texto)) == 1:
            a, b = texto.split(". ", 1)
            linhas = quebra(d, a + ".", f, LARG) + quebra(d, b, f, LARG)
        else:
            linhas = quebra(d, texto, f, LARG)
        for l in linhas:
            d.text((MARGEM_X, y), l, font=f, fill=cor, stroke_width=1 if destaque else 0,
                   stroke_fill=cor)
            y += alt
        y += round(alt * 0.55)

    # linha do autor, acima da área do código de barras
    bio = re.sub(r"\s+", " ", md.split("## A linha do autor", 1)[1].split("\n---", 1)[0])
    bio = re.sub(r"\*\*(.+?)\*\*", r"\1", bio).strip()
    # a bio ocupa a coluna à ESQUERDA do código de barras: assim pode descer até a zona segura de
    # baixo em vez de ter de caber acima da área reservada, que é o que apertava o texto todo.
    larg_bio = BARRAS[0] - MARGEM_X - 70
    linhas = quebra(d, bio, autor, larg_bio)
    alt = round(autor.size * 1.4)
    fim_util = TH - SEGURA - 30
    y0 = max(y + 120, fim_util - len(linhas) * alt)
    fim = y0 + len(linhas) * alt
    if fim > fim_util:
        sys.exit(f"compor-contracapa: a bio ({fim}) passa da zona segura de baixo ({fim_util})")
    if y0 < y + 90:
        sys.exit(f"compor-contracapa: a bio ({y0}) encosta no texto, que acaba em {y}")
    # painel escuro por trás: a arte tem traços densos aqui e o texto sumiria neles
    pad = 44
    caixa = (MARGEM_X - pad, y0 - pad - 34, MARGEM_X + larg_bio + pad, fim + pad - 8)
    veu = Image.new("RGBA", arte.size, (0, 0, 0, 0))
    ImageDraw.Draw(veu).rectangle(caixa, fill=(2, 8, 19, 214))
    arte.alpha_composite(veu) if arte.mode == "RGBA" else arte.paste(
        Image.alpha_composite(arte.convert("RGBA"), veu).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(arte)
    d.line([(MARGEM_X, y0 - 34), (MARGEM_X + 240, y0 - 34)], fill=ACENTO, width=3)
    for l in linhas:
        d.text((MARGEM_X, y0), l, font=autor, fill=SUAVE); y0 += alt
    arte.save("assets/capa/verso-composto-2100x3000.png", dpi=(DPI, DPI))
    print(f"compor-contracapa: texto até y={y}, bio até y={y0}, zona segura {SEGURA} px → "
          f"assets/capa/verso-composto-2100x3000.png")


if __name__ == "__main__":
    main()
