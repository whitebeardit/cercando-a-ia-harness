#!/usr/bin/env python3
"""Resolve as diretivas do livro em Markdown → build/md/.
  <!-- snip: kit:<path> | start: <re> | end: <re> | lang: <x> | title: <t> -->   código do kit em book.yaml › kit.ref (git show)
  <!-- snip: des:<path> | ... -->                                              trecho SANITIZADO de assets/des/<path>
  <!-- sh: assets/saidas/<arq> | title: <t> -->                                 saída real capturada
  <!-- arquivo: <path> | quem: <q> | quando: <w> | casa: REPO|VAULT|GERADO|ORG -->  cartão "quem lê / quando"
Uso: inject.py [--check] book/*.md -o build/md   (--check: falha se sobrar diretiva não resolvida ou fonte ausente)"""
import re, sys, os, subprocess, argparse, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from kitpath import kit_path
ROOT = pathlib.Path(__file__).resolve().parent.parent
def meta():
    import re as _r; y = (ROOT/"book.yaml").read_text(encoding="utf-8")
    g = lambda k, sec: (_r.search(rf"^{sec}:\n(?:.*\n)*?\s+{k}:\s*\"?([^\"\n]+)\"?", y, _r.M) or [None, None])[1]
    return {"kit_path": kit_path(), "kit_ref": g("ref","kit"), "des_dir": str(ROOT/"assets/des")}
M = meta()
DIRECTIVE = re.compile(r"<!--\s*(snip|sh|arquivo):\s*(.*?)\s*-->", re.S)
def parse(body):
    parts = [p.strip() for p in body.split("|")]; first = parts[0]; kv = {}
    for p in parts[1:]:
        if ":" in p: k, v = p.split(":", 1); kv[k.strip()] = v.strip()
    return first, kv
def read_source(src):
    if src.startswith("kit:"):
        path = src[4:]; out = subprocess.run(["git", "-C", M["kit_path"], "show", f"{M['kit_ref']}:{path}"], capture_output=True, text=True)
        if out.returncode != 0: raise FileNotFoundError(f"kit:{path}@{M['kit_ref']} — {out.stderr.strip()}")
        return out.stdout, f"kit @ {M['kit_ref']} · {path}"
    if src.startswith("des:"):
        p = pathlib.Path(M["des_dir"]) / src[4:]
        if not p.exists(): raise FileNotFoundError(f"des:{src[4:]} não sanitizado (rode make des-sync)")
        return p.read_text(encoding="utf-8"), f"serviço real (sanitizado) · {src[4:]}"
    p = ROOT / src
    if not p.exists(): raise FileNotFoundError(src)
    return p.read_text(encoding="utf-8"), src
def snip(text, start, end, include_end=False):
    lines = text.splitlines()
    i0 = next((i for i, l in enumerate(lines) if re.search(start, l)), None) if start else 0
    if i0 is None: raise ValueError(f"start '{start}' não encontrado")
    if end:
        i1 = next((i for i in range(i0 + 1, len(lines)) if re.search(end, lines[i])), None)
        if i1 is None: raise ValueError(f"end '{end}' não encontrado")
        seg = lines[i0:(i1 + 1 if include_end else i1)]
    else: seg = lines[i0:]
    while seg and not seg[-1].strip(): seg.pop()
    snip.linha = i0 + 1  # onde o trecho começa no arquivo: vira âncora #Lx-Ly do link do e-book
    return "\n".join(seg)
def mono(s):  # emoji colorido → glifo P&B: o Kindle e a impressão não têm cor semântica (vale em painel de doc e de terminal)
    return (s.replace("✅", "✓").replace("❌", "✗").replace("⚠️", "!").replace("⚠", "!")
             .replace("🔄", "→").replace("🚫", "✗").replace("🟢", "•").replace("🔴", "•").replace("🟡", "•"))
def escapa_lacuna(l):
    """`<pessoa>`, `<n>`, `<serviço>` fora de crase viram texto escapado: sem isso o pandoc emite
    tag e o EPUB fica inválido (`element "serviço" not allowed here`). Vale para o corpo E para o
    título do documento — foi o título que quebrou o EPUB, porque desviava antes deste ponto."""
    HTML_OK = ("br", "i", "b", "em", "strong", "code", "span", "sup", "sub", "a", "img", "kbd",
               "small", "u", "s")
    parts = l.split("`")
    for k in range(0, len(parts), 2):  # fora de crases
        parts[k] = re.sub(r"<(/?)([^<>\s/]+)([^<>]*)>",
                          lambda m: m.group(0) if m.group(2).lower() in HTML_OK
                          else f"\\<{m.group(1)}{m.group(2)}{m.group(3)}\\>", parts[k])
    return "`".join(parts)


