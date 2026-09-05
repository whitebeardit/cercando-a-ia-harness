#!/usr/bin/env python3
"""Gate de figuras: toda imagem referenciada em book/*.md existe, é PNG com largura >= MIN_W px
(300 DPI na mancha de 5,5") e tem proveniência registrada em assets/figuras/README.md.
Figuras usadas no PDF de impressão devem ter irmã .svg (vetor) — aviso, não erro."""
import re, sys, pathlib
try:
    from PIL import Image
except ImportError:
    print("check-figures: PIL ausente (pip install pillow)"); sys.exit(1)

ROOT = pathlib.Path(__file__).resolve().parents[1]
MIN_W = 1650
readme = (ROOT / "assets/figuras/README.md").read_text(encoding="utf-8") if (ROOT / "assets/figuras/README.md").exists() else ""
errors, warns, seen = [], [], set()
for md in sorted((ROOT / "book").glob("*.md")):
    for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
        src = m.group(1)
        if src in seen: continue
        seen.add(src); p = ROOT / src
        if not p.exists(): errors.append(f"{md.name}: {src} não existe"); continue
        if p.suffix.lower() != ".png": errors.append(f"{md.name}: {src} deve ser .png (o print troca por .svg via filtro)"); continue
        w, h = Image.open(p).size
        if w < MIN_W: errors.append(f"{md.name}: {src} tem {w}px de largura (< {MIN_W}px = 300 DPI em 5,5\")")
        if not p.with_suffix(".svg").exists(): warns.append(f"{src}: sem .svg irmão — o PDF usará o PNG")
        if p.stem not in readme: errors.append(f"{src}: sem entrada de proveniência em assets/figuras/README.md")
for w in warns: print(f"check-figures: aviso — {w}")
for e in errors: print(f"check-figures: ERRO — {e}")
print(f"check-figures: {len(errors)} erro(s), {len(seen)} figura(s)")
sys.exit(1 if errors else 0)
