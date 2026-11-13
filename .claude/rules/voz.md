---
paths:
  - "book/**/*.md"
  - "docs/voz-revisados.txt"
  - "docs/guia-de-estilo.md"
  - "tools/check-voz.py"
  - ".specs/features/**/leitor-teste*.md"
  - "docs/autorizacoes/entrevista-voz.md"
---

# Revisão de voz (AD-055)

Repartido do `AGENTS.md` em 12/11/2026 (D15). Texto sem reescrita; a data de cada regra é a dela.

- **Revisão de voz (AD-055, 19/09/2026)**: o texto é de agente e a marca está na sintaxe, não no vocabulário — em
  19/09 a lista proibida passava limpa com 20 travessões por mil palavras e "A cena é composta" em 8 capítulos.
  Reescrever **corta, parte e reordena**; não troca tique por tique (`—` → `:`) nem acrescenta oração que explique um
  porquê sem a fonte aberta (L-040). Antes de pedir revisão: `python3 tools/check-voz.py --invariantes <ref> <arquivo>`
  (citações, números, diretivas, caixas e figuras iguais). Frase verbatim do fundador não se "corrige". Os tetos são
  alvos iniciais até o piloto (00 + 10) ser aprovado por ele; capítulo só entra em `docs/voz-revisados.txt` depois do
  PASS do revisor. **Script em zero não é capítulo sem voz de máquina**: no piloto o cap. 10 passou com zero erro, 4/5 do
  `leitor-teste` e PASS do revisor, e o fundador leu "parece não ter passado pela revisão de detecção"; o
  `detector-de-voz` achou 104 sinais. As marcas saem e os moldes ficam — a cada passada a marca troca de roupa
  (`—` → `:` → ", que é"; frase curta de veredito → oração pendurada por "porque"). O método que rende é **cortar o
  veredito, não pendurá-lo**, e decidir onde cada ideia mora em vez de repeti-la em toda seção.

**Lote de revisão de voz (AD-055)** tem ordem própria, e ela começa pela leitura: `detector-de-voz` no capítulo
**como está** → **perguntas ao autor escritas a partir do relatório dele** (formato da D8: trecho como está hoje →
por que ainda pede algo → a pergunta) → respostas verbatim em `docs/autorizacoes/entrevista-voz.md` → reescrita →
`make check` → `leitor-teste` → `detector-de-voz` de novo → correções → `book-reviewer` → `validation.md` →
`make all` → commit. O detector vem **antes da pergunta**, não só antes da reescrita: no cap. 01 (27/09/2026) duas
das três perguntas de maior retorno que ele apontou não estavam nas seis que eu tinha escrito sem ele (L-074).
