#!/usr/bin/env python3
"""Gate de forma: confere o que foi RENDERIZADO, não o markdown de origem.

Os outros gates leem `book/` e `build/md/` — fonte, número, nome, largura, link. Dois defeitos
escaparam de todos eles e de três rodadas de revisão porque só existem depois da renderização:
o rótulo da caixa impresso duas vezes (o filtro insere, o texto já começava com ele) e a página
com três linhas antes de um painel que não podia quebrar. Este gate olha o HTML paginável e o PDF.

Uso: python3 tools/check-forma.py [--html build/print/book.html] [--pdf build/…-print.pdf]
Sem os arquivos, avisa e sai 0 — quem roda `make check` sem ter construído o PDF não é penalizado.
"""
import argparse, pathlib, re, subprocess, sys

ROTULOS = ["Caso real", "Para quem é técnico", "Analogia", "Honestidade"]
CAIXAS = ["caso-real", "tech", "analogia", "honesto", "codigo", "terminal", "documento", "arquivo"]
LINHAS_PAGINA_RALA = 20   # página com até isto de linhas de texto que não abre nem fecha capítulo
TINTA_PAGINA_RALA = 0.025  # ...e com até isto de tinta: linha pouca com tinta muita é figura, não buraco
MANCHA_MINIMA = 0.72      # fração da altura em que a mancha deve chegar; abaixo disso é buraco
MANCHA_BLOQUEIA = 0.56    # ...e abaixo disto reprova. A rampa é deliberada e é a do capítulo 7: um sensor
                          # novo que acende 21 defeitos antigos não vira muro no primeiro dia — vira aviso
                          # com contagem, e a severidade sobe quando a passada tipográfica (M7) fechar a fila.
BANDA_CABECALHO = 0.08    # o cabeçalho corrente e o fólio ficam fora da medida da mancha
BANDA_FOLIO = 0.93
erros, avisos, rala, grave = [], [], [], []


def tinta(pdf, pagina):
    """Fração de pixels não brancos. Uma página com ilustração tem poucas linhas de texto e muita
    tinta; um buraco de paginação tem pouco dos dois. Sem ImageMagick, devolve None."""
    import tempfile, glob, os
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run(["pdftoppm", "-r", "30", "-f", str(pagina), "-l", str(pagina), "-png",
                            str(pdf), f"{d}/p"], capture_output=True)
        arq = glob.glob(f"{d}/p-*.png")
        if r.returncode != 0 or not arq:
            return None
        r = subprocess.run(["convert", arq[0], "-colorspace", "Gray", "-format",
                            "%[fx:1-mean]", "info:"], capture_output=True, text=True)
        try:
            return float(r.stdout.strip())
        except ValueError:
            return None


def mancha(pdf):
    """Onde a mancha de texto termina, por página, em fração da altura.

    A contagem de linhas mais a tinta não pega o buraco de paginação quando a página tem
    poucas linhas e uma caixa com borda (tinta alta) — ou muitas linhas curtas de tabela.
    A geometria pega: se o texto para muito acima da margem inferior e a página não abre
    nem fecha capítulo, alguma coisa indivisível foi empurrada para a página seguinte.
    Devolve lista indexada por página (1-based → índice 0) ou None sem `pdftotext -bbox`."""
    r = subprocess.run(["pdftotext", "-bbox", str(pdf), "-"], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    fora = []
    for w, h, corpo in re.findall(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>',
                                  r.stdout, re.S):
        H = float(h)
        ys = [float(y) for y in re.findall(r'yMax="([\d.]+)"', corpo)]
        corpo_ys = [y for y in ys if BANDA_CABECALHO * H < y < BANDA_FOLIO * H]
        fora.append(max(corpo_ys) / H if corpo_ys else None)
    return fora


def texto_pdf(pdf):
    r = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True)
    if r.returncode != 0:
        avisos.append(f"pdftotext falhou em {pdf} — checagem de página pulada")
        return []
    return r.stdout.split("\f")


def confere_html(html):
    h = pathlib.Path(html).read_text(encoding="utf-8")

    # 1. rótulo duplicado: o filtro insere <p><strong>X</strong></p> e o texto recomeça com "X"
    for lab in ROTULOS:
        e = re.escape(lab)
        for m in re.finditer(rf"<p><strong>{e}</strong></p>\s*<p><strong>{e}", h):
            trecho = re.sub(r"<[^>]+>", "", h[m.start():m.start() + 160]).strip()[:70]
            erros.append(f"caixa com o rótulo {lab!r} impresso duas vezes: “{trecho}…”")

    # 2. caixa que só tem o rótulo: o conteúdo não sobreviveu à injeção ou ao filtro
    for cls in CAIXAS:
        for m in re.finditer(rf'<div class="{cls}"[^>]*>(.*?)</div>', h, re.S):
            corpo = re.sub(r"<[^>]+>", "", m.group(1)).strip()
            if len(corpo) < 25:
                erros.append(f"caixa .{cls} praticamente vazia no impresso: “{corpo[:40]}”")

    # 3. painel cujo título ficou órfão do conteúdo (título é a última coisa antes do fim do div)
    for m in re.finditer(r'<div class="(?:codigo|terminal|documento)[^"]*">\s*<p><strong>'
                         r'(.*?)</strong></p>\s*</div>', h, re.S):
        erros.append(f"painel só com título, sem corpo: {m.group(1)[:60]}")


