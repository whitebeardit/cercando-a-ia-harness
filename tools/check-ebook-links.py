#!/usr/bin/env python3
"""Links do e-book (AD-056, 12/11/2026): todo painel do build/md/ com link para o harness aponta para um arquivo que
está no snapshot público (branch `publico`). Um link para arquivo que o snapshot exclui seria 404 no Kindle do
leitor, ou pior, um caminho que diz que existe um material privado. Os links do kit já nascem de `git show` na tag
fixada (tools/inject.py), então não precisam de conferência aqui.
Sem a branch `publico` local (CI, clone novo), o gate avisa e passa."""
import re, sys, glob, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
RX = re.compile(r'link="https://whitebeard\.dev/book/harness/([^"#?]+)')
fontes = {}
for f in sorted(glob.glob(str(ROOT / "build/md/*.md"))):
    for p in RX.findall(pathlib.Path(f).read_text(encoding="utf-8")): fontes.setdefault(p, pathlib.Path(f).name)
arvore = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", "publico"], capture_output=True, text=True)
if arvore.returncode != 0:
    print(f"check-ebook-links: AVISO — sem a branch `publico` local; {len(fontes)} link(s) do harness sem conferência")
    sys.exit(0)
publicos = set(arvore.stdout.split())
erros = [f"{cap}: link para `{p}`, que não está no snapshot público" for p, cap in sorted(fontes.items()) if p not in publicos]
for e in erros: print("check-ebook-links:", e, file=sys.stderr)
print(f"check-ebook-links: {len(fontes)} arquivo(s) do harness com link; {len(erros)} erro(s)")
sys.exit(1 if erros else 0)
