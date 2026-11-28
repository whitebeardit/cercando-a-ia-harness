#!/usr/bin/env bash
# Captura saídas reais para o livro: árvore e execuções do laboratório Node (kit @ book.yaml › kit.ref), capturas deste repo e do serviço real sanitizado.txt
# A árvore do lab tem 3 níveis, sem node_modules/dist e sem código (o cap. 02 cita pastas e arquivos .md/.json).
set -euo pipefail; cd "$(dirname "$0")/.."

# guarda de procedência (lição L-010): uma captura tem de declarar um commit que CONTÉM o que ela mostra.
# Se o arquivo capturado está modificado e não commitado, o carimbo de HEAD seria mentira — aborta.
sha_de() {  # $1 = arquivo versionado que a captura vai ler
  if ! git diff --quiet HEAD -- "$1" 2>/dev/null; then
    echo "capture-tree: $1 tem mudança não commitada — o carimbo apontaria um commit que não a contém." >&2
    echo "              commite o arquivo antes de capturar (lição L-010)." >&2
    exit 1
  fi
  git rev-parse --short HEAD
}
KIT=$(python3 tools/kitpath.py); REF=$(grep -A3 '^kit:' book.yaml | grep ref | sed 's/.*ref: *"\?\([^"]*\)"\?.*/\1/')
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
# AGENTS.md deste livro (seção Gotchas) — o livro é o terceiro exemplo do cap. 03
# D15 (12/11/2026): o AGENTS.md virou índice e os gotchas foram para .claude/rules/. O cap. 03 mostra a seção "na
# revisão em que este capítulo foi construído", então a captura lê essa revisão (b8827ec, 09/09/2026), não o HEAD.
{ echo "\$ git show b8827ec:AGENTS.md | sed -n '/^## Gotchas/,/^## Onde/p' | head -n -1   # cercando-a-ia-livro, 09/09/2026"; git show b8827ec:AGENTS.md | sed -n '/^## Gotchas/,/^## Onde/p' | head -n -1; } > assets/saidas/livro-agents-md-gotchas.txt
echo "livro-agents-md-gotchas.txt: $(wc -l < assets/saidas/livro-agents-md-gotchas.txt) linhas"
# Intake real do cap. 02 deste livro (tabela DoR, 8 primeiras linhas) — o livro é o terceiro exemplo do cap. 08
{ echo "\$ sed -n '1,8p' .specs/features/002-onde-cada-coisa-vive/context.md   # cercando-a-ia-livro @ $(git rev-parse --short HEAD)"; sed -n '1,8p' .specs/features/002-onde-cada-coisa-vive/context.md; } > assets/saidas/livro-intake-cap02.txt
echo "livro-intake-cap02.txt: $(wc -l < assets/saidas/livro-intake-cap02.txt) linhas"
# Relatório real do revisor deste livro (cap. 08, rodada 2 — Summary) e placar de rodadas por capítulo — cap. 10
# O placar mede RODADAS, não veredito: a heurística antiga procurava '**Overall ✅' e marcava FAIL em todo
# validation.md com outro formato — reprovava capítulo aprovado. Contagem que o gate não sabe fazer não entra.
# Só cabeçalhos com "rodada N" contam (a prosa cita rodadas de OUTROS capítulos), e N pode ter dois dígitos —
# a versão anterior lia "rodada 11" como 1 e contava menções (rodada 5 do 013 virava rodada do 012). Sem cabeçalho
# numerado (o 014 escreve "as duas rodadas"), vale a maior menção no texto.
{ echo "\$ sed -n '/^## Summary/,/^## Gate/p' .specs/features/008-definition-of-ready/validation.md | head -12   # cercando-a-ia-livro @ $(git rev-parse --short HEAD)"; sed -n '/^## Summary/,/^## Gate/p' .specs/features/008-definition-of-ready/validation.md | head -12; } > assets/saidas/livro-validation-cap08.txt
# O laço abaixo roda no shell do leitor, sem pipefail: um grep sem resultado (o 014 não tem cabeçalho numerado)
# não pode derrubar a captura. Aqui, pipefail desligado só neste bloco.
set +o pipefail
{ echo "\$ for f in .specs/features/*/validation.md; do n=\$(grep -i -E '^#+ .*rodada [0-9]+' \$f | grep -o -i -E 'rodada [0-9]+' | grep -o -E '[0-9]+' | sort -n | tail -1); [ -z \"\$n\" ] && n=\$(grep -o -i -E 'rodada [0-9]+' \$f | grep -o -E '[0-9]+' | sort -n | tail -1); echo \"\$f: rodada \$n\"; done   # cercando-a-ia-livro @ $(git rev-parse --short HEAD)"; for f in .specs/features/*/validation.md; do n=$(grep -i -E '^#+ .*rodada [0-9]+' "$f" | grep -o -i -E 'rodada [0-9]+' | grep -o -E '[0-9]+' | sort -n | tail -1); [ -z "$n" ] && n=$(grep -o -i -E 'rodada [0-9]+' "$f" | grep -o -E '[0-9]+' | sort -n | tail -1); echo "$f: rodada $n"; done; } > assets/saidas/livro-rodadas.txt
set -o pipefail
echo "livro-validation-cap08.txt: $(wc -l < assets/saidas/livro-validation-cap08.txt) linhas · livro-rodadas.txt: $(wc -l < assets/saidas/livro-rodadas.txt) linhas"
# Demonstração real do hook de nomes deste livro (modo PreToolUse: JSON no stdin, exit 2 bloqueia) — cap. 04
# a conta fictícia é montada em duas partes para que este script não contenha um identificador de doze dígitos (o hook
# de nomes o barraria no make check); a captura resultante é o único arquivo isento — ver check-forbidden-names.sh
CONTA="123456789"; CONTA="${CONTA}012"
{ echo "\$ printf '{\"tool_input\":{\"file_path\":\"./book/x.md\",\"content\":\"conta ${CONTA}\"}}' | bash .claude/hooks/check-forbidden-names.sh; echo \"exit=\$?\"   # cercando-a-ia-livro @ $(sha_de .claude/hooks/check-forbidden-names.sh)"; rc=0; printf "{\"tool_input\":{\"file_path\":\"./book/x.md\",\"content\":\"conta ${CONTA}\"}}" | bash .claude/hooks/check-forbidden-names.sh 2>&1 || rc=$?; echo "exit=$rc"; } > assets/saidas/livro-hook-bloqueio.txt
echo "livro-hook-bloqueio.txt: $(wc -l < assets/saidas/livro-hook-bloqueio.txt) linhas"

# a árvore de referência de um repositório cercado — apêndice A
# (clona o kit na tag fixada e roda o apply.sh DE VERDADE num diretório vazio; nada é digitado à mão)
# O comando impresso é o executado — programa, argumentos e ORIGEM: o clone vem da URL pública do kit (book.yaml ›
# kit.repo), a mesma que o leitor digita. Até 10/09/2026 o painel imprimia a URL e o script clonava do caminho local,
# e o gate não via (comparava o programa de cada estágio; hoje compara argumentos — revisão externa do apêndice A).
# Nada aqui engole falha: clone, instalador e listagem têm de sair 0, a listagem tem de bater com o que o instalador
# disse ter criado, e a captura só substitui a anterior depois disso. O terceiro comando imprime o commit para o qual
# a tag resolveu: tag é apelido, e apelido se move (cap. 13) — o commit é o que fixa bytes.
{
  URL="$(python3 -c "import re,pathlib;print(re.search(r'repo:\\s*\"([^\"]+)\"',pathlib.Path('book.yaml').read_text()).group(1))")"
  R="$(python3 -c "import re,pathlib;print(re.search(r'ref:\\s*\"([^\"]+)\"',pathlib.Path('book.yaml').read_text()).group(1))")"
  ARV="$TMP/arvore"; mkdir -p "$ARV"
  echo "\$ mkdir alvo && cd alvo   # um diretório vazio; o clone vai para ../kit, ao lado, e o git recusa se ../kit já tiver conteúdo"
  ( cd "$ARV"; mkdir alvo && cd alvo )
  echo "\$ git clone -q --branch $R $URL ../kit   # a tag que o livro fixa"
  ( cd "$ARV/alvo"; git clone -q --branch "$R" "$URL" ../kit 2>"$TMP/clone.err" ) || { echo "capture-tree: o clone do kit falhou:" >&2; cat "$TMP/clone.err" >&2; exit 1; }
  echo "\$ git -C ../kit rev-parse --short HEAD   # o commit para o qual a tag resolveu em $(date +%d/%m/%Y)"
  ( cd "$ARV/alvo"; git -C ../kit rev-parse --short HEAD )
  echo "\$ bash ../kit/apply.sh .   # perfil padrão (Claude Code) · kit @ $R"
  ( cd "$ARV/alvo"; bash ../kit/apply.sh . 2>&1 ) || { echo "capture-tree: o instalador do kit falhou — veja a saída parcial em $TMP/arvore.txt" >&2; cat "$TMP/arvore.txt" >&2; exit 1; }
  echo
  echo "\$ find . -type f | LC_ALL=C sort"
  ( cd "$ARV/alvo"; find . -type f | LC_ALL=C sort ) || { echo "capture-tree: a listagem da árvore falhou" >&2; exit 1; }
} > "$TMP/arvore.txt"
# asserções (revisão externa do apêndice A, 10/09/2026): o que o instalador disse "criado" é o que o find listou, e
# são treze desde a kit--v0.5.4 (a regra das lições) — o apêndice escreve "treze" e tem uma linha por arquivo; um 14º arquivo numa
# tag futura tem de reprovar aqui.
CRIADOS=$(sed -n 's/^  + criado    //p' "$TMP/arvore.txt" | LC_ALL=C sort)
LISTADOS=$(sed -n '/^\$ find /,$p' "$TMP/arvore.txt" | tail -n +2)
if [ -z "$LISTADOS" ] || [ "$CRIADOS" != "$LISTADOS" ]; then
  echo "capture-tree: a listagem da árvore não bate com o que o instalador criou:" >&2
  diff <(printf '%s\n' "$CRIADOS") <(printf '%s\n' "$LISTADOS") >&2 || true
  exit 1
fi
N=$(printf '%s\n' "$LISTADOS" | wc -l)
[ "$N" -eq 13 ] || { echo "capture-tree: $N arquivos na árvore — o apêndice A diz treze; atualize o texto antes de recapturar" >&2; exit 1; }
mv "$TMP/arvore.txt" assets/saidas/livro-arvore-referencia.txt
echo "livro-arvore-referencia.txt: $(wc -l < assets/saidas/livro-arvore-referencia.txt) linhas"

# a fase 5 do roteiro: o que o kit entrega e o que ele só promete — cap. 15
# (tudo na ref pinada do kit) P-2: o comando impresso é o comando EXECUTADO — sem sed/tr escondidos no
# pipeline, senão quem copia o comando do livro recebe uma saída diferente da que o painel mostra.
{
  K="$(python3 tools/kitpath.py)"
  R="$(python3 -c "import re,pathlib;print(re.search(r'ref:\\s*\"([^\"]+)\"',pathlib.Path('book.yaml').read_text()).group(1))")"
  echo "\$ git grep -c '^## ' $R -- docs/fases-checklist.md   # quantas fases o roteiro tem"
  ( cd "$K"; git grep -c '^## ' "$R" -- docs/fases-checklist.md ) || true
  echo
  echo "\$ git grep -n -i -E 'evaluator|docs-gc|QUALITY_SCORE' $R   # o avaliador da fase 5"
  ( cd "$K"; git grep -n -i -E 'evaluator|docs-gc|QUALITY_SCORE' "$R" ) || true
  echo
  echo "\$ git ls-tree --name-only $R agents/   # os sub-agentes que existem"
  ( cd "$K"; git ls-tree --name-only "$R" agents/ ) || true
} > assets/saidas/livro-fase-5.txt
echo "livro-fase-5.txt: $(wc -l < assets/saidas/livro-fase-5.txt) linhas"

# o template do diretório-pai e a instância dele (criada em 15/11/2026); e o contexto viajou mais que o enforcement — cap. 14
# (contagens e o caminho do próprio kit: nenhum nome de cliente sai daqui)
# P-2: o comando impresso é o comando executado, com acentos. P-3: "versionado" se afere com git ls-files, não com a
# presença do arquivo. P-9: a medição lê a árvore de trabalho, então carimba a data, não um commit.
# 10/09/2026 (revisão externa do cap. 14): repositório = remoto com a URL normalizada (git@ / https://, sufixo .git,
# caixa) — a mesma origem em duas formas contava duas vezes; e `.git` pode ser ARQUIVO (worktree, submódulo), que o
# teste de diretório pulava. O universo (seis níveis abaixo de ~/DEV) sai impresso no comentário da medição.
{
  echo "\$ cd ~/DEV && grep -rl 'Ordem padrão entre serviços' . --include='AGENTS*.md' | sed 's|^\.|~/DEV|' | sort   # medido em $(date +%d/%m/%Y)"
  ( cd "$HOME/DEV"; grep -rl 'Ordem padrão entre serviços' . --include='AGENTS*.md' 2>/dev/null | sed 's|^\.|~/DEV|' | sort ) || true
  echo
  echo "\$ # repositorios git com AGENTS.md versionado, e quantos levam o enforcement junto"
  echo "  # universo: ate seis niveis abaixo de ~/DEV; um por remoto (URL normalizada); worktree conta"
  ( cd "$HOME/DEV"
    tot=0; cl=0; ver=0; vistos=" "
    while read -r f; do
      d=$(dirname "$f")
      if [ -e "$d/.git" ] && git -C "$d" ls-files --error-unmatch AGENTS.md >/dev/null 2>&1; then
        # 07/09/2026: uma segunda cópia de trabalho deste livro (revisão externa) fez a contagem subir de 8 para 9 —
        # repositório é o remoto, não o diretório; o segundo checkout do mesmo remoto não conta
        origem=$(git -C "$d" remote get-url origin 2>/dev/null || echo "$d")
        origem=$(printf '%s' "$origem" | sed -E 's#^(ssh://)?(git@|https?://)##; s#^([^/:]+):#\1/#; s#\.git$##' | tr '[:upper:]' '[:lower:]')
        case "$vistos" in *" $origem "*) continue;; esac; vistos="$vistos$origem "
        tot=$((tot+1))
        if [ -d "$d/.claude" ]; then
          cl=$((cl+1))
          if git -C "$d" ls-files --error-unmatch .claude/settings.json >/dev/null 2>&1; then ver=$((ver+1)); fi
        fi
      fi
    done < <(find . -maxdepth 6 -name 'AGENTS.md' -not -path '*/node_modules/*' 2>/dev/null)
    printf '  repositorios que versionam um AGENTS.md ........ %s\n' "$tot"
    printf '  ... que tambem tem .claude/ .................... %s\n' "$cl"
    printf '  ... com settings.json versionado no git ........ %s\n' "$ver" ) || true
} > assets/saidas/livro-agents-root.txt
echo "livro-agents-root.txt: $(wc -l < assets/saidas/livro-agents-root.txt) linhas"

# a entrada pinada do catálogo deste livro — cap. 13
{ echo "\$ sed -n '11,21p' .claude-plugin/marketplace.json   # cercando-a-ia-livro @ $(sha_de .claude-plugin/marketplace.json)"; sed -n '11,21p' .claude-plugin/marketplace.json; } > assets/saidas/livro-marketplace-kit.txt
echo "livro-marketplace-kit.txt: $(wc -l < assets/saidas/livro-marketplace-kit.txt) linhas"

# a entrada que rastreia um branch, com a decisão escrita na descrição — cap. 13
{ echo "\$ sed -n '22,35p' .claude-plugin/marketplace.json   # cercando-a-ia-livro @ $(sha_de .claude-plugin/marketplace.json)"; sed -n '22,35p' .claude-plugin/marketplace.json; } > assets/saidas/livro-marketplace-tlc.txt
echo "livro-marketplace-tlc.txt: $(wc -l < assets/saidas/livro-marketplace-tlc.txt) linhas"

# as duas linhas do settings.json que declaram marketplace e plugins esperados — cap. 13
{ echo "\$ sed -n '15,16p' .claude/settings.json   # cercando-a-ia-livro @ $(sha_de .claude/settings.json)"; sed -n '15,16p' .claude/settings.json; } > assets/saidas/livro-plugins.txt
echo "livro-plugins.txt: $(wc -l < assets/saidas/livro-plugins.txt) linhas"

# settings.json deste livro, inteiro (permissões + hooks + catálogo) — cap. 04. Inteiro de propósito: um `head`
# deixava o JSON sem fechar, e um `cut -c1-140` escondido cortava três strings no meio (L-012; o gate agora vê este bloco).
{ echo "\$ cat .claude/settings.json   # cercando-a-ia-livro @ $(sha_de .claude/settings.json)"; cat .claude/settings.json; } > assets/saidas/livro-settings.txt
echo "livro-settings.txt: $(wc -l < assets/saidas/livro-settings.txt) linhas"

# Nomes dos testes do motor de merge do serviço real (sanitizado) — cap. 05
{ echo "\$ grep -n -E \"describe\\(|it\\(\" assets/des/src/__tests__/unit/cliente.merge.unit.test.ts | sed -E 's/, \\(\\) => \\{//'   # serviço real @ des.ref"; grep -n -E "describe\(|it\(" assets/des/src/__tests__/unit/cliente.merge.unit.test.ts | sed -E 's/, \(\) => \{//'; } > assets/saidas/des-merge-tests.txt
echo "des-merge-tests.txt: $(wc -l < assets/saidas/des-merge-tests.txt) linhas"

# Laboratório Node/TS (samples/enrichment-lab @ kit.ref): árvore, characterization de verdade e o contrato recusando um
# campo a mais — caps. 02, 06 e 07. Exige node ≥ 22 e rede para o npm ci (uma vez); pula se não houver node.
if command -v node >/dev/null 2>&1 && [ "$(node -v | sed 's/v\([0-9]*\).*/\1/')" -ge 22 ]; then
  git -C "$KIT" archive "$REF" samples/enrichment-lab | tar -x -C "$TMP"
  LAB="$TMP/samples/enrichment-lab"
  CMD="tree -a --dirsfirst -L 3 -I 'node_modules|dist|coverage|.git|__snapshots__|*.ts|*.js|*.cjs|*.mjs|*.snap|package-lock.json' --noreport enrichment-lab"
  { echo "\$ tree -a --dirsfirst -L 3 -I '<node_modules, dist, .ts, .js…>' enrichment-lab   # kit @ $REF"; (cd "$TMP/samples" && eval "$CMD" | sed 's/[[:space:]]*$//'); } > assets/saidas/enrichment-lab-tree.txt
  echo "enrichment-lab-tree.txt: $(wc -l < assets/saidas/enrichment-lab-tree.txt) linhas"
  (cd "$LAB" && npm ci --silent >/dev/null 2>&1) || { echo "npm ci falhou; saídas do lab não regeradas" >&2; exit 1; }
  SNAP="src/__tests__/unit/legacy/__snapshots__/calcula-apto.characterization.unit.test.ts.snap"
  cp "$LAB/$SNAP" "$TMP/baseline.snap"; rm -f "$LAB/$SNAP"
  { echo "\$ rm src/__tests__/unit/legacy/__snapshots__/*.snap   # sem baseline (kit @ $REF)"
    echo "\$ npx jest --ci -t characterization"
    rc=0; (cd "$LAB" && npx jest --ci -t characterization 2>&1) > "$TMP/run1.txt" || rc=$?
    grep -E "^\s*(FAIL|PASS|●|New snapshot was not written|This is likely because|Tests:|Snapshots:)" "$TMP/run1.txt" | sed -E 's/^[[:space:]]+//' | grep -v "Inspect your code"
    echo "exit=$rc"; echo "\$ ls -A src/__tests__/unit/legacy/__snapshots__/"; (cd "$LAB" && ls -A src/__tests__/unit/legacy/__snapshots__/ 2>/dev/null | grep . || echo "(vazio: nada foi gravado)"); } > assets/saidas/lab-characterization-primeira.txt
  cp "$TMP/baseline.snap" "$LAB/$SNAP"
  { echo "\$ npm test   # com o baseline aprovado por um humano (kit @ $REF)"
    (cd "$LAB" && npm test 2>&1) | grep -E "^(Test Suites:|Tests:|Snapshots:)"; } > assets/saidas/lab-characterization-verde.txt
  { echo "\$ npm run build && node tools/lab-contrato-400.cjs   # kit @ $REF"
    (cd "$LAB" && npm run -s build >/dev/null 2>&1 && node "$OLDPWD/tools/lab-contrato-400.cjs"); } > assets/saidas/lab-contrato-400.txt
  # o comando impresso é o executado: o laboratório é clonado do kit e o script de demonstração vive no repositório do
  # livro (por isso o caminho externo). Sem isso, quem copia a linha de dentro do laboratório recebe "module not found"
  # (achado da revisão externa do cap. 12, 09/09/2026).
  { echo "\$ cd samples/enrichment-lab && npm run build && node <repo-do-livro>/tools/lab-trace-finder.cjs   # kit @ $REF"
    (cd "$LAB" && npm run -s build >/dev/null 2>&1 && node "$OLDPWD/tools/lab-trace-finder.cjs"); } > assets/saidas/lab-trace-finder.txt
  # v0.5.2 — três capturas novas: a casa GERADO produzida, o contrato de resposta (campo a mais → 500) e a matriz
  # fail-closed dos hooks. Cada uma imprime o comando executado.
  { echo "\$ npm run generate:check && head -12 docs/generated/endpoints.md   # kit @ $REF"
    (cd "$LAB" && npm run -s generate:check 2>&1 && head -12 docs/generated/endpoints.md); } > assets/saidas/lab-generated.txt
  { echo "\$ grep -oE \"it\\('[^']+'\" src/__tests__/integration/contrato.int.test.ts   # os dois casos (kit @ $REF)"
    (cd "$LAB" && grep -oE "it\('[^']+'" src/__tests__/integration/contrato.int.test.ts | sed "s/^it('//; s/'$//")
    echo "\$ npx jest --ci src/__tests__/integration/contrato.int.test.ts"
    (cd "$LAB" && npx jest --ci src/__tests__/integration/contrato.int.test.ts 2>&1) | grep -E "^Tests:"; } > assets/saidas/lab-contrato-500.txt
  # a matriz roda do kit inteiro na tag (tools/, hooks/, o settings.json do modelo e as cópias nos samples), não só do
  # laboratório — desde a kit--v0.5.5 o test-hooks.sh compara os matchers dos samples com templates/.claude/settings.json
  HK="$TMP/kit-hooks"; mkdir -p "$HK"; git -C "$KIT" archive "$REF" tools hooks templates/.claude samples/enrichment-lab/.claude samples/enrichment-lab/.cursor samples/orders-sample/.claude samples/orders-sample/.cursor | tar -x -C "$HK"
  { echo "\$ bash tools/test-hooks.sh   # kit @ $REF"
    (cd "$HK" && bash tools/test-hooks.sh 2>&1) | tail -1
    echo "\$ grep -oE 'check \"[^\"]+\"' tools/test-hooks.sh | sed 's/^check //'   # os casos da matriz"
    (cd "$HK" && grep -oE 'check "[^"]+"' tools/test-hooks.sh | sed 's/^check //'); } > assets/saidas/lab-hooks-matriz.txt
  echo "lab-generated.txt: $(wc -l < assets/saidas/lab-generated.txt) linhas · lab-contrato-500.txt: $(wc -l < assets/saidas/lab-contrato-500.txt) · lab-hooks-matriz.txt: $(wc -l < assets/saidas/lab-hooks-matriz.txt)"
  echo "lab-characterization-primeira.txt: $(wc -l < assets/saidas/lab-characterization-primeira.txt) linhas · lab-characterization-verde.txt: $(wc -l < assets/saidas/lab-characterization-verde.txt) linhas · lab-contrato-400.txt: $(wc -l < assets/saidas/lab-contrato-400.txt) linhas · lab-trace-finder.txt: $(wc -l < assets/saidas/lab-trace-finder.txt) linhas"
else
  echo "node ≥ 22 ausente: saídas do laboratório Node/TS mantidas" >&2
fi

# O gate determinístico do método, testado com um mutante — cap. 09.
# Roda o validador de spec do tlc-spec-driven instalado (dependência do kit) contra a spec do laboratório e contra uma
# cópia com um critério de aceite deliberadamente estragado. Se o mutante sobreviver, o gate não está lendo critério.
TLC=$(ls -d "$HOME"/.claude/plugins/cache/whitebeard-kit/tlc/*/ 2>/dev/null | head -1)
if [ -n "$TLC" ] && [ -f "$TLC/scripts/validate_spec.py" ]; then
  V="$TLC/scripts/validate_spec.py"; VER=$(grep -m1 -E '^\s*version:' "$TLC/SKILL.md" | tr -d ' ' | cut -d: -f2)
  WT=$(mktemp -d); git -C "$KIT" show "$REF:samples/enrichment-lab/.specs/features/001-merge-por-unidade/spec.md" > "$WT/spec.md"
  python3 - "$WT/spec.md" <<'EOP'
import re, sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
open(p.replace("spec.md", "spec-mutante.md"), "w", encoding="utf-8").write(
    re.sub(r"^(\s*1\.\s+).*$", r"\1O sistema deve fazer a coisa certa quando der.", s, count=1, flags=re.M))
EOP
  { echo "\$ python3 <tlc>/scripts/validate_spec.py spec.md            # tlc-spec-driven $VER, spec do laboratório"
    (cd "$WT" && python3 "$V" spec.md 2>&1 | grep -v '^$')
    echo
    echo "# o critério 1 vira \"O sistema deve fazer a coisa certa quando der.\" — sem WHEN, sem SHALL:"
    echo "\$ python3 <tlc>/scripts/validate_spec.py spec-mutante.md"
    (cd "$WT" && python3 "$V" spec-mutante.md 2>&1 | grep -v '^$'); } > assets/saidas/tlc-validador-mutante.txt
  rm -rf "$WT"
  echo "tlc-validador-mutante.txt: $(wc -l < assets/saidas/tlc-validador-mutante.txt) linhas"
else
  echo "tlc-spec-driven não instalado: assets/saidas/tlc-validador-mutante.txt mantido" >&2
fi
