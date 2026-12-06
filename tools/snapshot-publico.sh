#!/usr/bin/env bash
# Recria o branch `publico`: o HARNESS do livro, a partir da árvore de HEAD — sem o texto, sem figuras e capa,
# sem o material do cliente, sem os registros de revisão que citam a prosa, sem os documentos nominais e sem o CI —
# num commit encadeado ao snapshot anterior, com a identidade de publicação. E SE VERIFICA, inclusive na situação
# do leitor (sem a blocklist do autor).
#
# Decisões do fundador (05/09/2026, AD-023 e AD-024): o livro é vendido; o que vai a público é o ferramental que o
# constrói e o exemplo de aplicação do kit — em `whitebeardit/cercando-a-ia-harness`. O repositório de construção
# (`cercando-a-ia-livro`) versionou, no começo, caminhos locais e documentos com nomes reais; reescrever o histórico
# não é seguro, então o repositório público nasce daqui, sem histórico.
#
# Uso: bash tools/snapshot-publico.sh          (árvore de trabalho limpa; não faz push)
# Publicar: git push <remoto-publico> publico:main   — NUNCA main, livro/m4a nem as tags.
# Identidade dos commits da linha: `git config publico.email <e-mail>` e `git config publico.name <nome>` (locais,
# nunca versionados — o hook de nomes barra e-mail em script). Sem eles o script para.
# REINÍCIO DA LINHA: os snapshots anteriores a 05/09/2026 carregam o texto inteiro. Antes de abrir o repositório:
# `git branch -D publico`, este script (commit sem pai) e o repositório de publicação novo — `--force` é proibido aqui.
# O aviso no fim conta quantos snapshots da linha ainda levam `book/`.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -z "$(git status --porcelain)" ] || { echo "snapshot: árvore suja — commite antes" >&2; exit 1; }
[ -f .private/blocklist.txt ] || { echo "snapshot: sem .private/blocklist.txt para verificar" >&2; exit 1; }
EMAIL=$(git config --get publico.email || true); NOME=$(git config --get publico.name || true)
[ -n "$EMAIL" ] && [ -n "$NOME" ] || { echo "snapshot: defina a identidade da linha pública: git config publico.email <e-mail>; git config publico.name <nome>" >&2; exit 1; }

# O que NÃO vai. Prefixo (termina em "/") = diretório inteiro; arquivo = caminho exato; glob = padrão sobre o caminho.
# Conteúdo do livro: texto, figuras, capa, sumário, inventário de casos, glossário bruto, anexos de referência.
# Material do cliente: trechos sanitizados do serviço real e as capturas que nascem deles; o mapa serviço → capítulos.
# Registros de revisão: context (a tese verbatim), design, tasks, validation e leitor-teste citam a prosa e o cliente;
# a spec (EARS, sem prosa), o STATE e as LESSONS ficam. Nominais: docs/autorizacoes, salvo o README e a allowlist
# (identificadores autorizados — o hook de nomes precisa dela); os números aprovados são de incidentes do cliente.
# CI: constrói o livro, então precisa do texto. Planos de sessão: rascunho.
PRIVADOS_PREFIXOS=(book/ audio/ assets/figuras/ assets/capa/ assets/des/ docs/anexos/ .github/workflows/ .specs/plans/)   # audio/: falas do roteiro de narração são texto do livro (06/12/2026)
AUTORIZACOES_PUBLICAS=(README.md allowlist.txt)
PRIVADOS_ARQUIVOS=(docs/mapa-des-livro.md docs/inventario-casos.md docs/sumario.md docs/glossario-bruto.md)
PRIVADOS_GLOBS=('assets/saidas/des-*.txt' '.specs/features/*/context.md' '.specs/features/*/design.md'
                '.specs/features/*/tasks.md' '.specs/features/*/validation.md' '.specs/features/*/leitor-teste*.md')
