#!/usr/bin/env python3
"""Gate: quando o texto diz "esse termo é do capítulo N", o termo tem de estar no capítulo N.

Três defeitos seguidos deste repositório foram da mesma espécie: uma afirmação sobre OUTRO
arquivo do livro, escrita sem abrir o arquivo. "regras por caminho é o mecanismo do capítulo 5"
(é o 4), "Stryker é do mundo .NET" (nasceu em JS), "três nomes não aparecem em nenhum outro lugar
deste livro" (dois têm verbete). Nenhum gate via isso, porque cada um lia um arquivo só.

Três formas, com exigências diferentes — a diferença é o que a forma AFIRMA:
  **termo** — … (N)        verbete de prosa: o capítulo N usa esse termo. Exige o termo em `book/N-*.md`.
                           Vale para todo "(N)" do verbete, e "(Fecho)" conta como o capítulo 16.
  | `arq` | … | N |         linha de tabela cuja última coluna é SÓ o número do capítulo (apêndice A).
                           Exige o termo aparecer no capítulo N — é a forma mais direta das três.
  | `termo` | … | … (N) |  linha de tabela cuja última coluna é o MECANISMO: o número diz onde o
                           mecanismo é ensinado, não onde o termo aparece — o termo pode viver só
                           dentro de um painel. Exige três coisas: o capítulo existir; o termo existir
                           no livro construído (`build/md/`), que é onde os painéis são resolvidos; e
                           **ao menos uma palavra de conteúdo do mecanismo aparecer no capítulo N**.
                           Sem a terceira, "tombstone … gravação condicional (6)" passava, e o
                           capítulo 6 não tem a palavra "condicional" — o leitor ia ao lugar errado.

Uso: python3 tools/check-remissoes.py [book/*.md]
"""
import pathlib, re, sys

def acento_solto(s):
    """Compara ignorando caixa e acento, para 'contexto canônico' bater com 'Contexto Canonico'."""
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower())
                   if unicodedata.category(c) != "Mn")


def contem(texto, termo):
    """Presença por palavra, aceitando composto com hífen e plural.

    Por substring, "ADR" casava dentro de "padrão" e o gate aprovava uma remissão ao capítulo 14,
    que não escreve ADR nenhuma vez. Mas a primeira correção foi longe demais: com `-` no
    lookahead, "tlc" não casava em "tlc-spec-driven", o gate reprovou uma remissão correta ao
    capítulo 9 e o autor OBEDECEU, trocando por um capítulo pior. Gate errado não é neutro: ele
    manda piorar, e alguém obedece. Aqui o hífen é fronteira à esquerda e não à direita."""
    return re.search(r"(?<![\w-])" + re.escape(acento_solto(termo)) + r"s?(?![\w])",
                     texto) is not None

def capitulos(raiz="book"):
    """Texto de cada capítulo, por número. Com `build/md` vem o livro CONSTRUÍDO, onde os painéis
    já estão resolvidos — é o que vale quando o termo pode viver só dentro de um painel."""
    fora = {}
    for f in sorted(pathlib.Path(raiz).glob("*.md")):
        m = re.match(r"^(\d+)-", f.name)
        if m:
            fora[int(m.group(1))] = acento_solto(f.read_text(encoding="utf-8"))
    return fora

