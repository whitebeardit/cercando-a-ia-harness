# Livro "Cercando a IA" — Markdown é a fonte única (AD-001). `make help` lista os alvos.
SHELL := /bin/bash
PANDOC ?= $(HOME)/.local/bin/pandoc
KIT_REF := $(shell python3 -c "import yaml;print(yaml.safe_load(open('book.yaml'))['kit']['ref'])" 2>/dev/null || grep -A3 '^kit:' book.yaml | grep ref | sed 's/.*ref: *"\(.*\)"/\1/')
MD := $(wildcard book/*.md)
PANDOC_COMMON := -f markdown+fenced_divs+yaml_metadata_block+implicit_figures -t html5 --metadata-file=book.yaml --embed-resources --resource-path=. \
  --lua-filter=tools/filters/boxes.lua --syntax-highlighting=monochrome

.PHONY: help check voz inject epub html docx print pdf all validate chapter des-sync stats clean harness-check audio _texto
help: ; @grep -E '^[a-z-]+:.*#' Makefile | sed 's/:.*#/ —/'
# Guarda: os alvos que constroem o livro precisam do texto (book/), que fica no repositório de construção.
# No harness público não há book/ — em vez de um glob vazio virando erro de shell, uma frase que explica.
_texto:
	@[ -n "$(MD)" ] || { echo "este é o harness público do livro: 'make check' e 'make all' constroem o livro e precisam do texto (book/), que fica no repositório de construção. Veja docs/guia-do-leitor.md; aqui rode: make harness-check" >&2; exit 1; }
harness-check:                      # o que roda sem o texto: capturas, sintaxe, catálogo e permissões, paridade Codex, hook de nomes
	python3 tools/check-capturas.py
	python3 -m py_compile tools/*.py
	bash -n tools/*.sh .claude/hooks/*.sh .githooks/*
	python3 -c "import json; json.load(open('.claude/settings.json')); json.load(open('.claude-plugin/marketplace.json')); print('settings.json e marketplace.json: JSON válido')"
	python3 tools/sync-codex.py --check
	@if [ -d tools/node_modules/hyphen ]; then node tools/hifeniza.mjs --selftest; else echo "hifeniza --selftest: pulado (rode npm ci em tools/)"; fi   # hifenização do impresso: palavras com quebra esperada e um mutante (06/12/2026)
	python3 tools/check-voz.py --selftest          # mutantes do gate de voz: cada marca tem de ser pega
	bash .claude/hooks/check-forbidden-names.sh --files $$(git ls-files | grep -v -E "^(\.private/|build/|tools/node_modules/|assets/figuras/candidatas/|assets/fonts/|tools/bin/|docs/autorizacoes/)") && echo "hook de nomes: 0 erro(s)"   # mesmas exclusões do alvo check
check: inject                       # gates determinísticos
	python3 tools/check-front-matter.py book/*.md   # metadado colapsado vira texto impresso (09/09/2026)
	python3 tools/check-cercas.py                   # cerca de caixa colada = div que não nasce (09/09/2026)
	python3 tools/check-evidence.py book/*.md
	python3 tools/check-forbidden-words.py book/*.md
	python3 tools/check-apendice.py book/90-*.md book/91-*.md book/92-*.md book/93-*.md book/94-*.md book/95-*.md book/96-*.md book/97-*.md   # voz de referência (AD-042, 12/09/2026); E desde 12/09; F, G e H desde 13/09
	python3 tools/check-voz.py book/*.md            # marcas de texto de máquina; catraca por capítulo em docs/voz-revisados.txt (AD-055, 19/09/2026)
	bash .claude/hooks/check-forbidden-names.sh --files $$(git ls-files --cached --others --exclude-standard | grep -v -E "^(\.private/|build/|tools/node_modules/|assets/figuras/candidatas/|assets/fonts/|tools/bin/|docs/autorizacoes/)")
	python3 tools/check-code-width.py build/md/*.md
	node tools/link-check.mjs build/md
	python3 tools/check-figures.py
	python3 tools/check-capturas.py    # o comando impresso na captura é o comando executado
	python3 tools/check-glossario.py   # régua do G.1: ≥ 2 ocorrências na prosa (D-G1, 13/09/2026)
	python3 tools/check-remissoes.py   # "esse termo é do capítulo N" — e está mesmo lá
	python3 tools/check-citations.py
	python3 tools/check-ebook-links.py # link do e-book só para arquivo do snapshot público (AD-056, 12/11/2026)
voz: _texto                         # relatório das marcas de texto de máquina em todos os arquivos (não falha)
	python3 tools/check-voz.py --report $(MD)
inject: _texto                      # resolve diretivas snip/sh/arquivo → build/md/
	python3 tools/bibliografia.py
	@mkdir -p build/md
	python3 tools/inject.py --check $(MD) -o build/md
epub: inject                        # Kindle
	$(PANDOC) build/md/*.md -f markdown+fenced_divs+yaml_metadata_block+implicit_figures -t epub3 --metadata-file=book.yaml \
	  --resource-path=. --css=styles/epub.css --toc --toc-depth=2 --split-level=1 --syntax-highlighting=monochrome \
	  --lua-filter=tools/filters/boxes.lua --lua-filter=tools/filters/wide-tables.lua --lua-filter=tools/filters/ebook-codigo.lua \
	  $(if $(wildcard assets/capa/ebook.jpg),--epub-cover-image=assets/capa/ebook.jpg,) -o build/cercando-a-ia.epub
html: inject                        # site / artifact
	@mkdir -p build/site
	$(PANDOC) build/md/*.md $(PANDOC_COMMON) -s --css=../../styles/site.css --toc --toc-depth=2 -o build/site/index.html
docx: inject                        # revisores externos
	$(PANDOC) build/md/*.md -f markdown+fenced_divs+yaml_metadata_block -t docx --metadata-file=book.yaml --lua-filter=tools/filters/boxes.lua -o build/cercando-a-ia.docx
print: inject                       # HTML paginável (Paged.js)
	@mkdir -p build/print
	$(PANDOC) build/md/*.md $(PANDOC_COMMON) -s --template=styles/print.html --css=../../styles/print.css --toc --toc-depth=1 \
	  --lua-filter=tools/filters/print-svg.lua --lua-filter=tools/filters/tag-inteira.lua -M print-svg=true -o build/print/book.html
pdf: print                          # PDF de impressão (KDP paperback)
	@# O Chrome do sistema às vezes fecha no meio da paginação ("Target closed" em poucos segundos, com o mesmo conteúdo
	@# que passa na tentativa seguinte; 06/12/2026): até quatro tentativas. Queda que se repete nas quatro é defeito de
	@# conteúdo (célula ou bloco que não cabe numa página, forma.md).
	@n=1; until node tools/print-pdf.mjs build/print/book.html build/cercando-a-ia-print.pdf; do \
	  if [ $$n -ge 4 ]; then echo "pdf: o Chrome fechou em 4 tentativas seguidas" >&2; exit 1; fi; \
	  n=$$((n+1)); echo "pdf: tentativa $$n"; done
	python3 tools/check-forma.py    # gate de forma: caixa, painel e página no que foi RENDERIZADO
all: check epub html docx pdf       # tudo
validate:                           # epubcheck + fontes embutidas
	java -jar tools/bin/epubcheck.jar build/cercando-a-ia.epub
	@command -v pdffonts >/dev/null && pdffonts build/cercando-a-ia-print.pdf || echo "(pdffonts ausente — instale poppler-utils para checar fontes)"
chapter: _texto                     # make chapter N=02 → build/chapter-02.html
	@mkdir -p build/md; python3 tools/inject.py --check book/$(N)-*.md -o build/md
	$(PANDOC) build/md/$(N)-*.md $(PANDOC_COMMON) -s --css=../styles/site.css -o build/chapter-$(N).html && echo "build/chapter-$(N).html"
audio: inject                       # make audio N=04 → build/audio/04-*.txt, o roteiro de narração (reprova se faltar fala ou troca); sem N, todos
	@if [ -n "$(N)" ]; then python3 tools/roteiro-audio.py $(N); else python3 tools/roteiro-audio.py --todos; fi
des-sync: _texto                    # regera assets/des/ (sanitizado) a partir de book.yaml › des
	python3 tools/sanitize-des.py --map .private/des-map.json --manifest docs/mapa-des-livro.md --out assets/des
saidas:                             # recaptura saídas reais (árvore do laboratório) na ref pinada do kit
	bash tools/capture-tree.sh
stats: inject                       # páginas estimadas no texto resolvido: prosa ≈ 330 palavras/pág + código ≈ 42 linhas/pág + figuras ≈ 1/3 pág
	@python3 tools/stats.py build/md/*.md
clean: ; rm -rf build
