#!/usr/bin/env python3
"""Gera assets/des/<path> sanitizado a partir do clone do serviço real (book.yaml › des) para os artefatos listados
em docs/mapa-des-livro.md. Aplica o mapa privado (.private/des-map.json) e regexes de identificadores; falha se sobrar
termo da blocklist. Uso: sanitize-des.py --map .private/des-map.json --manifest docs/mapa-des-livro.md --out assets/des"""
import re, sys, json, pathlib, argparse, subprocess, datetime
ROOT = pathlib.Path(__file__).resolve().parent.parent
y = (ROOT/"book.yaml").read_text(encoding="utf-8")
des_path = re.search(r"^des:\n(?:.*\n)*?\s+path:\s*\"?([^\"\n]+)\"?", y, re.M).group(1)
if des_path.endswith("des.path"): des_path = (ROOT/des_path).read_text(encoding="utf-8").strip()
des_ref = re.search(r"^des:\n(?:.*\n)*?\s+ref:\s*\"?([^\"\n]+)\"?", y, re.M).group(1)
ap = argparse.ArgumentParser(); ap.add_argument("--map", required=True); ap.add_argument("--manifest", required=True); ap.add_argument("--out", required=True); ap.add_argument("--only", nargs="*")
a = ap.parse_args()
mapping = json.loads(pathlib.Path(a.map).read_text(encoding="utf-8")) if pathlib.Path(a.map).exists() else {}
bl = [l.strip() for l in (ROOT/".private/blocklist.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")] if (ROOT/".private/blocklist.txt").exists() else []
REGEX = [(r"\b\d{12}\b", "<conta>"), (r"arn:aws:[A-Za-z0-9:/_.-]+", "<arn>"), (r"[a-z0-9.-]+\.amazonaws\.com", "<host-aws>"),
         (r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "<ip>"), (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}", "<email>"),
         (r"https?://github\.com/[A-Za-z0-9_.-]+/", "https://github.com/<org>/"),
         (r"\b[a-z0-9-]+(\.[a-z0-9-]+)*\.com\.br\b", "<host>"), (r"\b[a-z0-9-]+\.(internal|local)\b", "<host>"),
         # ferramenta interna citada ao lado do Tempo num comentário de shell ("Tempo/<SIGLA>"): fica só o Tempo. A
         # regra não escreve a sigla, porque este script vai no snapshot público (27/11/2026, cap. 12, lote de voz).
         (r"\bTempo/[A-Z]{4,}\b", "Tempo")]
def documento_valido(n):
    """CPF (11) / CNPJ (14) com dígitos verificadores corretos. Número com FORMA de documento e dígitos válidos não vai
    para cópia sanitizada: pode ser de alguém, mesmo quando o original o chama de teste (AD-036, 09/09/2026)."""
    if len(n) == 11:
        if n == n[0] * 11: return False
        for k in (9, 10):
            d = (sum(int(n[i]) * ((k + 1) - i) for i in range(k)) * 10) % 11 % 10
            if d != int(n[k]): return False
        return True
    if len(n) == 14:
        if n == n[0] * 14: return False
        p1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        for pesos, pos in ((p1, 12), ([6] + p1, 13)):
            r = sum(int(n[i]) * pesos[i] for i in range(pos)) % 11
            if (0 if r < 2 else 11 - r) != int(n[pos]): return False
        return True
    return False
def mascara_documentos(text):
    return re.sub(r"\b(\d{11}|\d{14})\b", lambda m: "<documento>" if documento_valido(m.group(1)) else m.group(1), text)
