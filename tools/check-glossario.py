#!/usr/bin/env python3
"""Gate do apêndice G: todo verbete de G.1 aparece ao menos duas vezes na prosa do livro, fora dos painéis e do próprio
glossário — a régua que a abertura do G promete ao leitor (GLO-01, GLO-02).

Até 13/09/2026 a contagem era refeita à mão a cada rodada e envelheceu em quatro lugares (spec, design, tasks, sumário);
na revisão externa do G, a recontagem manual errou duas vezes antes de acertar, por esquecer as formas "pinada" e "fila
morta" (decisão D-G1 do fundador: vira gate).

Formas contadas de um verbete: o termo em negrito, o que vem depois de " / " no título e as alternativas entre
parênteses que não são a sigla por extenso em itálico, por palavra inteira, sem diferença de caixa, com plural em -s ou
-es. Composto com hífen conta como uma palavra. Fora da contagem: o próprio `book/96-glossario.md`, o front matter, os
comentários HTML (as diretivas dos painéis) e os blocos de código cercados.

Uso: python3 tools/check-glossario.py   (no `make check`; imprime os totais de G.1 e G.2 para os registros)
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MINIMO = 2


def prosa(texto):
    texto = re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)
    texto = re.sub(r"<!--.*?-->", " ", texto, flags=re.S)
    texto = re.sub(r"```.*?```", " ", texto, flags=re.S)
    # Chave de citação e atributo de caixa não saem impressos como prosa: um verbete "Mavin", que só existe nas chaves
    # `[Mavin et al., 2009]`, passava com 3 ocorrências (rodada do book-reviewer de 13/09/2026, mutante M4).
    texto = re.sub(r"\[[^\]\n]*\d{4}[a-z]?\]", " ", texto)
    return re.sub(r"(?m)^:::.*$", " ", texto)


def formas(titulo):
    """`titulo` é o trecho antes do travessão: `**DLQ** / fila morta (*dead-letter queue*)`."""
    fs = [re.sub(r"[`*]", "", m) for m in re.findall(r"\*\*(.+?)\*\*", titulo)[:1]]
    resto = re.sub(r"^\*\*.+?\*\*", "", titulo)
    for alt in re.findall(r"/\s*([^(]+)", resto):
        fs.append(alt.strip())
    for par in re.findall(r"\(([^)]*)\)", resto):
        if par.strip().startswith("*") or "painéis" in par:
            continue  # sigla por extenso em inglês, ou forma que só os painéis imprimem
        fs.append(par.strip())
    return [f for f in (x.strip(" `") for x in fs) if f]


def conta(forma, textos):
    rx = re.compile(r"(?<![\w-])" + re.escape(forma) + r"(?:s|es)?(?![\w-])", re.I)
    return sum(len(rx.findall(t)) for t in textos)


def main():
    g = (ROOT / "book/96-glossario.md").read_text(encoding="utf-8")
    g1 = g.split("## G.1", 1)[1].split("## G.2", 1)[0]
    g2 = g.split("## G.2", 1)[1]
    textos = [prosa(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "book").glob("*.md")) if p.name != "96-glossario.md"]
    erros, n = [], 0
    # Por parágrafo, não por linha: o arquivo quebra a prosa em ~120 colunas, e um verbete cujo " — " caía na linha de
    # baixo sumia da contagem com 0 erro (mutante M3 da mesma rodada). Parágrafo que abre com negrito e não tem título
    # reconhecível é erro — o universo contado são todos os parágrafos de verbete, não só os que casam com a regex.
    for par in re.split(r"\n\s*\n", g1):
        par = " ".join(par.split())
        if not par.startswith("**"):
            continue
        m = re.match(r"^(\*\*.+?)\s+—\s", par)
        if not m:
            erros.append(f"parágrafo de verbete sem título reconhecível ('**termo** — …'): {par[:60]!r}")
            continue
        n += 1
        fs = formas(m.group(1))
        total = sum(conta(f, textos) for f in fs)
        if total < MINIMO:
            erros.append(f"verbete {fs[0]!r} aparece {total}× na prosa (formas {fs}); a régua do G.1 pede {MINIMO}")
    linhas_g2 = [l for l in g2.split("\n") if l.startswith("| `") or re.match(r"^\| [^-|T]", l)]
    for e in erros:
        print(f"check-glossario: ERRO — {e}")
    print(f"check-glossario: {len(erros)} erro(s) · G.1 com {n} verbete(s) · G.2 com {len(linhas_g2)} linha(s)")
    sem_verbete()
    return 1 if erros or n == 0 else 0


# A régua acima corre numa direção só: todo verbete aparece na prosa. A volta nunca foi medida — jargão usado na
# prosa e ausente do G.1 —, e foi o que um leitor de ponta a ponta achou em 01/10/2026: descobriu o glossário no fim
# do livro e, dos termos que citou, `mutation score` está no cap. 09 e não tem verbete. Aviso, não erro: cada lote da
# revisão decide se o termo ganha verbete, glosa de meia frase ou sai.
TERMO_OK = {
    # palavras-chave EARS e forma canônica, explicadas no cap. 05 e no 08 onde aparecem
    "WHEN", "WHILE", "WHERE", "IF … THEN", "shall", "the system shall",
    # nomes de seção de arquivo do método, não jargão de engenharia
    "Never", "Done when", "Known divergences", "Instrução persistente", "Memória automática",
    "Fonte versionada", "Comandos", "Armadilhas",
    # itálico de ênfase, não de termo: o livro usa a mesma marca para as duas coisas
    "agora", "analogia", "aquele", "certa", "daquele", "deveriam", "indireta", "introduz", "naquele",
    "por quê", "para a frente", "para trás", "hipótese nossa", "série ativa",
}
ITALICO = re.compile(r"(?<![*\w])\*([^*\n]{3,40})\*(?!\*)")


def sem_verbete():
    sys.path.insert(0, str(ROOT / "tools"))
    from prosa import paragrafos
    g = (ROOT / "book/96-glossario.md").read_text(encoding="utf-8").lower()
    achados = {}
    for f in sorted((ROOT / "book").glob("[01]*.md")):
        for lin, p in paragrafos(f.read_text(encoding="utf-8")):
            for m in ITALICO.finditer(p):
                t = m.group(1).strip().strip(".,;:")
                if t in TERMO_OK or len(t.split()) > 4 or t.lower() in g:
                    continue
                achados.setdefault(t, f"{f.name}:{lin}")
    if achados:
        amostra = ", ".join(sorted(achados)[:8])
        print(f"check-glossario: aviso: {len(achados)} termo(s) em itálico na prosa sem verbete no G.1 "
              f"({amostra}…) — ver `--sem-verbete`", file=sys.stderr)
    return achados


if __name__ == "__main__":
    if "--sem-verbete" in sys.argv:
        for t, onde in sorted(sem_verbete().items()):
            print(f"{onde}: {t}")
        sys.exit(0)
    sys.exit(main())
