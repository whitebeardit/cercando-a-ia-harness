#!/usr/bin/env bash
# Espelho para o Codex: o hook de verdade é .claude/hooks/check-forbidden-names.sh. Wrapper para não divergir de novo
# (os dois já divergiram: o -n colado e a isenção da captura só existiam do lado do Claude).
exec bash "$(dirname "${BASH_SOURCE[0]}")/../../.claude/hooks/check-forbidden-names.sh" "$@"