def sanitize(text):
    for k in sorted(mapping, key=len, reverse=True):
        if " " in k:  # chave de várias palavras pode atravessar uma quebra de linha no original: a troca preserva a quebra
            pat = r"\s+".join(re.escape(w) for w in k.split())
            def _troca(m, rep=mapping[k]):
                s = m.group(0)
                if "\n" not in s: return rep
                # sem isto a substituição juntava duas linhas e a cópia sanitizada ficava com uma linha a menos que o original
                words = rep.split(" ")
                if len(words) < 2: return rep + "\n"
                cut = max(1, min(len(words) - 1, round(s.index("\n") / len(s) * len(words))))
                return " ".join(words[:cut]) + "\n" + " ".join(words[cut:])
            text = re.sub(pat, _troca, text)
        else:  # chave de uma palavra: fronteira de palavra dos dois lados — senão "DES" casa dentro de "design"
            pre = r"(?<![A-Za-z0-9_])" if re.match(r"\w", k) else ""
            pos = r"(?![A-Za-z0-9_])" if re.search(r"\w$", k) else ""
            text = re.sub(pre + re.escape(k) + pos, mapping[k], text, flags=re.I)
    text = mascara_documentos(text)
    for pat, rep in REGEX: text = re.sub(pat, rep, text)
    return text
def reverse_map(path, mapping):
    """manifesto guarda nomes sanitizados; tenta as chaves reais candidatas e devolve a primeira que existe no clone"""
    cands = [path]
    for k, v in mapping.items():
        vv = v.lower().replace(' ', '-')
        if vv and vv in path:
            for kk in (k, k.lower().replace(' ', '-'), k.lower()):
                cands.append(path.replace(vv, kk))
    for c in cands:
        ok = subprocess.run(["git", "-C", des_path, "cat-file", "-e", f"{des_ref}:{c.rstrip('/')}"], capture_output=True).returncode == 0
        if ok: return c
    return path
rows = re.findall(r"^\|\s*`([^`]+)`", pathlib.Path(a.manifest).read_text(encoding="utf-8"), re.M)
# a árvore lista o nome real de cada arquivo; os que o livro cita entram com o nome sanitizado do manifesto — sem isto
# o runbook saía como <host> na árvore de docs/ enquanto o arquivo em si tinha nome legível (14/10/2026, detector cap. 02)
basemap = {}
for spec in rows:
    p = spec.split(" (")[0].strip()
    if p.endswith("/"): continue
    s = reverse_map(p, mapping)
    if s != p: basemap[s.split("/")[-1]] = p.split("/")[-1]
out_dir = pathlib.Path(a.out); out_dir.mkdir(parents=True, exist_ok=True); bad = 0; done = 0
for spec in rows:
    path = spec.split(" (")[0].strip()
    if a.only and path not in a.only: continue
    src = reverse_map(path, mapping)  # manifesto guarda o nome sanitizado; o clone tem o real
    if path.endswith("/"):  # árvore (um nível, com marcação de pastas)
        r = subprocess.run(["git", "-C", des_path, "ls-tree", des_ref, src], capture_output=True, text=True)
        entries = []
        for l in r.stdout.splitlines():
            meta_, name = l.split("\t", 1); kind = meta_.split()[1]
            base = name.split("/")[-1]
            entries.append(basemap.get(base, base) + ("/" if kind == "tree" else ""))
        body = "\n".join(sorted(entries, key=lambda x: (not x.endswith("/"), x.lower())))
        target = out_dir / (sanitize(path).strip("/").replace("/", "_") + ".tree.txt")
    else:
        r = subprocess.run(["git", "-C", des_path, "show", f"{des_ref}:{src}"], capture_output=True, text=True)
        if r.returncode != 0: print("sanitize: ausente:", path, file=sys.stderr); bad += 1; continue
        body = r.stdout; target = out_dir / sanitize(path)
    body = sanitize(body)
    hits = [t for t in bl if re.search(r"\s+".join(re.escape(w) for w in t.split()) if " " in t else re.escape(t), body, re.I)]
    if hits: print(f"sanitize: FALHA {path}: sobrou {hits}", file=sys.stderr); bad += 1; continue
    target.parent.mkdir(parents=True, exist_ok=True)
    header = f"<!-- sanitizado de {sanitize(path)} @ {des_ref} em {datetime.date.today()} — serviço real (cliente anônimo); ver docs/autorizacoes/ -->\n"
    target.write_text(header + body, encoding="utf-8"); done += 1; print("sanitize: ok", target)
print(f"sanitize: {done} ok, {bad} falha(s)"); sys.exit(1 if bad else 0)
