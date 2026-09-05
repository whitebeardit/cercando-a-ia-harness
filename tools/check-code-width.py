#!/usr/bin/env python3
import sys, pathlib, re
MAX = 88; errs = 0
for f in sys.argv[1:]:
    inblk = False; prose = False; painel = False; livre = False; livres = 0
    # dentro de ::: {.documento} o código embrulha (pre-wrap): não conta. E `largura: livre` na
    # diretiva é exceção do autor, para arquivo cuja linha é o que é — fica CONTADA, não escondida.
    for n, l in enumerate(pathlib.Path(f).read_text(encoding="utf-8").splitlines(), 1):
        if l.startswith("::: {.documento"): painel = True; continue
        if painel and l.strip() == ":::": painel = False; continue
        if l.strip() == "<!-- largura: livre -->": livre = True; continue
        if l.startswith("```"):
            inblk = not inblk; prose = inblk and l.strip("`").strip().lower() in ("markdown", "md", "text", "txt", ""); continue
        if inblk and not prose and not painel and len(l) > MAX:
            if livre: livres += 1; continue
            print(f"{f}:{n}: {len(l)} colunas (> {MAX})"); errs += 1
    if livres: print(f"check-code-width: {f}: {livres} linha(s) acima de {MAX} com `largura: livre`",
                     file=sys.stderr)
print(f"check-code-width: {errs} erro(s)"); sys.exit(1 if errs else 0)
