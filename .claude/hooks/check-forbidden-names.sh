#!/usr/bin/env bash
# Bloqueia nomes de cliente/provedor/pessoa (blocklist em .private/, fora do git), contas AWS, ARNs, hosts, IPs e e-mails.
# Conta AWS = doze dígitos que não continuam um número: "-53.119298806316" numa coordenada de SVG gerado pelo mermaid
# não é conta (falso positivo de 08/09/2026, figura do cap. 02); nem doze dígitos colados numa letra (código de catálogo).
# Uso: (hook PreToolUse Edit|Write — lê JSON no stdin) | --files <arquivos…> (CI/pre-commit) | --text (stdin texto)
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"; BL="$ROOT/.private/blocklist.txt"; AL="$ROOT/docs/autorizacoes/allowlist.txt"
# Sem a blocklist, a camada de NOMES some em silêncio (exit 0): quem copia o hook precisa saber que só as regras
# genéricas estão valendo. O aviso vai para stderr uma vez por execução e não muda o código de saída.
[ -f "$BL" ] || echo "AVISO (check-forbidden-names): sem .private/blocklist.txt — só as regras genéricas estão ativas (conta de doze dígitos, ARN, host da nuvem, IP, e-mail); nomes de cliente, provedor, produto e pessoa NÃO são verificados. Para ligar essa camada: um termo por linha em .private/blocklist.txt (pasta ignorada pelo git)." >&2
strip_allowed() { if [ -f "$AL" ]; then local a; a=$(grep -v '^\s*#' "$AL" | grep -v '^\s*$' | sed 's/[][\.*^$/]/\\&/g' | paste -sd'|' -); [ -n "$a" ] && sed -E "s/($a)/<permitido>/g" || cat; else cat; fi; }
check_text() { # $1 rótulo; texto no stdin; devolve 1 se violar
  local label="$1" text; text=$(cat | tr -d '\000' | strip_allowed)
  local viol=""
  if [ -f "$BL" ]; then
    local terms; terms=$(grep -v '^\s*#' "$BL" | grep -v '^\s*$' | sed 's/[][\.*^$/]/\\&/g; s/ /[[:space:]]+/g' | paste -sd'|' -)
    local norm; norm=$(printf '%s' "$text" | tr '\n' ' ')
    [ -n "$terms" ] && viol+=$(printf '%s' "$norm" | grep -i -o -E -- "$terms" | head -3 | tr '\n' ' ')
  fi
  viol+=$(printf '%s' "$text" | grep -n -o -E '(^|[^0-9A-Za-z.])[0-9]{12}([^0-9A-Za-z]|$)|arn:aws:[a-z0-9-]+|[a-z0-9.-]+\.amazonaws\.com|\b([0-9]{1,3}\.){3}[0-9]{1,3}\b|[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}' | sed -E 's/^([0-9]+:)[^0-9A-Za-z.]?([0-9]{12})[^0-9A-Za-z]?$/\1\2/' | head -3 | tr '\n' ' ')
  if [ -n "$viol" ]; then echo "BLOQUEADO (livro): identificador proibido em $label → $viol. Sanitize (make des-sync / case-sanitizer) ou registre em docs/autorizacoes/." >&2; return 1; fi
  return 0
}
in_scope() { case "$1" in *"/docs/autorizacoes/"*|*"/.private/"*|*"/build/"*|*"/node_modules/"*) return 1;; *"/book/"*|*"/assets/"*|*"/.specs/"*|*"/docs/"*|*"/tools/"*|*"/.claude/"*) return 0;; *) return 1;; esac; }
# Única isenção: a captura que demonstra este hook (cap. 04) precisa conter o identificador que prova o bloqueio.
rc=0
case "${1:-}" in
  --files) shift; for f in "$@"; do [ -f "$f" ] || continue; case "$f" in *assets/saidas/livro-hook-bloqueio.txt) continue;; esac; case "$f" in *.png|*.jpg|*.jpeg|*.gif|*.woff|*.woff2|*.ttf|*.otf|*.jar|*.pdf|*.epub|*.ico) continue;; esac; check_text "$f" < "$f" || rc=1; done; exit $rc ;;
  --text) check_text "stdin"; exit $? ;;
esac
# modo hook (JSON no stdin) — fail-closed desde 07/09/2026: entrada que o hook não consegue avaliar NEGA a escrita.
# Antes, JSON inválido, `file_path` ausente, caminho relativo sem `./` e python3 ausente passavam em silêncio (exit 0):
# um hook que deixa passar o que não entende é placa, não catraca (cap. 04, caso livro-02).
input=$(cat)
f=$(printf '%s' "$input" | python3 -c 'import sys,json; d=json.load(sys.stdin); t=d.get("tool_input",{}); print(t.get("file_path") or "")' 2>/dev/null) || { echo "BLOQUEADO (livro): o hook de nomes não conseguiu ler a entrada (JSON inválido ou python3 ausente) — escrita negada por precaução." >&2; exit 2; }
[ -z "$f" ] && { echo "BLOQUEADO (livro): entrada sem tool_input.file_path — escrita negada por precaução." >&2; exit 2; }
label="$f"                                                            # a mensagem mostra o caminho como veio (sem caminho de máquina)
case "$f" in /*) ;; ./*) f="$PWD/${f#./}";; *) f="$PWD/$f";; esac   # caminho relativo → absoluto, para o in_scope enxergar a pasta
in_scope "$f" || exit 0
content=$(printf '%s' "$input" | python3 -c 'import sys,json; d=json.load(sys.stdin); t=d.get("tool_input",{}); print(t.get("content") or t.get("new_string") or "")' 2>/dev/null) || { echo "BLOQUEADO (livro): o hook de nomes não conseguiu ler o conteúdo — escrita negada por precaução." >&2; exit 2; }
printf '%s' "$content" | check_text "$label" || exit 2
exit 0