def render_doc(body):
    """Markdown de um documento injetado → Markdown que renderiza dentro do painel: títulos rebaixados a rótulos
    (não entram no sumário), front matter YAML preservado como código, resto intacto."""
    lines = body.split("\n"); out = []; i = 0
    if lines and lines[0].strip() == "---":
        j = next((k for k in range(1, len(lines)) if lines[k].strip() == "---"), None)
        if j: out += ["```yaml"] + lines[1:j] + ["```", ""]; i = j + 1
    fence = False; BLOCK = re.compile(r"^\s*(\||[-*+] |\d+[.)] |\*\*[^*]+\*\*:|>)")
    for l in lines[i:]:
        l = mono(l)  # antes de qualquer continue: título e bloco de código também são impressos
        if l.lstrip().startswith("```"): fence = not fence; out.append(l); continue  # cerca indentada em item de lista também é cerca
        if fence: out.append(l); continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*$", l)
        if m: out += ["", f"[**{escapa_lacuna(m.group(2))}**]{{.h}}", ""]; continue
        if re.match(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", l): out += ["", "* * *", ""]; continue  # régua, não bloco YAML
        l = re.sub(r"^(\s*[-*+] )\[x\] ", r"\1☑ ", l); l = re.sub(r"^(\s*[-*+] )\[ \] ", r"\1☐ ", l)  # checkbox → glifo (EPUB sem <input>)
        l = re.sub(r"\[([^\]]+)\]\((?!https?://|mailto:)([^)\s]+)\)", lambda m: f"`{m.group(2)}`" if m.group(1).strip() == m.group(2).strip() else m.group(1), l)  # link relativo do documento → texto (não existe no livro)
        l = escapa_lacuna(l)
        prev = out[-1] if out else ""
        # documentos escritos "uma coisa por linha": início de bloco (tabela, lista, campo **X**:, citação) ganha linha em branco
        if BLOCK.match(l) and prev.strip() and not (l.lstrip().startswith("|") and prev.lstrip().startswith("|")) and not (re.match(r"^\s*([-*+]|\d+[.)]) ", l) and re.match(r"^\s*([-*+]|\d+[.)]) ", prev)):
            out.append("")
        out.append(l)
    while out and out[-1].strip() in ("", "* * *"): out.pop()  # régua ou vazio no fim do trecho não tem função
    return "\n".join(out).strip()
def altura(body):  # linhas impressas, não linhas de origem: um bullet longo quebra em 2–3 linhas na coluna de 5,5"
    return sum(max(1, -(-len(l) // 72)) for l in body.splitlines())
# E-book com menos código (AD-056, 12/11/2026, decisão do fundador): no EPUB, painel de código ou de terminal
# longo vira um link para o arquivo; o impresso não muda. O endereço é whitebeard.dev/book, que redireciona para
# o GitHub (regras em docs/ebook-links.md). Só tem link o que é público: o kit, na tag fixada, e o harness.
# O serviço real (des:) e as saídas dele (des-*.txt) não estão em repositório público e ficam no e-book.
LINK_BASE = "https://whitebeard.dev/book"
PRIVADO_NO_HARNESS = ("assets/des/", "assets/saidas/des-", "book/", "assets/figuras/", "assets/capa/", "docs/anexos/")
def link_publico(src, ini=None, n=None):
    ancora = f"#L{ini}-L{ini + n - 1}" if ini and n else ""
    if ancora and src.endswith(".md"): ancora = "?plain=1" + ancora  # o GitHub renderiza .md e ignora #L sem plain
    if src.startswith("kit:"):
        return f"{LINK_BASE}/kit/{M['kit_ref']}/{src[4:]}{ancora}"
    if src.startswith("des:") or src.startswith(PRIVADO_NO_HARNESS):
        return None
    return f"{LINK_BASE}/harness/{src}{ancora}"
def attrs_ebook(src, body, kv, ini=None):
    """Atributos que o filtro tools/filters/ebook-codigo.lua lê. `ebook: inline` na diretiva mantém o painel
    no e-book (quando a linha é a lição)."""
    n = len(body.splitlines()); url = link_publico(src, ini, n)
    if not url or kv.get("ebook") == "inline": return f' linhas="{n}"'
    return f' linhas="{n}" link="{url}"'
PREFIXOS_TITULO = ("kit", "laboratório", "este livro", "serviço real")
def titulo(t):
    """`{ref}` no título vira a tag fixada em book.yaml; tag ESCRITA À MÃO diferente dela reprova.

    Lição L-010: dezesseis títulos carimbavam v0.4.0 enquanto o painel injetava v0.5.0; no bump para
    v0.5.1 eram 29 títulos com a tag literal. Título não carrega verdade que o build sabe sozinho.
    A tag sai em code span: sem isso o `--` vira travessão na impressão e quem copiar o título pede
    ao git uma tag que não existe."""
    t = t.replace("{ref}", M["kit_ref"])
    # O apêndice H (H.4) diz ao leitor que o começo do título do painel diz de onde vem o material e, com isso, a
    # licença: kit/laboratório (MIT do kit), "este livro" (MIT do harness), "serviço real" (só leitura). A rodada 10 do
    # book-reviewer (13/09/2026) achou um painel do cap. 9 sem prefixo: a promessa ao leitor precisa de catraca.
    if not t.lstrip().startswith(PREFIXOS_TITULO):
        raise ValueError(f"título de painel sem prefixo de origem {PREFIXOS_TITULO}: {t!r}")
    for tag in re.findall(r"\b([a-z0-9-]+--v[0-9][0-9.]*)", t):
        if tag != M["kit_ref"]:
            raise ValueError(f"título carimba `{tag}` à mão, mas o kit fixado é `{M['kit_ref']}` — use {{ref}}: {t!r}")
    t = re.sub(r"(?<!`)\b([a-z0-9-]+--v[0-9][0-9.]*)(?!`)", r"`\1`", t)
    # `_` fora de code span é ênfase para o pandoc: `src/__tests__/` virava `src/tests/` no título impresso
    # (rodada 4 do cap. 07, 07/09/2026). Escapa só fora dos crases, onde o pandoc já lê literal.
    partes = t.split("`")
    return "`".join(seg.replace("_", "\\_") if i % 2 == 0 else seg for i, seg in enumerate(partes))
def render(kind, first, kv):
    if kind == "snip":
        text, origin = read_source(first)
        body = snip(text, kv.get("start"), kv.get("end"), kv.get("include_end", "no") == "yes")
        if first.startswith("des:"): body = "\n".join(l for l in body.splitlines() if not l.startswith("<!-- sanitizado"))
        lang = kv.get("lang", ""); title = titulo(kv.get("title", origin))
        if first.startswith("kit:") and "{ref}" not in kv.get("title", "{ref}"):
            # todo trecho do kit sai carimbado: título à mão sem {ref} deixava 25 de 86 painéis sem versão (rodada 5 do apêndice A)
            title = titulo(kv["title"] + " (kit @ {ref})")
        if first.startswith("kit:") and f"`{M['kit_ref']}`" not in title:
            raise ValueError(f"painel do kit sem carimbo de versão: {title!r}")
        longo = " .longo" if altura(body) > 25 or kv.get("longo") == "yes" else ""  # meia página: mede linha impressa, não de origem
        if kv.get("render") == "doc":  # documento Markdown renderizado num painel (títulos viram rótulos; front matter vira bloco yaml)
            return f"::: {{.documento{longo}}}\n**{title}**\n\n{render_doc(body)}\n:::\n"
        # `largura: livre` é decisão do autor, registrada e contada — a alternativa era usar
        # `render: doc` num arquivo que não é markdown, e o painel saía como parágrafo corrido,
        # com aspas curvas no lugar das retas: código que não compila se o leitor copiar.
        livre = "\n<!-- largura: livre -->" if kv.get("largura", "") == "livre" else ""
        ebook = attrs_ebook(first, body, kv, snip.linha)
        return f"::: {{.codigo{longo}{ebook}}}\n**{title}**\n{livre}\n```{lang}\n{body}\n```\n:::\n"
    if kind == "sh":
        text, _ = read_source(first); title = titulo(kv.get("title", "terminal"))
        longo = " .longo" if altura(text) > 25 else ""
        ebook = attrs_ebook(first, text.rstrip(), kv)
        return f"::: {{.terminal{longo}{ebook}}}\n**{title}**\n\n```\n{mono(text.rstrip())}\n```\n:::\n"
    if kind == "arquivo":
        return (f"::: {{.arquivo}}\n**`{first}`** — casa **{kv.get('casa','REPO')}**  \n"
                f"Quem lê: {kv.get('quem','—')} · Quando: {kv.get('quando','—')}\n:::\n")
    raise ValueError(kind)
def process(src_path, out_dir, check):
    text = pathlib.Path(src_path).read_text(encoding="utf-8"); errors = []
    def sub(m):
        kind, body = m.group(1), m.group(2); first, kv = parse(body)
        try: return render(kind, first, kv)
        except Exception as e: errors.append(f"{src_path}: {kind} {first}: {e}"); return m.group(0)
    out = DIRECTIVE.sub(sub, text)
    out = re.sub(r"\A---\n.*?\n---\n", "", out, count=1, flags=re.S)  # front matter é do ferramental do livro; no pandoc ele sobrescreveria o título do livro
    if check:
        left = DIRECTIVE.findall(re.sub(r"```.*?```", "", out, flags=re.S))  # sobras só fora de blocos de código (texto pode citar a sintaxe)
        if left: errors.append(f"{src_path}: {len(left)} diretiva(s) não resolvida(s)")
    pathlib.Path(out_dir, pathlib.Path(src_path).name).write_text(out, encoding="utf-8")
    return errors
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("files", nargs="+"); ap.add_argument("-o", "--out", default="build/md"); ap.add_argument("--check", action="store_true")
    a = ap.parse_args(); pathlib.Path(a.out).mkdir(parents=True, exist_ok=True); errs = []
    for f in a.files: errs += process(f, a.out, a.check)
    for e in errs: print("inject:", e, file=sys.stderr)
    print(f"inject: {len(a.files)} arquivo(s) → {a.out}; {len(errs)} erro(s)")
    sys.exit(1 if errs else 0)
