#!/usr/bin/env bash
# PreToolUse (Bash): se o comando é `git commit`, roda os checks nos arquivos staged antes de deixar commitar.
input=$(cat); cmd=$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null)
# --no-verify primeiro: a ordem antiga casava `git commit` antes, e `git commit --no-verify`
# passava direto — o comando que o Never mais precisa barrar era o único que escapava.
case "$cmd" in *"--no-verify"*) echo "BLOQUEADO (livro): --no-verify" >&2; exit 2 ;; esac
case "$cmd" in *"git commit"*) ;; *) exit 0 ;; esac
case " $cmd " in *" -n "*|*" -n"[a-zA-Z]*|*" -"[a-zA-Z]n*|*" -"[a-zA-Z][a-zA-Z]n*) echo "BLOQUEADO (livro): -n é --no-verify" >&2; exit 2 ;; esac
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; cd "$ROOT" || exit 0
staged=$(git diff --cached --name-only --diff-filter=ACM | grep -E '^(book/|assets/des/|assets/saidas/)' || true)
[ -z "$staged" ] && exit 0
bash .claude/hooks/check-forbidden-names.sh --files $staged || exit 2
python3 tools/check-evidence.py $(echo "$staged" | grep '^book/' || true) || exit 2
python3 tools/check-forbidden-words.py $(echo "$staged" | grep '^book/' || true) || exit 2
exit 0
