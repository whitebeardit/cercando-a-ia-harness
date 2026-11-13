---
paths:
  - "book/**/*.md"
  - "assets/figuras/**"
  - "styles/**"
  - "tools/filters/**"
  - "tools/print-pdf.mjs"
  - "tools/check-forma.py"
  - "tools/check-cercas.py"
---

# Forma: Kindle, figuras e impresso

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- Kindle não renderiza mermaid nem cor semântica: figuras estáticas em `assets/figuras/` (SVG impresso, PNG Kindle); tabelas com ≥ 5 colunas viram lista no EPUB (`wide-tables.lua`).
- Figuras: diagrama nasce de `.mmd` (tema neutro, P&B, `mmdc --scale 3`); ilustração gerada por IA só entra vetorizada (`node tools/trace-figure.mjs`), sem texto dentro da imagem e com proveniência em `assets/figuras/README.md`. PNG ≥ 1650 px (300 DPI em 5,5"); o PDF troca `.png` → `.svg` (`print-svg.lua`). Gate: `tools/check-figures.py`.
- Hifenização pt-BR no Chrome headless não é garantida: `print.css` usa `text-align: left`; revisar viúvas/órfãs no PDF.
- `make print` só regenera o HTML paginável; para inspecionar páginas rode `make pdf` (ou `make print pdf`) — checar forma num PDF velho dá falso "sem defeito". **Rode `make pdf` depois de toda edição de prosa**, não só ao fechar o capítulo: em 21/09/2026 o impresso passou dois commits com 578 páginas em itálico porque ninguém o gerou (L-070).
- **Cerca de caixa não sobrevive a reenrolamento de parágrafo.** Um laço que reembrulha parágrafos parte `::: {.epigrafe}` (o bloco tem linha em branco dentro) e multiplica a abertura: aconteceu em 09/09 colando cercas no texto e em 21/09 deixando quatro aberturas para um fechamento, o que fez o pandoc engolir o livro inteiro dentro da div. `tools/check-cercas.py` agora conta por pilha e reprova os dois casos; ao reembrulhar prosa, **pule qualquer bloco que contenha `:::`**.