def remissoes(texto):
    """(termo, capítulo, linha, é_tabela, palavras_do_mecanismo) de cada remissão reconhecível.

    Duas varreduras, porque as duas formas moram em unidades diferentes:
    - **tabela**: por LINHA. Juntar parágrafo transformaria a tabela inteira numa string só e
      apenas a primeira linha seria vista — aconteceu, e o gate conferiu 41 de 65, e depois 57 de 74 em silêncio.
    - **verbete de prosa**: por PARÁGRAFO. O capítulo entre parênteses costuma cair na segunda
      linha do verbete, fora do alcance de um regex que lê linha a linha — também aconteceu.
    """
    fora = []
    LIGACAO = {"apendice", "apêndice", "capitulo", "capítulo", "glosado", "glosadas",
               "quando", "porque", "aparece", "aparecem"}

    for i, l in enumerate(texto.split("\n"), 1):
        if l.startswith("| `") and 4 <= l.count("|") <= 6:
            col = [x.strip() for x in l.strip("|").split("|")]
            termo = col[0].strip("`").split("`")[0].split(",")[0]
            mec = [w for w in re.findall(r"[A-Za-zÀ-ÿ]{6,}", re.sub(r"\(.*?\)", "", col[-1]))
                   if w.lower() not in LIGACAO]
            achou = False
            for grupo in re.findall(r"\((\d{1,2}(?:\s*,\s*\d{1,2})*)\)", col[-1]):
                achou = True
                for c in re.findall(r"\d{1,2}", grupo):
                    fora.append((termo, int(c), i, True, mec))
            # terceira forma: a última coluna é só o número do capítulo, sem parênteses.
            # Marcada como `tabela` para NÃO cair no ramo de prosa, que quebra o termo por "/" e
            # aprova se qualquer pedaço aparecer — com isso "format.sh" passava porque o capítulo
            # escreve ".claude" e "hooks". Aqui o termo inteiro tem de estar no capítulo.
            if not achou and re.fullmatch(r"\d{1,2}", col[-1]):
                fora.append((termo, int(col[-1]), i, "puro", []))
            # remissão a apêndice: A=90 … H=97. Ficava fora do gate, e era justamente onde estavam
            # as linhas que o autor tinha acabado de editar.
            m = re.fullmatch(r"ap[êe]ndice ([A-H])", col[-1].strip(), re.I)
            if not achou and m:
                fora.append((termo, 90 + ord(m.group(1).upper()) - ord("A"), i, "puro", []))

    i0, paragrafo = 1, []
    for i, l in enumerate(texto.split("\n") + [""], 1):
        if l.strip():
            if not paragrafo:
                i0 = i
            paragrafo.append(l)
            continue
        if paragrafo:
            bloco = " ".join(paragrafo)
            paragrafo = []
            m = re.match(r"^\*\*(.+?)\*\*((?:\s*/\s*[^—(]+)?(?:\s*\(.*?\))?)\s*[—-]\s*(.*)$", bloco)
            if not m:
                continue
            termo = re.sub(r"\s*\(.*?\)", "", m.group(1) + m.group(2).split("(")[0])
            # Todo "(N)" do verbete, não só o do fim: quando uma entrada ganhou uma segunda remissão
            # no meio ("… a Parte II inteira é a passagem de uma para a outra (4); … (Fecho)."), a
            # primeira saiu do gate em silêncio — 82 conferidas viraram 81 (13/09/2026, AD-045).
            # "(Fecho)" é o capítulo 16: o sumário não numera o Fecho, e o leitor não acharia "(16)".
            corpo = m.group(3)
            for grupo in re.findall(r"\((\d{1,2}(?:\s*,\s*\d{1,2})*)\)", corpo):
                for c in re.findall(r"\d{1,2}", grupo):
                    fora.append((termo, int(c), i0, False, []))
            for _ in re.findall(r"\(Fecho\)", corpo):
                fora.append((termo, 16, i0, False, []))
    return fora


if __name__ == "__main__":
    alvos = [pathlib.Path(a) for a in sys.argv[1:]] or sorted(pathlib.Path("book").glob("*.md"))
    caps, erros, conferidas = capitulos(), [], 0
    caps_build = capitulos("build/md")  # panéis resolvidos: um arquivo pode ser citado só ali
    construido = acento_solto("\n".join(x.read_text(encoding="utf-8")
                                        for x in pathlib.Path("build/md").glob("*.md")))
    for f in alvos:
        for termo, c, linha, tabela, mecanismo in remissoes(f.read_text(encoding="utf-8")):
            if c not in caps:
                erros.append(f"{f.name}:{linha}: remete ao capítulo {c}, que não existe")
                continue
            conferidas += 1
            if tabela == "puro":
                # a tabela lista o caminho instalado (`.claude/hooks/x.sh`) e o capítulo cita o
                # arquivo pelo nome: aceita os dois, senão o gate reprova remissão correta.
                nomes = [termo, termo.rsplit("/", 1)[-1]]
                alvo = caps_build.get(c, caps[c])  # painel conta: o leitor vê o arquivo impresso
                if not any(contem(alvo, x) for x in nomes):
                    onde = [str(k) for k, v in sorted(caps_build.items())
                            if any(contem(v, x) for x in nomes)]
                    dica = f" — está no(s) capítulo(s) {', '.join(onde)}" if onde else " — em nenhum"
                    erros.append(f"{f.name}:{linha}: \"{termo}\" aponta o capítulo {c} e não "
                                 f"aparece lá{dica}")
                continue
            if tabela:
                if not contem(construido, termo):
                    erros.append(f"{f.name}:{linha}: \"{termo}\" não aparece em lugar nenhum do "
                                 f"livro construído — nem na prosa, nem em painel")
                elif mecanismo and not any(contem(caps[c], w) for w in mecanismo):
                    erros.append(f"{f.name}:{linha}: \"{termo}\" aponta o mecanismo "
                                 f"\"{' '.join(mecanismo)}\" para o capítulo {c}, que não usa nenhuma "
                                 f"dessas palavras")
                continue
            apelidos = [a.strip() for a in termo.split("/") if len(a.strip()) > 1]
            if not any(contem(caps[c], a) for a in apelidos):
                onde = [str(k) for k, v in sorted(caps.items())
                        if any(contem(v, a) for a in apelidos)]
                dica = f" — está no(s) capítulo(s) {', '.join(onde)}" if onde else " — não está em nenhum"
                erros.append(f"{f.name}:{linha}: \"{termo}\" remete ao capítulo {c} e não aparece lá{dica}")
    for e in erros:
        print("check-remissoes:", e, file=sys.stderr)
    print(f"check-remissoes: {len(erros)} erro(s), {conferidas} remissão(ões) conferida(s)")
    sys.exit(1 if erros else 0)
