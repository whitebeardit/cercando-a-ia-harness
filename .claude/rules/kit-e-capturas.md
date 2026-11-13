---
paths:
  - "book.yaml"
  - ".claude-plugin/**"
  - "tools/capture-tree.sh"
  - "tools/snapshot-publico.sh"
  - "tools/kitpath.py"
  - "assets/saidas/**"
---

# Kit, ponteiros de máquina e bump

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- `book.yaml › kit.path` e `des.path` são **ponteiros** para arquivos de uma linha em `.private/` (gitignorado), ou a
  variável `KIT_PATH`. Caminho absoluto da máquina nunca entra no git: o primeiro commit deste repositório versionou o
  caminho do clone de um cliente, e por isso o repositório público nasce de snapshot limpo (ver `README.md`).
- **Fechar um bump do kit** = `book.yaml`, front matter `kit_ref:` dos capítulos, `marketplace.json` (`ref` **e** `sha` da entrada `kit`), `make saidas`, e um
  `grep -rn 'kit--v0\.' .specs/STATE.md docs/inventario-casos.md docs/sumario.md` atrás de qualquer linha que chame a tag
  velha de "atual"/"hoje" — a rodada 4 do cap. 13 achou três, envelhecidas exatamente como o capítulo avisa. **E
  republicar o snapshot** (`tools/snapshot-publico.sh`, árvore limpa): o harness público pina a tag no
  `marketplace.json`, e o cap. 13 §7 e o apêndice D.1 mandam o leitor lá — a rodada 6 do cap. 13 achou o snapshot ainda
  na v0.5.1 depois do bump para a v0.5.2.
  **E olhar o painel renderizado de toda diretiva `snip` sem `end`** (ou com `end` numa linha que a tag nova pode ter
  empurrado): no bump v0.5.2 duas seções novas do kit entraram inteiras em dois painéis do cap. 14, e a revisão por
  diff não viu — `diff <(git show <tag-velha>:…) <(git show <tag-nova>:…)` de cada arquivo injetado, com atenção ao
  que aparece **depois** do `start`.
