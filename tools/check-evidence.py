#!/usr/bin/env python3
"""Caixas .caso-real: exigem caso=, classe=, fonte=, sanitizado=sim, autorizacao=; número (US$, R$, %) dentro da caixa exige aprovado=<data>."""
import re, sys, pathlib
BOX = re.compile(r"^:::\s*\{\.caso-real([^}]*)\}\s*$(.*?)^:::\s*$", re.M | re.S)
errs = 0
for f in sys.argv[1:]:
    text = pathlib.Path(f).read_text(encoding="utf-8")
    for m in BOX.finditer(text):
        attrs = dict(re.findall(r"(\w+)=\"?([^\"\s}]+)\"?", m.group(1))); body = m.group(2)
        for k in ("caso", "classe", "fonte", "sanitizado", "autorizacao"):
            if k not in attrs: print(f"{f}: caso-real sem `{k}=`"); errs += 1
        if attrs.get("sanitizado") not in ("sim",): print(f"{f}: caso {attrs.get('caso')} sanitizado≠sim"); errs += 1
        if re.search(r"(US\$|R\$|\d+\s?%|\d{1,3}(\.\d{3})+)", body) and attrs.get("aprovado", "—") in ("—", "-", ""):
            print(f"{f}: caso {attrs.get('caso')} tem número sem aprovado="); errs += 1
        if attrs.get("classe") in ("B", "C") and "fonte" in attrs and not re.search(r"\d{4}", attrs["fonte"]): print(f"{f}: caso {attrs.get('caso')} classe {attrs['classe']} sem data na fonte"); errs += 1
print(f"check-evidence: {errs} erro(s)"); sys.exit(1 if errs else 0)
