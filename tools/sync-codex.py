#!/usr/bin/env python3
"""Gera `.codex/agents/<nome>.toml` a partir de `.claude/agents/<nome>.md` — o `.md` é a fonte.

Os três agentes existiam em duas cópias escritas à mão e divergiram (o book-reviewer do Codex tinha 20 linhas,
o do Claude 25). Chaves do TOML: `name`, `description` (front matter) e `developer_instructions` (o corpo).

Uso: python3 tools/sync-codex.py            (escreve)
     python3 tools/sync-codex.py --check    (só compara; exit 1 se algum TOML estiver defasado)"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
def toml_de(md: pathlib.Path) -> str:
    text = md.read_text(encoding="utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not m: raise SystemExit(f"sync-codex: {md} sem front matter")
    fm = dict(l.split(":", 1) for l in m.group(1).splitlines() if ":" in l)
    name = fm["name"].strip(); desc = fm["description"].strip()
    body = m.group(2).strip("\n").replace("\\", "\\\\").replace('"""', '""\\"')
    return f'name = "{name}"\ndescription = {json.dumps(desc, ensure_ascii=False)}\ndeveloper_instructions = """\n{body}"""\n'
check = "--check" in sys.argv; defasados = 0
for md in sorted((ROOT / ".claude/agents").glob("*.md")):
    alvo = ROOT / ".codex/agents" / (md.stem + ".toml"); novo = toml_de(md)
    atual = alvo.read_text(encoding="utf-8") if alvo.exists() else ""
    if atual != novo:
        defasados += 1
        if check: print(f"sync-codex: {alvo.relative_to(ROOT)} defasado em relação a {md.relative_to(ROOT)}")
        else: alvo.write_text(novo, encoding="utf-8"); print(f"sync-codex: {alvo.relative_to(ROOT)} regerado")
print(f"sync-codex: {defasados} defasado(s)" if check else f"sync-codex: {defasados} regerado(s)")
sys.exit(1 if (check and defasados) else 0)
