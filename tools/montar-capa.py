#!/usr/bin/env python3
"""Monta a capa impressa do KDP: verso + lombada + frente, com sangria.

Nada aqui é feito à mão. A lombada sai da contagem de páginas do PDF construído — se o miolo mudar,
a peça muda junto e não há número velho para esquecer de atualizar.

Duas correções que a primeira montagem à mão precisou e que ficam registradas no código:
- a arte da frente é **recuada**, não cortada. A arte original tem 1,3 % de margem no topo, que a
  0,25 pol de zona segura do KDP não aceita; cortar para a razão 7:10 comia o título.
- a lombada é um **gradiente** entre o tom de fundo do verso e o da frente. As três peças têm fundos
  levemente diferentes, e a emenda aparecia como um degrau vertical.

Uso: python3 tools/montar-capa.py [--pdf build/cercando-a-ia-print.pdf]
"""
import argparse, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

TRIM_W_IN, TRIM_H_IN, DPI = 7.0, 10.0, 300
SANGRIA_IN, SEGURA_IN = 0.125, 0.25
POR_PAGINA_IN = 0.002252          # papel branco, tinta preta — tabela do KDP
TW, TH = int(TRIM_W_IN * DPI), int(TRIM_H_IN * DPI)


def paginas(pdf):
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", out)
    if not m:
        sys.exit(f"montar-capa: não consegui ler as páginas de {pdf}")
    return int(m.group(1))


def recua(src, borda_px, ja_no_tamanho=False):
    """Arte inteira dentro da zona segura, com o fundo esticado até o corte.

    `ja_no_tamanho` pula o recuo: o verso composto já vem em 2100 × 3000 com o texto posicionado
    dentro da zona segura, e recuá-lo de novo encolheria o texto junto."""
    a = Image.open(src).convert("RGB")
    if ja_no_tamanho:
        return a if a.size == (TW, TH) else a.resize((TW, TH), Image.LANCZOS)
    h = TH - 2 * borda_px
    arte = a.resize((round(a.width * h / a.height), h), Image.LANCZOS)
    ox, oy = (TW - arte.width) // 2, (TH - arte.height) // 2
    fora = Image.new("RGB", (TW, TH), "#030912")
    fora.paste(arte, (ox, oy))
    if ox:
        fora.paste(arte.crop((0, 0, 1, arte.height)).resize((ox, arte.height)), (0, oy))
        fora.paste(arte.crop((arte.width - 1, 0, arte.width, arte.height))
                   .resize((TW - ox - arte.width, arte.height)), (ox + arte.width, oy))
    if oy:
        fora.paste(fora.crop((0, oy, TW, oy + 1)).resize((TW, oy)), (0, 0))
        fora.paste(fora.crop((0, oy + arte.height - 1, TW, oy + arte.height))
                   .resize((TW, TH - oy - arte.height)), (0, oy + arte.height))
    return fora


def lombada(larg, esq, dir_, titulo, autor):
    """Gradiente entre os dois fundos, com o texto de cima para baixo (convenção do KDP)."""
    faixa = Image.new("RGB", (larg, TH))
    d = ImageDraw.Draw(faixa)
    for x in range(larg):
        t = x / max(1, larg - 1)
        d.line([(x, 0), (x, TH)], fill=tuple(round(a + (b - a) * t) for a, b in zip(esq, dir_)))
    txt = faixa.rotate(90, expand=True)  # desenha deitado e gira de volta
    d = ImageDraw.Draw(txt)
    ft = ImageFont.truetype("assets/fonts/Audiowide-Regular.ttf", 86)
    fa = ImageFont.truetype("assets/fonts/SourceSerif4.ttf", 62)
    bt, ba = d.textbbox((0, 0), titulo, font=ft), d.textbbox((0, 0), autor, font=fa)
    if bt[3] - bt[1] > larg - 2 * int(0.0625 * DPI):
        sys.exit("montar-capa: o título não cabe na lombada com a margem do KDP")
    d.text((260, (larg - (bt[3] - bt[1])) // 2 - bt[1]), titulo, font=ft, fill="#EDEEEE")
    d.text((TH - 320 - (ba[2] - ba[0]), (larg - (ba[3] - ba[1])) // 2 - ba[1]), autor, font=fa,
           fill="#9FB4C4")
    return txt.rotate(-90, expand=True)


def main(pdf, verso_src, frente_src, saida):
    pg = paginas(pdf)
    sp = round(pg * POR_PAGINA_IN * DPI)
    b = round(SANGRIA_IN * DPI)
    W = round((2 * SANGRIA_IN + 2 * TRIM_W_IN + pg * POR_PAGINA_IN) * DPI)
    H = round((2 * SANGRIA_IN + TRIM_H_IN) * DPI)
    verso = recua(verso_src, 0, ja_no_tamanho=True)
    frente = recua(frente_src, round(SEGURA_IN * DPI))
    capa = Image.new("RGB", (W, H))
    capa.paste(verso, (b, b))
    capa.paste(frente, (b + TW + sp, b))
    capa.paste(lombada(sp, verso.getpixel((TW - 1, TH // 2)), frente.getpixel((0, TH // 2)),
                       "CERCANDO A IA", "Almerindo Rehem"), (b + TW, b))
    capa.paste(verso.crop((0, 0, 1, TH)).resize((b, TH)), (0, b))
    capa.paste(frente.crop((TW - 1, 0, TW, TH)).resize((W - b - TW - sp - TW, TH)), (b + TW + sp + TW, b))
    capa.paste(capa.crop((0, b, W, b + 1)).resize((W, b)), (0, 0))
    capa.paste(capa.crop((0, b + TH - 1, W, b + TH)).resize((W, H - b - TH)), (0, b + TH))
    capa.save(saida, dpi=(DPI, DPI))
    print(f"montar-capa: {pg} páginas · lombada {sp} px ({sp/DPI:.4f} pol) · peça {W} × {H} px → {saida}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="build/cercando-a-ia-print.pdf")
    ap.add_argument("--verso", default="assets/capa/verso-composto-2100x3000.png")
    ap.add_argument("--frente", default="assets/capa/capa-v3-992x1586.png")
    ap.add_argument("-o", "--saida", default="assets/capa/capa-completa.png")
    a = ap.parse_args()
    main(a.pdf, a.verso, a.frente, a.saida)
