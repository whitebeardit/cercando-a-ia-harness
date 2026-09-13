#!/usr/bin/env python3
"""check-apendice.py — voz de referência nos apêndices (guia de estilo › Apêndice; AD-042, 12/09/2026).

Mede só a prosa: fora front matter, títulos, tabelas, painéis (`<!-- … -->`), blocos de código, figuras e as
cercas `:::` (o texto das caixas conta). Frase = trecho até `.`, `!`, `?` ou `:` — a mesma régua da medição que
motivou a regra.

Regras (exit 1 se alguma falhar):
  1. remissões ("capítulo N", "apêndice X", "seção N.N") ≤ 6 por mil palavras no arquivo;
  2. no máximo uma remissão a capítulo ou apêndice por parágrafo;
  3. nenhuma frase acima de 40 palavras; média ≤ 20 por arquivo;
  4. no máximo um par de travessões (dois "—") por frase;
  5. sem escrituração da produção na prosa: "nenhum capítulo", "capítulo nenhum", "lugar nenhum",
     "a razão é literal", "não imprime", "nunca imprimiu", "não imprimiu";
  6. sem ponteiro seco para seção — "(E.9)", "(D.5)" — no meio da prosa (AD-044, 12/09/2026): quem lê corrido para
     no parêntese e não recebe nada em troca. Diga a coisa na frase; a tabela fica como consulta, não como destino.

O que NÃO se mede aqui é a coesão. Duas métricas foram testadas em 12/09 (frase que abre retomando a anterior;
frase que repete termo de conteúdo da anterior) e nenhuma separa prosa ligada de prosa picada: pela segunda, a
versão que o fundador reprovou pontuava melhor que a reescrita. A régua de coesão é humana — a pergunta de leitura
corrida do `leitor-teste` e o gate B do `book-reviewer`, com as regras escritas no guia de estilo.

Uso: python3 tools/check-apendice.py book/90-*.md …      (gate)
     python3 tools/check-apendice.py --report book/*.md   (só as medidas, sem falhar)
"""
import re, sys, pathlib

MAX_REMISSOES_POR_MIL = 6.0
MAX_REMISSOES_POR_PARAGRAFO = 1
MAX_PALAVRAS_FRASE = 40
MAX_MEDIA_FRASE = 20.0
MAX_TRAVESSOES_FRASE = 2
PROIBIDO = ["nenhum capítulo", "capítulo nenhum", "lugar nenhum", "a razão é literal",
            "não imprime", "nunca imprimiu", "não imprimiu"]
RE_PONTEIRO = re.compile(r"\((?:[A-H]\.\d{1,2})\)")

RE_REMISSAO_CAP = re.compile(
    r"\b(cap[ií]tulos?|apêndices?)\s+(?:\d{1,2}|[A-H])\b(?:\s*(?:,|e)\s*(?:\d{1,2}|[A-H])\b)*", re.I)
RE_REMISSAO_SEC = re.compile(r"\bseç(?:ão|ões)\s+[A-H]?\.?\d", re.I)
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


def frases(p):
    p = RE_CITACAO.sub("", p)
    p = RE_CODE.sub("X", p)
    for a in ABREV:
        p = p.replace(a + " ", a.replace(".", "\x00") + " ")
    partes = re.split(r"(?<=[.!?:])\s+", p)
    return [s.replace("\x00", ".") for s in partes if len(re.findall(r"\w+", s)) > 2]


def medir(path):
    texto = pathlib.Path(path).read_text(encoding="utf-8")
    ps = paragrafos(texto)
    erros, palavras, n_frases, soma, remissoes = [], 0, 0, 0, 0
    for ini, p in ps:
        limpo = RE_CITACAO.sub("", p)
        palavras += len(re.findall(r"\w+", RE_CODE.sub("X", limpo)))
        r_cap = len(RE_REMISSAO_CAP.findall(limpo))
        remissoes += r_cap + len(RE_REMISSAO_SEC.findall(limpo))
        if r_cap > MAX_REMISSOES_POR_PARAGRAFO:
            erros.append(f"{path}:{ini}: {r_cap} remissões a capítulo/apêndice num parágrafo (máx. {MAX_REMISSOES_POR_PARAGRAFO})")
        for f in frases(p):
            n = len(re.findall(r"\w+", f))
            n_frases += 1
            soma += n
            if n > MAX_PALAVRAS_FRASE:
                erros.append(f"{path}:{ini}: frase de {n} palavras (máx. {MAX_PALAVRAS_FRASE}): {f[:70]}…")
            if f.count("—") > MAX_TRAVESSOES_FRASE:
                erros.append(f"{path}:{ini}: {f.count('—')} travessões numa frase (máx. {MAX_TRAVESSOES_FRASE}): {f[:70]}…")
        baixo = p.lower()
        for w in PROIBIDO:
            if w in baixo:
                erros.append(f"{path}:{ini}: escrituração da produção: \"{w}\"")
        for m in RE_PONTEIRO.findall(p):
            erros.append(f"{path}:{ini}: ponteiro seco no meio da prosa: \"{m}\" — diga a coisa na frase")
    media = soma / n_frases if n_frases else 0.0
    por_mil = 1000.0 * remissoes / palavras if palavras else 0.0
    if por_mil > MAX_REMISSOES_POR_MIL:
        erros.append(f"{path}: {por_mil:.1f} remissões por mil palavras (máx. {MAX_REMISSOES_POR_MIL:.0f})")
    if media > MAX_MEDIA_FRASE:
        erros.append(f"{path}: frase média de {media:.1f} palavras (máx. {MAX_MEDIA_FRASE:.0f})")
    return dict(palavras=palavras, por_mil=por_mil, media=media, n_frases=n_frases, erros=erros)


def main(argv):
    report = "--report" in argv
    files = [a for a in argv if not a.startswith("--")]
    total = 0
    if report:
        print(f"{'arquivo':40} {'palavras':>8} {'rem/mil':>8} {'média':>6} {'erros':>6}")
    for f in files:
        m = medir(f)
        if report:
            print(f"{pathlib.Path(f).name[:40]:40} {m['palavras']:8d} {m['por_mil']:8.1f} {m['media']:6.1f} {len(m['erros']):6d}")
        else:
            for e in m["erros"]:
                print(e)
        total += len(m["erros"])
    if report:
        return 0
    print(f"check-apendice: {total} erro(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
