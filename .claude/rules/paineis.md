---
paths:
  - "book/**/*.md"
  - "tools/inject.py"
  - "tools/filters/**"
  - "assets/saidas/**"
  - "assets/des/**"
---

# Painéis do livro: código, documentos injetados, títulos e e-book

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- Código NUNCA é digitado à mão: só por diretiva `<!-- snip: kit:… -->` (lido em `kit.ref`) ou `<!-- snip: des:… -->` (só de `assets/des/`, já sanitizado). Linhas ≤ 88 colunas.
- Documento Markdown injetado (AGENTS.md, spec, tasks, validation, skills, agentes): use `| render: doc` — vira painel `.documento` renderizado (títulos viram rótulos, front matter vira bloco yaml, tabelas reais). Deixe cru (sem `render`) só o trecho em que a sintaxe é a lição — a linha `@AGENTS.md`, um cabeçalho `paths:` isolado — e renderize o corpo num segundo painel; o painel renderizado já mostra front matter como bloco YAML (07/09/2026: nenhum documento Markdown inteiro sai cru — antes, o esqueleto do `AGENTS.md` e duas rules saíam crus).
- **Um painel, um registro** (21/09/2026, AD-055, segunda leitura do fundador na §3 do cap. 10): front matter e prosa do arquivo não dividem recorte. Front matter sai sozinho, porque `render: doc` já o entrega como bloco de código, e esse bloco é o sinal de "isto é o arquivo"; instrução, lista e formato vêm cada um no seu `start:`/`end:`. Antes do primeiro painel, o conceito do arquivo (o que é, quantas linhas, de que partes é feito); antes de cada painel, o que é aquele trecho, nunca que ele existe ("o arquivo começa assim" reprova); depois do painel, prosa que **não** o repete, senão o leitor perde a fronteira. O que não couber ganha ponteiro para o anexo. Regra e razão no guia › Documentos injetados; gate B do `book-reviewer`.
- Diretiva `snip`: os campos são separados por `|`, então a regex de `start:`/`end:` **não pode conter `|`** — para ancorar numa linha de tabela use `^..CANC-04` em vez de `^\| CANC-04`. Blocos > 25 linhas quebram entre páginas (`.longo`); mantenha trechos ≤ 25 linhas. Um painel curto que deixa meia página em branco pode receber `| longo: yes` para poder quebrar.
- **Nunca escreva a ref do kit no `title:` de um painel**: o `inject.py` a carimba sozinho a partir de `book.yaml`, e
  título escrito à mão vira mentira de procedência no próximo bump (aconteceu: 11 capítulos diziam `kit--v0.4.0`
  enquanto injetavam de v0.5.0). A função `titulo()` põe a tag em code span para o `--` não virar travessão na
  impressão — sem isso, quem copia o título pede ao git uma tag que não existe.
- **Todo título de painel começa pela origem**: `kit` ou `laboratório` (material do kit, MIT), `este livro` (captura
  ou arquivo deste repositório, MIT) ou `serviço real` (trecho sanitizado, só leitura). É o que o apêndice H (H.4)
  ensina o leitor a ler para saber a licença; o `inject.py` reprova título sem um desses prefixos (13/09/2026, AD-048).
- Trechos do serviço real entram apenas via `make des-sync` → `assets/des/`; o clone do serviço nunca é lido direto pelo texto.
- Saídas reais do laboratório (`assets/saidas/lab-*.txt`, `enrichment-lab-tree.txt`) nascem de `make saidas`, que roda o laboratório Node/TS de verdade (`git archive` do kit em `kit.ref` + `npm ci` + `jest --ci`): exige Node ≥ 22 e rede na primeira vez; sem Node o script pula e mantém as saídas commitadas. Nunca edite `assets/saidas/` à mão.
- **E-book com menos código (AD-056, 12/11/2026)**: só no EPUB, painel de código ou de terminal com mais de 8 linhas e
  fonte pública vira título + link `whitebeard.dev/book/…` (filtro `tools/filters/ebook-codigo.lua`, atributos
  `linhas`/`link` do `inject.py`); o impresso não muda. Serviço real fica no e-book; `| ebook: inline` segura um
  painel. Regras do nginx e limites em `docs/ebook-links.md`; gate `tools/check-ebook-links.py`.