privado() {  # $1 = caminho versionado → 0 se fica fora do snapshot
  local f="$1" p a g k
  case "$f" in docs/autorizacoes/*) for k in "${AUTORIZACOES_PUBLICAS[@]}"; do [ "$f" = "docs/autorizacoes/$k" ] && return 1; done; return 0 ;; esac
  for p in "${PRIVADOS_PREFIXOS[@]}"; do case "$f" in "$p"*) return 0 ;; esac; done
  for a in "${PRIVADOS_ARQUIVOS[@]}"; do [ "$f" = "$a" ] && return 0; done
  for g in "${PRIVADOS_GLOBS[@]}"; do case "$f" in $g) return 0 ;; esac; done
  return 1
}
mapfile -t PRIVADOS < <(git ls-tree -r --name-only HEAD | while read -r f; do privado "$f" && echo "$f"; done)
[ "${#PRIVADOS[@]}" -gt 0 ] || { echo "snapshot: a lista de privados ficou vazia — o texto iria junto" >&2; exit 1; }

export GIT_INDEX_FILE="$(mktemp)"
git read-tree HEAD
git rm -q --cached "${PRIVADOS[@]}"
TREE=$(git write-tree); rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
# O snapshot anterior é o PAI do novo: o branch público é uma linha de árvores limpas e o push é sempre
# fast-forward. Atualizar uma linha reiniciada exigiria --force, que este repositório proíbe: reiniciar é
# apagar o branch local e publicar num repositório novo.
PAI=(); ANTERIOR=$(git rev-parse -q --verify publico 2>/dev/null || true); [ -n "$ANTERIOR" ] && PAI=(-p "$ANTERIOR")
C=$(GIT_AUTHOR_NAME="$NOME" GIT_AUTHOR_EMAIL="$EMAIL" GIT_COMMITTER_NAME="$NOME" GIT_COMMITTER_EMAIL="$EMAIL" \
  git commit-tree "$TREE" "${PAI[@]}" -m "Cercando a IA — harness do livro (snapshot público)

O ferramental com que o livro é construído e o exemplo de aplicação do kit: gates
em script, hooks e agentes, a spec de cada capítulo, decisões e lições, capturas
reais do kit na ref fixada, catálogo de plugins, guia do leitor. O texto, as
figuras e a capa não estão aqui: o livro é vendido (AD-023 e AD-024, 05/09/2026).

Sem histórico de propósito: o repositório privado de construção versionou, no
começo, caminhos locais e documentos com nomes reais. Este commit nasce da
árvore de $(git rev-parse --short HEAD), sem ${#PRIVADOS[@]} arquivos privados.")
git branch -f publico "$C"

BL=$(grep -v '^\s*#' .private/blocklist.txt | grep -v '^\s*$' | paste -sd'|' -)
falhas=0
chk() { printf '  %-46s %s\n' "$1" "$2"; [ "$2" = "0" ] || [ "$2" = "ok" ] || falhas=$((falhas+1)); }
chk "blocklist em todo o histórico público" "$(for c in $(git rev-list publico); do git grep -c -i -E -e "$BL" "$c" -- . 2>/dev/null; done | wc -l)"
chk "blocklist na mensagem"                       "$(git log publico --format=%B | grep -c -i -E -- "$BL" || true)"
chk "/home/<usuário>/ em todo o histórico"        "$(for c in $(git rev-list publico); do git grep -c -E '/home/[a-z]+/' "$c" -- . 2>/dev/null; done | wc -l)"
# `~/…` também é caminho de máquina. Isenção nominal: a medição do cap. 14 (livro-agents-root.txt, e o bloco do
# capture-tree.sh que a produz) lê o disco do autor por construção — AD-018 — e o painel diz isso.
RX_CASA='(^|[^A-Za-z0-9_])~/(DEV|kit)/|~/\.claude/(plugins|plans)/|\$HOME/(DEV|OBSIDIAN)'
chk "~/DEV, ~/kit, ~/.claude/… em todo o histórico" "$(for c in $(git rev-list publico); do git grep -c -E "$RX_CASA" "$c" -- . ':(exclude)assets/saidas/livro-agents-root.txt' ':(exclude)tools/capture-tree.sh' 2>/dev/null; done | wc -l)"
if [ -f .private/des.path ]; then
  seg1=$(tail -1 .private/des.path | awk -F/ '{print $NF}')
  chk "nome real do repo (todo o histórico)" "$(for c in $(git rev-list publico); do git grep -c -F -- "$seg1" "$c" -- . 2>/dev/null; done | wc -l)"
fi
chk "identidade dos commits (autor e committer)" "$(git log publico --format='%ae%n%ce' | grep -v -c -F -x "$EMAIL" || true)"
# nada da lista de privados pode estar na árvore do snapshot — conferido pela mesma função que a montou
chk "conteúdo privado na árvore publico"          "$(git ls-tree -r --name-only publico | while read -r f; do privado "$f" && echo "$f"; done | wc -l)"
chk "texto (book/) na árvore publico"             "$(git ls-tree -r --name-only publico | grep -c '^book/' || true)"
chk "registros de revisão na árvore publico"      "$(git ls-tree -r --name-only publico | grep -c -E '^\.specs/features/[^/]+/(context|design|tasks|validation|leitor-teste)' || true)"
chk "repositório de construção no settings.json"  "$(git show publico:.claude/settings.json | grep -c 'cercando-a-ia-livro' || true)"
for f in README.md NOTICE.md LICENSE AGENTS.md Makefile book.yaml docs/guia-do-leitor.md docs/errata.md docs/referencias.md \
         docs/autorizacoes/allowlist.txt .github/ISSUE_TEMPLATE/errata.yml .claude-plugin/marketplace.json \
         .claude/settings.json tools/check-capturas.py tools/sync-codex.py .specs/STATE.md .specs/LESSONS.md; do
  git cat-file -e "publico:$f" 2>/dev/null && chk "presente $f" ok || chk "FALTA $f" 1
done
git show publico:.claude/settings.json | grep -q 'cercando-a-ia-harness' && chk "catálogo aponta o harness" ok || chk "catálogo aponta o harness" 1

# O harness tem de funcionar sem o texto — e o hook de nomes tem de dizer a verdade sem a blocklist do autor.
WT="$(mktemp -d)"; git worktree add -q "$WT" publico
ARQS=$(cd "$WT" && git ls-files | grep -v -E '^(assets/fonts/|tools/bin/|docs/autorizacoes/)')
# (i) a situação do leitor: sem .private
ERR="$(mktemp)"
( cd "$WT" && bash .claude/hooks/check-forbidden-names.sh --files $ARQS >/dev/null 2>"$ERR" ) && grep -q 'AVISO' "$ERR" \
  && chk "hook sem blocklist: árvore limpa + AVISO" ok || chk "hook sem blocklist: árvore limpa + AVISO" 1
C12="123456789"
( cd "$WT" && printf 'conta %s012' "$C12" | bash .claude/hooks/check-forbidden-names.sh --text >/dev/null 2>&1 ) \
  && chk "hook sem blocklist: doze dígitos barrados" 1 || chk "hook sem blocklist: doze dígitos barrados" ok
mkdir -p "$WT/.private"; echo "ACME-Exemplo" > "$WT/.private/blocklist.txt"; echo "cliente ACME-Exemplo" > "$WT/plantado.md"
( cd "$WT" && bash .claude/hooks/check-forbidden-names.sh --files plantado.md >/dev/null 2>"$ERR" ) \
  && chk "hook com blocklist de amostra: nome barrado" 1 || { grep -q 'AVISO' "$ERR" && chk "hook com blocklist de amostra: nome barrado" 1 || chk "hook com blocklist de amostra: nome barrado" ok; }
rm -f "$WT/plantado.md" "$ERR"; rm -rf "$WT/.private"
# (ii) com a blocklist do autor
ln -s "$PWD/.private" "$WT/.private"
( cd "$WT" && bash .claude/hooks/check-forbidden-names.sh --files $ARQS >/dev/null 2>&1 ) && chk "hook com a blocklist do autor" ok || chk "hook com a blocklist do autor" 1
( cd "$WT" && make harness-check >/dev/null 2>&1 ) && chk "make harness-check no snapshot" ok || chk "make harness-check no snapshot" 1
( cd "$WT" && make check >/dev/null 2>"$WT/.check.err" ) && chk "make check no snapshot PARA com a frase" 1 \
  || { grep -q 'harness público' "$WT/.check.err" && chk "make check no snapshot PARA com a frase" ok || chk "make check no snapshot PARA com a frase" 1; }
( cd "$WT" && for h in .codex/hooks/*.sh; do grep -q 'exec bash .*\.claude/hooks/' "$h" || exit 1; done && diff -q .claude/skills/chapter-intake/SKILL.md .agents/skills/chapter-intake/SKILL.md >/dev/null && diff -q .claude/skills/case-sanitizer/SKILL.md .agents/skills/case-sanitizer/SKILL.md >/dev/null ) \
  && chk "paridade Codex (wrappers e skills)" ok || chk "paridade Codex (wrappers e skills)" 1
git worktree remove --force "$WT"

echo
echo "publico = $(git rev-parse --short publico) (árvore de $(git rev-parse --short HEAD), $(git ls-tree -r --name-only publico | wc -l) arquivos, ${#PRIVADOS[@]} privados fora, $(git rev-list --count publico) snapshot(s) na linha, identidade $NOME)"
COM_TEXTO=$(for c in $(git rev-list publico); do [ -n "$(git ls-tree -r --name-only "$c" -- book/)" ] && echo "$c" || true; done | wc -l)  # `|| true`: numa linha só de harness o laço terminava em 1 e o pipefail matava o script antes do veredito
[ "$COM_TEXTO" -eq 0 ] || echo "snapshot: AVISO — $COM_TEXTO snapshot(s) anteriores da linha ainda carregam book/. Reinicie a linha antes de tornar o repositório público (cabeçalho deste script)." >&2
if [ "$falhas" -eq 0 ]; then echo "snapshot: LIMPO. Publicar: git push <remoto-publico> publico:main"; else echo "snapshot: $falhas verificação(ões) falharam — NÃO publique" >&2; exit 1; fi
