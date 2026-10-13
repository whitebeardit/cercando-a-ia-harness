#!/usr/bin/env bash
# Perguntas ao autor → PDF para ele ler e responder fora do Markdown.
#
# A fonte é versionada em docs/autorizacoes/ (pasta onde nome real pode aparecer, fora do snapshot
# público e isenta do hook de nomes). O PDF vai para build/, que o git ignora — por isso o PDF é
# descartável e a fonte não. Em 01/10/2026 o fundador perguntou "onde estão as perguntas?" e a única
# cópia estava em build/, com a fonte num diretório temporário já apagado.
#
# Uso: bash tools/perguntas-pdf.sh docs/autorizacoes/perguntas-cap01-e-cap10.md
set -euo pipefail
cd "$(dirname "$0")/.."
SRC="${1:-docs/autorizacoes/perguntas-cap01-e-cap10.md}"
[ -f "$SRC" ] || { echo "fonte não encontrada: $SRC" >&2; exit 1; }
OUT="build/$(basename "${SRC%.md}").pdf"
CSS="build/perguntas.css"
mkdir -p build
cat > "$CSS" <<'EOF'
@page{size:a4;margin:18mm 16mm 20mm}
body{font-family:"Source Serif 4",Georgia,serif;font-size:11pt;line-height:1.5;color:#111;max-width:none}
h1{font-size:15pt;margin:0 0 .2em;border-bottom:1.5pt solid #111;padding-bottom:.25em}
h2{font-size:12.5pt;margin:1.5em 0 .35em;break-after:avoid}
p{margin:0 0 .6em}
code{font-family:"JetBrains Mono",monospace;font-size:9.5pt;background:#f0efe9;padding:0 .2em}
hr{border:0;border-top:1pt solid #999;margin:1.6em 0}
blockquote{margin:.4em 0 .8em;padding:.4em .9em;border-left:3pt solid #999;background:#f6f5f0}
strong{font-weight:700}
h2+p{break-after:avoid}
EOF
pandoc "$SRC" -f markdown+fenced_divs+yaml_metadata_block -t html5 -s --embed-resources \
  --metadata title="" --css="$CSS" -o "build/perguntas.html"
node tools/print-pdf.mjs "build/perguntas.html" "$OUT"
echo "perguntas: $OUT"
