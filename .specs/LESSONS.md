# LESSONS - auto-maintained by scripts/lessons.py

> Machine-owned. Do NOT hand-edit. Changes are overwritten on the next `lessons.py` write.
> Canonical state lives in `.specs/lessons.json`. Edit lessons only via the script.
> promote_threshold=2 distinct features · window_days=45 · quarantine_threshold=2

## Confirmed (load these at Specify/Design)

Corroborated across multiple features. Safe to apply as guidance.

_none_

## Candidates (under observation - do NOT load as guidance yet)

Seen once or not yet corroborated. Tracked, not trusted.

### L-001 - Every sentence inside a .caso-real box must be traceable to the cited source lines; narrative beyond the source goes outside the box or gets its own citation
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 002-onde-cada-coisa-vive
- evidence: book/02-onde-cada-coisa-vive.md:caixa caso 21 (fonte vault:comercial/diario-instagram.md:236-257) (book)
- last seen: 2026-08-29T15:27:01Z

### L-002 - Every figure needs a deterministic gate (min px width, .svg sibling, provenance entry); a PNG that renders fine on screen can still fail KDP's 300 DPI on print.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `assets/figuras` · harmful: 0
- features: 002-onde-cada-coisa-vive
- evidence: assets/figuras/quatro-casas.png (1206 px = 219 DPI em 5,5") (assets/figuras)
- last seen: 2026-08-29T20:03:37Z

### L-003 - Any code/output block longer than ~40 lines must be allowed to break across pages (title glued to block) — otherwise the paginator leaves a near-blank page; captured outputs should be depth/size-bounded by the capture command, not trimmed by hand.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `styles/print.css` · harmful: 0
- features: 002-onde-cada-coisa-vive
- evidence: build/cercando-a-ia-print.pdf p.11 (caixa de 82 linhas com break-inside:avoid) (styles/print.css)
- last seen: 2026-08-29T20:48:21Z

### L-004 - Never assert that a gate, test or mechanism exists in a cited repository without a file:line — describe only what the injected artifact shows; inventing an enforcement mechanism is the same defect as inventing a fact.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 008-definition-of-ready
- evidence: book/08-definition-of-ready.md:80 (rodada 1 do revisor) (book)
- last seen: 2026-08-30T00:12:12Z

### L-005 - An evidence-checker must not downgrade a primary source because one format failed to fetch: try the authors' announcement post, alternate report pages and a local PDF download (curl + pdftotext) before recording 'not read in primary source'.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `docs/referencias.md` · harmful: 0
- features: 001-fundacao-antes-do-agente
- evidence: docs/referencias.md [DORA, 2024] (fundador apontou em 2026-08-29) (docs/referencias.md)
- last seen: 2026-08-30T02:30:33Z

### L-006 - Before quoting a tool or standard in quotation marks, read the reference entry's confidence and 'what it does NOT say' columns; low or medium confidence entries get paraphrase only, never quotes.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 006-contratos
- evidence: .specs/features/006-contratos/validation.md (rodada 1, C-1: CONT-03) (book)
- last seen: 2026-08-30T06:11:10Z

### L-007 - Counts a chapter makes about itself (title, 'the N files above', 'N sections') have no external source for the reviewer to check: recount them in the built chapter before the review.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 001-fundacao-antes-do-agente
- evidence: book/01-fundacao-antes-do-agente.md:161 (título vs caixa; achado do fundador na leitura do PDF) (book)
- last seen: 2026-08-30T19:30:08Z

### L-008 - A single-word sanitisation key without word boundaries silently rewrites the inside of other words and hides real leaks; anchor keys with lookarounds and map the larger tokens that embed a forbidden term.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: tools/sanitize-des.py (substituição sem fronteira de palavra; resíduo 'o provedorapi.com' apontado pelo revisor do cap. 07) (tools)
- last seen: 2026-08-30T19:40:42Z

### L-009 - A form threshold must measure what is printed, not what is written: the gate deciding whether a panel may break across pages counted source-file lines; a panel of 18 markdown lines with long bullets renders ~30 lines in a 5.5in column, passed the threshold, stayed unbreakable and left half a page blank. Two reviewers found the symptom in different chapters before anyone found the cause. Fixed in tools/inject.py by estimating printed height from the column wrap: 180 to 174 pages, no chapter grew.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `forma` · harmful: 0
- features: 094-perfil-node-ts
- evidence: book-reviewer do apêndice E e do cap. 11 (rodada 1, achados independentes) (forma)
- last seen: 2026-08-30T20:43:07Z

### L-010 - Procedência escrita à mão envelhece em silêncio: quem carimba a ref de um artefato injetado é a ferramenta que injeta, nunca o autor no título; e uma captura tem de declarar o commit que CONTÉM o conteúdo capturado, não o HEAD do momento da captura. Dezesseis arquivos afirmavam uma versão do kit enquanto injetavam de outra, e a captura publicada não reproduzia no commit que ela mesma anunciava.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 013-kit-como-plugin
- evidence: assets/saidas/livro-marketplace.txt:1 + book/*.md title: (16 arquivos) (tools)
- last seen: 2026-08-31T12:07:24Z

### L-011 - Para provar que um artefato instalável nunca foi instalado, meça a assinatura do CONTEÚDO, não o nome do arquivo: a instalação costuma renomear (aqui, AGENTS.root.md vira AGENTS.md no destino). E o verbo da conclusão tem de caber na medição — 'versiona' se afere com git ls-files, não com a presença do arquivo no disco; contagem por profundidade de busca é artefato do comando, não fato.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 014-governanca-multi-repo
- evidence: assets/saidas/livro-agents-root.txt + kit:apply.sh:26 (tools)
- last seen: 2026-08-31T16:37:55Z

### L-012 - O comando impresso numa captura é o comando EXECUTADO: um sed ou um tr escondido no pipeline faz quem copia o comando do livro receber outra saída, e a evidência deixa de provar o que afirma. Reincidiu depois de a lição virar comentário no script — a regra só passou a valer quando virou gate (tools/check-capturas.py compara os estágios do pipeline impresso com os do executado).
- signal: `gate_fail` · recurrence: 1 feature(s) · harmful: 0
- features: 015-quando-nao-escalar
- evidence: tools
- last seen: 2026-09-01T09:55:16Z

### L-013 - Sensor de forma que mede a coisa errada não acende: contar linhas e tinta não pega buraco de paginação, porque página com caixa de borda tem tinta alta e tabela tem muitas linhas curtas. A geometria pega — onde a mancha termina, fora das bandas de cabeçalho e fólio. O gate novo acendeu 21 páginas invisíveis a três revisões e a todos os outros gates. E sensor novo que acende defeito antigo entra por rampa, com contagem e dono, não como muro.
- signal: `gate_fail` · recurrence: 1 feature(s) · harmful: 0
- features: 015-quando-nao-escalar
- evidence: tools
- last seen: 2026-09-01T10:56:16Z

### L-014 - Afirmação sobre OUTRO arquivo do livro, escrita sem abrir o arquivo, é o defeito mais reincidente deste repo: 'é o mecanismo do capítulo 5' (era o 4), 'Stryker é do mundo .NET' (nasceu em JS), 'três nomes não aparecem em lugar nenhum' (dois tinham verbete), 'a terceira linha' (era a quarta e última), 'em duas fases' (eram quatro). Nenhuma exigia raciocínio: exigiam contar, abrir ou fazer grep. Virou gate (tools/check-remissoes.py), que achou mais seis remissões erradas no primeiro uso. Cuidado com o gate parcial: a primeira versão só via a primeira linha do verbete e conferia 17 de 40 — silêncio parecendo aprovação.
- signal: `gate_fail` · recurrence: 1 feature(s) · harmful: 0
- features: 092-apendice-c-checklists
- evidence: tools
- last seen: 2026-09-01T11:17:32Z

### L-015 - A frase escrita para CORRIGIR chega com uma quantidade não contada — três rodadas seguidas, e na terceira as duas afirmações falsas eram sobre material do próprio arquivo, a seis e a três linhas de distância. O gate de remissões cobre glossário e tabela, não prosa corrida; para prosa a regra é de contexto canônico (AGENTS.md, Never): nenhuma quantidade sobre o próprio livro sem contá-la antes.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · harmful: 0
- features: 092-apendice-c-checklists
- evidence: tools
- last seen: 2026-09-01T11:28:45Z

### L-016 - Hook não se audita lendo: audita-se rodando. O check-commit deste repo tinha o case na ordem errada — '*git commit*' casava antes de '*--no-verify*', então 'git commit --no-verify' passava com exit 0, e é exatamente o comando que o Never proíbe. Três leituras do arquivo não pegaram; um revisor que executou os três hooks com JSON sintético pegou em minutos, e de quebra descobriu que dois barram e um sai sempre 0.
- signal: `gate_fail` · recurrence: 1 feature(s) · harmful: 0
- features: 090-apendice-a-arvore
- evidence: tools
- last seen: 2026-09-01T14:47:57Z

### L-017 - O registro do verificador obedece à regra que ele cobra: veredito sem arquivo:linha por célula não é evidência. O cap. 13 ficou três rodadas com PASS por critério e nenhuma linha citada; validate_state.py acusou, e só a rodada 4 — feita para isso — fechou. Nenhum script confere a célula da tabela; o validador só olha o arquivo inteiro.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · harmful: 0
- features: 013-kit-como-plugin
- evidence: tools
- last seen: 2026-09-03T06:24:15Z

### L-018 - O apêndice H foi escrito sem spec, no mesmo ato dos apêndices A–G, e a leitura de teste achou o que uma spec teria pedido antes: o apêndice de fontes não imprimia bibliografia nenhuma, e as contagens de confiança estavam de cabeça (34/12/2; a tabela tem 35/11/2). A spec veio depois do texto (03/09) e ganhou dois requisitos que só existem por causa disso: bibliografia gerada por script e contagem conferida no make inject. Regra: apêndice também é feature — sem spec, o leitor-teste vira a spec, e chega tarde.
- signal: `spec_deviation` · recurrence: 1 feature(s) · harmful: 0
- features: 097-apendice-h-fontes
- evidence: .specs/features/097-apendice-h-fontes/leitor-teste.md
- last seen: 2026-09-03T06:52:44Z

### L-019 - Faixa livre pelo caminho não é livre pelo texto. Na reforma do apêndice E, três painéis do laboratório foram escolhidos por não estarem injetados em capítulo nenhum — e os três eram, por texto, cópias do que o livro já imprimia de outro caminho: os hooks (iguais aos do kit, cap. 4), o bloco deny do settings.json (o do modelo, cap. 4, menos uma linha) e a última linha do CLAUDE.md (a do modelo, cap. 3). O script de faixas repetidas compara origem e start; não vê identidade de conteúdo. Regra: antes de injetar um arquivo do laboratório, diff contra o arquivo homólogo do kit e grep da primeira linha no build inteiro.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · harmful: 0
- features: 094-perfil-node-ts
- evidence: .specs/features/094-perfil-node-ts/validation.md
- last seen: 2026-09-04T10:07:11Z

## Quarantined (failed when applied - ignore)

A confirmed lesson that recurred alongside failure. Kept for the maintainer to review.

_none_
