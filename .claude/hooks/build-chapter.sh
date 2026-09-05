#!/usr/bin/env bash
# PostToolUse (Edit|Write): ao salvar book/NN-*.md, resolve diretivas e roda os checks do capítulo. Nunca trava o turno; devolve violações no stderr.
input=$(cat); f=$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("file_path",""))' 2>/dev/null)
case "$f" in */book/*.md) ;; *) exit 0 ;; esac
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$ROOT" || exit 0
mkdir -p build/md
out=$( { python3 tools/inject.py --check "$f" -o build/md && python3 tools/check-evidence.py "$f" && python3 tools/check-forbidden-words.py "$f" && python3 tools/check-code-width.py "build/md/$(basename "$f")"; } 2>&1 )
rc=$?
if [ $rc -ne 0 ]; then echo "[livro] capítulo com violações — corrija antes de seguir:"; echo "$out" | tail -8; fi >&2
exit 0
