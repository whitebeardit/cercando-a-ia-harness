#!/usr/bin/env python3
import re, sys, pathlib
WORDS = ["nos dias de hoje","cada vez mais","é importante destacar","nesse contexto","com foco em resultados","soluções inovadoras","transformação digital","gerar valor",
         "isso vai mudar tudo","ninguém está falando disso","o segredo","você está fazendo tudo errado","a ia vai substituir","revolucionário","disruptivo","potencialize","jornada","o futuro chegou","```mermaid"]
errs = 0
for f in sys.argv[1:]:
    t = pathlib.Path(f).read_text(encoding="utf-8").lower()
    for w in WORDS:
        for m in re.finditer(re.escape(w), t): print(f"{f}:{t[:m.start()].count(chr(10))+1}: proibido: {w}"); errs += 1
print(f"check-forbidden-words: {errs} erro(s)"); sys.exit(1 if errs else 0)