def confere_pdf(pdf, titulos):
    paginas = texto_pdf(pdf)
    if not paginas:
        return
    n = len(paginas) - 1 if paginas and not paginas[-1].strip() else len(paginas)
    linhas = [[l for l in p.split("\n") if l.strip()] for p in paginas[:n]]

    aberturas = set()
    for i, ls in enumerate(linhas):
        if len(ls) > 1:
            cab = re.sub(r"\s+", " ", " ".join(ls[1:4]))
            if any(t and t in cab for t in titulos):
                aberturas.add(i)
    if not aberturas:
        avisos.append("nenhuma abertura de capítulo reconhecida no PDF — checagem de página rala pulada")
        return
    fechamentos = {i - 1 for i in aberturas}          # última página do capítulo anterior
    inicio = min(aberturas)                            # antes disso é capa, sumário, folha de rosto

    for i in range(inicio, n):
        if i in aberturas or i in fechamentos or i == n - 1:
            continue
        if len(linhas[i]) > LINHAS_PAGINA_RALA:
            continue
        t = tinta(pdf, i + 1)
        if t is None:
            avisos.append(f"página {i + 1} com {len(linhas[i])} linhas — sem ImageMagick para "
                          f"distinguir buraco de figura; confira à mão")
        elif t < TINTA_PAGINA_RALA:
            erros.append(f"página {i + 1} do PDF com {len(linhas[i])} linhas e {t:.3f} de tinta no "
                         f"meio do capítulo (painel que não pode quebrar? use `longo: yes`)")

    # buraco de paginação medido por geometria (pega o que linhas+tinta não pegam)
    m = mancha(pdf)
    if m is None:
        avisos.append("pdftotext -bbox indisponível — checagem de mancha pulada")
    else:
        for i in range(inicio, min(n, len(m))):
            if i in aberturas or i in fechamentos or i == n - 1 or m[i] is None:
                continue
            if m[i] < MANCHA_BLOQUEIA:
                grave.append(f"{i + 1} ({m[i]:.0%})")
            elif m[i] < MANCHA_MINIMA:
                rala.append(str(i + 1))
        if grave:
            avisos.append(f"{len(grave)} página(s) com mais de {1 - MANCHA_BLOQUEIA:.0%} da mancha "
                          f"vazia — bloco indivisível empurrado adiante: {', '.join(grave)}")
        if rala:
            avisos.append(f"{len(rala)} página(s) entre {MANCHA_BLOQUEIA:.0%} e {MANCHA_MINIMA:.0%} "
                          f"de mancha: {', '.join(rala)}")
        if grave or rala:
            avisos.append("mancha: a fila acima não reprova. Deixar caixa e painel quebrarem é decisão "
                          "tipográfica do autor (o CSS já desenha as bordas de bloco partido); a "
                          "severidade sobe na passada tipográfica do M7.")

    # cor semântica: emoji que o Kindle e a impressão P&B não distinguem
    for i, ls in enumerate(linhas):
        for l in ls:
            if any(c in l for c in "✅❌⚠🔄🟢🔴🟡🚫"):
                erros.append(f"página {i + 1}: emoji colorido no impresso — converta em glifo P&B")
                break


    # tag do kit partida entre linhas ("kit-" / "-v0.5.6"): quem copia o título pede ao git uma tag que não existe.
    # Sem -layout, o pdftotext junta a quebra hifenizada e a tag chega com um hífen só (`kit-v0.5.6`).
    # O span `.tag` do inject.py impede a quebra; esta checagem prova que o CSS segurou (14/09/2026, pp. 175 e 254).
    for i, p in enumerate(paginas[:n]):
        for m in re.finditer(r"(?<![-\w])([a-z0-9]+)(?:-(?!-)|-[ \t]*\n\s*-|--[ \t]*\n\s*)(v\d+\.\d+(?:\.\d+)?)", p):
            erros.append(f"página {i + 1}: tag `{m.group(1)}--{m.group(2)}` partida entre duas linhas")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default="build/print/book.html")
    ap.add_argument("--pdf", default="build/cercando-a-ia-print.pdf")
    a = ap.parse_args()

    titulos = []
    for f in sorted(pathlib.Path("book").glob("*.md")):
        for l in f.read_text(encoding="utf-8").split("\n")[:12]:
            m = re.match(r'^title:\s*"?(.+?)"?\s*$', l)
            if m:
                titulos.append(re.sub(r"\s+", " ", m.group(1)).split("—")[0].strip()[:22])
                break

    if pathlib.Path(a.html).exists():
        confere_html(a.html)
    else:
        avisos.append(f"{a.html} ausente — rode `make print` para checar as caixas renderizadas")
    if pathlib.Path(a.pdf).exists():
        confere_pdf(a.pdf, titulos)
    else:
        avisos.append(f"{a.pdf} ausente — rode `make pdf` para checar as páginas")

    for w in avisos:
        print("check-forma: aviso:", w, file=sys.stderr)
    for e in erros:
        print("check-forma:", e, file=sys.stderr)
    print(f"check-forma: {len(erros)} erro(s)")
    sys.exit(1 if erros else 0)
