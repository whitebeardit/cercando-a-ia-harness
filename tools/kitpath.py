#!/usr/bin/env python3
"""Resolve onde está o clone do kit — a ÚNICA fonte para inject.py, capture-tree.sh e afins.

Ordem: variável KIT_PATH → `kit.path` do book.yaml → se isso for um arquivo (ponteiro gitignorado,
como `.private/kit.path`), o conteúdo dele. O caminho absoluto da máquina do autor nunca entra no
git: foi assim que o primeiro commit deste repositório versionou o caminho do clone de um cliente.

Uso: python3 tools/kitpath.py   (imprime o caminho)   ·   from kitpath import kit_path
"""
import os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def kit_path():
    if os.environ.get("KIT_PATH"):
        return os.environ["KIT_PATH"]
    y = (ROOT / "book.yaml").read_text(encoding="utf-8")
    m = re.search(r"^kit:\n(?:.*\n)*?\s+path:\s*\"?([^\"\n#]+?)\"?\s*(?:#.*)?$", y, re.M)
    if not m:
        sys.exit("kitpath: book.yaml sem kit.path")
    p = ROOT / m.group(1).strip()
    if p.is_file():                      # ponteiro: uma linha com o caminho real
        return p.read_text(encoding="utf-8").strip()
    return str(p) if not m.group(1).startswith("/") else m.group(1)


if __name__ == "__main__":
    print(kit_path())
