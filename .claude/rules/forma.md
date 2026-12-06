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
- Figuras: diagrama nasce de `assets/figuras/<nome>.fig.html` (miolo em HTML) com `styles/figuras.css`, e `node tools/build-figures.mjs [nome]` gera o `.svg` (texto em curvas, pelo `pdftocairo`) e o `.png`. Até 04/12/2026 nascia de `.mmd` pelo mermaid; saiu em 05/12/2026 porque o SVG do mermaid caía numa fonte genérica no PDF e não separava título de texto dentro da caixa (pedido do fundador). Vocabulário único: cartão com faixa de título cinza, corpo e nota em itálico abaixo de um fio; tracejado para o que só avisa ou falta, faixa preta para o que barra ou garante, borda dupla com losango para decisão, cartão preto para o nó de partida ou a saída ruim. 740 px de largura valem 5,5": texto a 15 px sai a ~8 pt, não desça disso. Ilustração gerada por IA só entra vetorizada (`node tools/trace-figure.mjs`), sem texto dentro da imagem e com proveniência em `assets/figuras/README.md`. PNG ≥ 1650 px (300 DPI em 5,5"); o PDF troca `.png` → `.svg` (`print-svg.lua`). Gate: `tools/check-figures.py`.
- Caixa, painel e bloco de código **podem partir entre páginas** (decisão do fundador, 05/12/2026): `print.css` usa `break-inside:auto` com `box-decoration-break:clone`, e o rótulo da caixa não se separa do primeiro parágrafo. O livro foi de 329 para 315 páginas e a fila de mancha vazia do `check-forma` caiu de 6 + 30 para 1 + 8. Tabela: faixa de título cinza e fio forte em cima e embaixo, o mesmo vocabulário dos diagramas.
- **Prosa justificada e hifenizada no impresso** (decisão do fundador, 06/12/2026). O Chrome headless não hifeniza português, então `tools/print-pdf.mjs` marca os pontos de quebra com `tools/hifeniza.mjs` (dicionário do pacote `hyphen`, exceções em `tools/hifenizacao-excecoes.txt`) antes de paginar; depois de paginar, a quebra usada vira hífen de verdade e as outras saem, para a busca no PDF achar as palavras. Só parágrafo e item de lista: tabela, painel, código, legenda, epígrafe e sumário ficam à esquerda. Palavra quebrada errado entra no arquivo de exceções e no `--selftest`. Até 05/12/2026 o `print.css` usava `text-align: left`. Revisar viúvas/órfãs no PDF.
- **Título de seção não fica com uma linha só no pé da página** (pedido do fundador, 06/12/2026, pp. 23 e 24): `tools/print-pdf.mjs` prende o `h2`/`h3` aos parágrafos curtos que vêm logo depois, até umas três linhas; se o que vem é parágrafo comprido, caixa, tabela, figura ou código, o grupo pede para não se separar dele. Custo medido: a fila do `check-forma` foi de 2 para 5 páginas acima de 44 %.
- `make print` só regenera o HTML paginável; para inspecionar páginas rode `make pdf` (ou `make print pdf`) — checar forma num PDF velho dá falso "sem defeito". **Rode `make pdf` depois de toda edição de prosa**, não só ao fechar o capítulo: em 21/09/2026 o impresso passou dois commits com 578 páginas em itálico porque ninguém o gerou (L-070).
- **Cerca de caixa não sobrevive a reenrolamento de parágrafo.** Um laço que reembrulha parágrafos parte `::: {.epigrafe}` (o bloco tem linha em branco dentro) e multiplica a abertura: aconteceu em 09/09 colando cercas no texto e em 21/09 deixando quatro aberturas para um fechamento, o que fez o pandoc engolir o livro inteiro dentro da div. `tools/check-cercas.py` agora conta por pilha e reprova os dois casos; ao reembrulhar prosa, **pule qualquer bloco que contenha `:::`**.
- **Célula de tabela que não cabe numa página derruba o `make pdf`** (04/12/2026, lote de atualização de fontes): uma célula do cap. 03 ganhou duas orações e o paginador fechou o Chrome com "Target closed" em vinte segundos, sempre. Achado por bisseção numa cópia da `main`. Informação nova para uma célula já comprida vai em prosa, abaixo da tabela. Erro diferente, "Navigating frame was detached", em poucos segundos, é do Chrome ao abrir e passa na tentativa seguinte.
