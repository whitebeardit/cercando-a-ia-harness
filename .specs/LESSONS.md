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
- evidence: assets/saidas/livro-marketplace.txt:1 + book/*.md title: (16 arquivos) (tools) · recontado em 13/11/2026 em c800aa3^: 11 capitulos e 29 paineis com a versao no titulo; 16 e o total de arquivos de book/ que o commit tocou (L-078)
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

### L-020 - Gate que declara não cobrir uma forma é onde a lição reincide: o check-capturas listava os blocos inline como 'não conferidos' e foi neles que um cut escondido cortou o settings.json do cap. 4 e quatro capturas do laboratório — cobertura declarada vira a próxima tarefa, não uma nota; e ao ampliar o gate, rode-o antes de consertar, para que o conserto seja medido.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools/` · harmful: 0
- features: 004-hooks-permissoes-rules
- evidence: tools/check-capturas.py:9 (tools/)
- last seen: 2026-09-06T00:45:52Z

### L-021 - Sensor que mede o próprio processo mente em silêncio: o placar de rodadas do cap. 10 lia 'rodada 11' como 1 e contava menções a rodadas de outros capítulos, e nenhum gate lê captura velha (check-capturas compara o gerador consigo mesmo) — quando o gerador de uma captura muda, a captura é regerada no mesmo commit, e a rodada do capítulo que imprime um placar reconta o placar contra a fonte.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `assets/saidas/` · harmful: 0
- features: 010-revisor-independente
- evidence: tools/capture-tree.sh:28 (assets/saidas/)
- last seen: 2026-09-06T00:45:52Z

### L-022 - Garantia 'da plataforma' (proteção de branch, política gerenciada, ruleset) só entra no texto lida na plataforma, com data: a correção da rodada 3 do cap. 1 atribuiu o bloqueio do merge à proteção de branch sem conferir, e a API mostrou a main do serviço real sem proteção uma semana depois — nada disso está em arquivo do repositório, a evidência é a saída da API sanitizada.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/` · harmful: 0
- features: 001-fundacao-antes-do-agente
- evidence: book/01-fundacao-antes-do-agente.md:185 (book/)
- last seen: 2026-09-06T22:35:01Z

### L-023 - Fonte dinâmica conferida numa data é retrato, não garantia: o evidence-checker de agosto confirmou as frases citadas e não viu a atualização da METR (fev/2026) nem a auto memory na mesma página do Claude Code que citava — para toda fonte de classe B/C, procure o que a organização publicou depois da data citada antes de fechar a edição, e registre 'nada posterior' quando não houver.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `docs/referencias.md` · harmful: 0
- features: 097-apendice-h-fontes
- evidence: docs/referencias.md:13 (docs/referencias.md)
- last seen: 2026-09-06T22:35:01Z

### L-024 - Cópia sanitizada tem que preservar a forma do original: o sanitizador juntava duas linhas quando um nome mapeado atravessava a quebra de linha, as cópias ficaram com uma linha a menos e a contagem do capítulo foi conferida contra o artefato errado — compare número e comprimento das linhas do sanitizado com o original na ref pinada, e trate diferença fora das trocas de nome como falha.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools/` · harmful: 0
- features: 003-agents-md
- evidence: tools/sanitize-des.py:22 (tools/)
- last seen: 2026-09-06T22:35:01Z

### L-025 - Hook que deixa passar o que não entende é placa, não catraca: entrada ilegível, caminho fora do formato esperado ou interpretador ausente devem negar (fail-closed) — e a doc da ferramenta diz que timeout e exit ≠ 2 não bloqueiam por si sós, então a prova do hook inclui os casos de falha, não só o feliz.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `.claude/hooks/` · harmful: 0
- features: 004-hooks-permissoes-rules
- evidence: .claude/hooks/check-forbidden-names.sh:31 (.claude/hooks/)
- last seen: 2026-09-07T14:21:09Z

### L-026 - O que uma ferramenta 'não impede' é classe B e envelhece para a frente: a paridade Cursor × Claude Code virou falsa em uma semana — toda comparação entre ferramentas leva produto, superfície, evento, comportamento em falha e data, e o kit que a codifica precisa de versão nova quando a doc muda.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `docs/referencias.md` · harmful: 0
- features: 004-hooks-permissoes-rules
- evidence: docs/referencias.md:42 (docs/referencias.md)
- last seen: 2026-09-07T14:21:09Z

### L-027 - Frase 'literal' se confere por busca exata na fonte (texto ou git log -S no repositório), não por resumo do fetch: a ficha do middleware de contratos registrou em agosto uma mensagem de erro que nunca existiu no código, e o capítulo a citou entre aspas por uma semana.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `docs/referencias.md` · harmful: 0
- features: 006-contratos
- evidence: docs/referencias.md:45 (docs/referencias.md)
- last seen: 2026-09-07T16:05:04Z

### L-028 - Armadilha escrita no contexto canônico do cliente sobre o que a ferramenta faz é afirmação, não evidência: o livro repetiu 'campo novo sem contrato falha em runtime' por uma rodada, e um experimento de cinco minutos com a versão fixada no lockfile mostrou que objeto sem additionalProperties: false aceita campo a mais — garantia de ferramenta se prova rodando a ferramenta na versão em uso, não lendo quem a configurou.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/,assets/des/` · harmful: 0
- features: 006-contratos
- evidence: book/06-contratos.md:61 (assets/des/CLAUDE.md:119) (book/,assets/des/)
- last seen: 2026-09-07T23:18:41Z

### L-029 - Regex de identificador precisa de fronteira que exclua ponto decimal e letra, não só \b: doze dígitos aparecem em coordenada de SVG gerado e em código de catálogo, e o gate reprovou uma figura correta — teste a regex contra um falso positivo de cada classe antes de fechá-la.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `.claude/hooks/` · harmful: 0
- features: 004-hooks-permissoes-rules
- evidence: .claude/hooks/check-forbidden-names.sh:17 (assets/figuras/quatro-casas.svg) (.claude/hooks/)
- last seen: 2026-09-08T13:12:38Z

### L-030 - Gate que só sabe dizer 'zero erros' precisa de um mutante para provar que enxerga: o validador de spec do método não leu um critério em nenhuma das 27 specs deste livro, porque o cabeçalho que o próprio template gera não casa a regex — teste todo gate herdado com uma entrada deliberadamente quebrada antes de citá-lo como garantia.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `.specs/,tools/` · harmful: 0
- features: 009-do-plano-ao-verifier
- evidence: assets/saidas/tlc-validador-mutante.txt (tlc-spec-driven 3.3.0 validate_spec.py) (.specs/,tools/)
- last seen: 2026-09-09T02:02:39Z

### L-031 - Edição que aborta numa asserção não grava nada: confira a correção no artefato (o arquivo, o PDF), nunca no comando que você acha que rodou — reportei um bloqueante como corrigido depois de um script que morreu antes do write.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book/,tools/` · harmful: 0
- features: 009-do-plano-ao-verifier
- evidence: book/09-do-plano-ao-verifier.md:164 (rodada 4 → reverificação) (book/,tools/)
- last seen: 2026-09-09T02:36:14Z

### L-032 - Reformatar arquivo inteiro por script trata metadado como prosa: o reenrolamento juntou o front matter YAML de dois capítulos e ele saiu impresso no PDF e no EPUB, com make check e check-forma em zero — toda transformação em massa precisa de um gate que conheça a estrutura do arquivo, não só o conteúdo.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book/,tools/` · harmful: 0
- features: 010-revisor-independente
- evidence: book/09-do-plano-ao-verifier.md:1 e book/10-revisor-independente.md:1 (commit c20b1ca) (book/,tools/)
- last seen: 2026-09-09T11:16:56Z

### L-033 - Regex de limpeza com count=0 apaga tudo o que casa, inclusive o que você não viu: um sub() que eu tinha deixado no script para tirar prefixos removeu a palavra 'Não' de uma ressalva e inverteu o sentido da ficha — toda edição por script precisa de diff lido antes do commit, e sub() de limpeza precisa de count explícito.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `docs/,tools/` · harmful: 0
- features: 011-ruido-para-sinal
- evidence: docs/referencias.md:53 (rodada 3 → reverificação) (docs/,tools/)
- last seen: 2026-09-09T12:44:12Z

### L-034 - Contra-verificar o achado não basta: o conteúdo da correção também precisa de fonte — adotei de uma revisão externa a frase 'publica o evento de saída' e o serviço é pull-only, então escrevi um fato falso ao consertar um problema real.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/,.specs/plans/` · harmful: 0
- features: 012-busca-por-traceid
- evidence: book/12-busca-por-traceid.md:105 (rodada 5) (book/,.specs/plans/)
- last seen: 2026-09-09T18:30:18Z

### L-035 - Gate que compara só o programa de cada estágio aprova a divergência que mais importa (URL impressa, caminho local executado): compare os argumentos e prove com um mutante embutido antes de julgar — e um gerador de evidência com '|| true' engole exatamente a falha que a evidência existe para mostrar.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools/` · harmful: 0
- features: 090-apendice-a-arvore
- evidence: tools/capture-tree.sh:52 (HEAD d51df2f) + tools/check-capturas.py:64-75 (tools/)
- last seen: 2026-09-10T21:05:45Z

### L-036 - Número medido do kit que vive em prosa (contagem de linhas na tabela B.1) escapa da revisão por diff do bump, que só relê capítulos cujos painéis mudaram: a 0.5.2 passou com três contagens da 0.5.1 — a cada bump, remedir todo número em prosa que aponta a tag, não só os painéis.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/,.specs/` · harmful: 0
- features: 091-apendice-b-modelos
- evidence: book/91-modelos.md:28,31,33 (HEAD 2be2481) + .specs/STATE.md 'Onda 5' (revisão por diff dos painéis) (book/,.specs/)
- last seen: 2026-09-11T11:48:00Z

### L-037 - Spec de apêndice que herda a estrutura de capítulo (caixa Honestidade obrigatória, caso real, 'você consegue') produz referência em voz de argumento com 2-3x mais remissões; o leitor-teste avaliou consulta e não leitura corrida, e o fundador leu corrido — cada tipo de texto precisa de regra própria no guia e de gate próprio (check-apendice.py), e o leitor-teste de apêndice responde às duas perguntas.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/9*.md,docs/guia-de-estilo.md` · harmful: 0
- features: 093-apendice-d-plugin
- evidence: docs/guia-de-estilo.md (sem seção Apêndice até 12/09) + specs 090-095 (caixa .honesto obrigatória) + AD-042 (book/9*.md,docs/guia-de-estilo.md)
- last seen: 2026-09-12T14:45:14Z

### L-038 - Afirmar 'nada cobre X' (ausência de catraca) sem grep de X em TODOS os hooks e no deny da tag gera fato falso no remédio de um achado — antes de escrever 'nada cobre', rodar git grep -n X <tag> -- hooks/ templates/ e citar a linha; a catraca pode estar no hook que o parágrafo não menciona (guard-bash negava --no-verify enquanto o texto dizia que nada negava).
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book/*.md,.specs/plans/*revisao-externa*` · harmful: 0
- features: 094-perfil-node-ts
- evidence: book/94-perfil-node-ts.md:136 (rodada 4, 12/09/2026) + hooks/guard-bash.sh:31-32 na kit--v0.5.2 (book/*.md,.specs/plans/*revisao-externa*)
- last seen: 2026-09-12T20:17:59Z

### L-039 - Trocar um ponteiro de seção por prosa exige ler a seção apontada: ao substituir '(C.4)' inventei a razão da ausência ('mede-se em uso') e contradisse a caixa da própria seção, que diz que a falta é erro nosso — remédio de forma vira defeito de conteúdo quando não se abre o alvo do ponteiro.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book/*.md` · harmful: 0
- features: 092-apendice-c-checklists
- evidence: book/92-checklists.md:24 (AD-044, 12/09/2026) (book/*.md)
- last seen: 2026-09-12T21:05:38Z

### L-040 - Passada de forma (coesão, ponte, fecho) é passada de conteúdo disfarçada: ao escrever a oração que liga, inventei quatro fatos numa sessão — razão de uma ordem de middleware, motivo do time do cliente, expectativa de versão pinada em branch e raridade de um termo. Toda oração nova que explique um POR QUÊ exige a mesma conferência na fonte que um número; se a fonte não diz o motivo, a frase fica no observável.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book/*.md` · harmful: 0
- features: 094-perfil-node-ts
- evidence: book/94-perfil-node-ts.md:38,79 · book/93-plugin.md:82 · book/92-checklists.md:94 (rodada 5, AD-044) (book/*.md)
- last seen: 2026-09-12T21:29:21Z

### L-041 - Remédio de revisão que muda a forma de uma entrada (parêntese para o meio, célula mais longa, remissão nova) pode tirá-la do gate em silêncio: compare a contagem de itens conferidos antes e depois (82 → 81 aqui) e cubra a forma nova com mutante antes de fechar.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools/check-remissoes.py` · harmful: 0
- features: 096-apendice-g-glossario
- evidence: tools/check-remissoes.py (ramo de verbete de prosa); .specs/features/096-apendice-g-glossario/validation.md › Reverificação 13/09 (tools/check-remissoes.py)
- last seen: 2026-09-13T14:03:37Z

### L-042 - No zsh, $VAR sem aspas não se divide em palavras (e 'for t in $(cmd)' pode não iterar): uma lista de caminhos ou tags passada assim sai vazia e parece verde — faça a checagem em Python com lista e prove-a com um caso que precisa aparecer antes de afirmar 'nenhum'.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: .specs/plans/2026-09-13-harness-score/revisao-bump-v0.5.3.md (achado 1); commit e6b31c8 (tools)
- last seen: 2026-09-13T15:19:07Z

### L-043 - Gate que só casa chave começando por maiúscula deixou onze citações com chave minúscula ([tlc-spec-driven, 2026], [ts-jest, 2026]…) sem conferência por semanas: quando uma ficha nova entra, confira que o total de citações do gate sobe na mesma quantidade — contagem que não sobe é forma que o gate não lê.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools/check-citations.py` · harmful: 0
- features: 095-apendice-f-perfil-dotnet
- evidence: tools/check-citations.py (regex CIT e PARTIDA com [A-Z]); revisão do apêndice F, 13/09 (tools/check-citations.py)
- last seen: 2026-09-13T19:32:27Z

### L-044 - Mutante que reprova pode reprovar pelo motivo errado: os quatro mutantes de número da H.1 deram exit 1 porque a frase nem era achada (regex com espaço literal; o parágrafo reenrolado quebrou 'de⏎média') — rode o controle primeiro e confira a mensagem de cada mutante, não só o exit; entre palavras de prosa, use \s+.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 097-apendice-h-fontes
- evidence: tools/bibliografia.py (regex da frase da H.1); .specs/features/097-apendice-h-fontes/validation.md › Rodada 8 (tools)
- last seen: 2026-09-13T20:47:21Z

### L-045 - Parser de tabela Markdown que divide a linha em todo '|' corta em silêncio a célula que contém '\|' (título de página, comando com pipe): cinco citações saíram truncadas no PDF com todos os gates verdes — divida com (?<!\\)\|, leia as colunas por posição, reprove linha com número de células errado e tenha um mutante com '\|' dentro da célula.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 097-apendice-h-fontes
- evidence: tools/bibliografia.py:55 (split em todo |); docs/bibliografia.md:59,91,111,113,115; validation.md › Rodada 8 book-reviewer (tools)
- last seen: 2026-09-13T21:11:47Z

### L-046 - Correção de rodada que troca um qualificador ou uma contagem ('no e-book' → 'da edição impressa', 'três famílias') tem de ser medida no artefato que a frase nomeia antes de fechar: o pdffonts do PDF mostrou oito famílias embutidas; e comentário HTML de gerador dentro de documento injetado por render: doc sai impresso se a diretiva não o pular.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 097-apendice-h-fontes
- evidence: book/97-fontes.md (H.3, famílias tipográficas; H.5, cabeçalho do gerador na p. 306); validation.md › Rodada 9 book-reviewer (book)
- last seen: 2026-09-13T21:34:21Z

### L-047 - Caixa de classe D com aprovado= prova fidelidade ao relato, não verificação: diga na caixa o que tem fonte pública e o que é só memória registrada; e, ao inserir uma frase datada no meio de um parágrafo, releia a frase seguinte — 'desde então' e outros anafóricos mudam de antecedente em silêncio.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/*.md` · harmful: 0
- features: 080-sobre-o-autor
- evidence: book/80-sobre-o-autor.md:27-28 ("desde então"); caixa bio-trajetoria; validation.md › Rodada 6 (book/*.md)
- last seen: 2026-09-14T00:44:54Z

### L-048 - Régua de classificação escrita no texto se aplica linha a linha antes de fechar (a de 'analogia' deixava Kwa, experimento com agentes, fora da própria régua); e antes de cortar para caber em página, meça a folga de cada página: o corte tirou uma remissão exigida pela spec numa página com 14 linhas livres.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book/*.md` · harmful: 0
- features: 016-o-que-fica-quando-os-nomes-passarem
- evidence: book/16-o-que-fica-quando-os-nomes-passarem.md (régua da coluna Relação; linha de Kwa; Honestidade); validation.md › Rodada nova — book-reviewer (book/*.md)
- last seen: 2026-09-14T01:12:21Z

### L-049 - Gate de contagem precisa contar o universo inteiro, não só o que casa com a regex: lendo linha a linha, um verbete com o travessão na linha de baixo sumia com 0 erro (M3); e o que não sai impresso (chave de citação, atributo de caixa) não pode contar como prosa (M4).
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 096-apendice-g-glossario
- evidence: tools/check-glossario.py (leitura por linha; prosa com chaves de citação); validation.md › Rodada nova — book-reviewer (M3, M4) (tools)
- last seen: 2026-09-14T01:15:51Z

### L-050 - Mudança em workflow de CI se valida localmente antes do push (yaml.safe_load, ou actionlint): um nome de passo com ': ' virou chave YAML e o run falhou sem executar nenhum job — com os testes todos verdes na máquina, o gate que importava nem começou.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `.github/workflows` · harmful: 0
- features: 000-livro
- evidence: agentic-engineering-kit .github/workflows/ci.yml:34 (run 34798399071, falha antes de qualquer job); commit 629ceef (.github/workflows)
- last seen: 2026-09-14T02:12:57Z

### L-051 - Conserto que muda como um caminho é resolvido muda também o que o programa imprime: a v0.5.4 do apply.sh passou a mostrar o caminho absoluto resolvido, nenhum dos 23 casos do teste conferia a forma da saída, e só a asserção da captura do livro (criados × listados) pegou — teste de CLI confere a saída como o usuário a vê, não só o efeito no disco.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: agentic-engineering-kit apply.sh (kit--v0.5.4: TARGET resolvido com pwd -P e impresso); tools/capture-tree.sh (asserção criados × listados); make saidas do bump (tools)
- last seen: 2026-09-14T02:46:40Z

### L-052 - Reenrolar parágrafos por script é mudança estrutural: no último bloco do apêndice F a linha vazia final ficou por último, a cerca `:::` que fechava a caixa foi descartada, e o pandoc só avisou (Div unclosed) enquanto G e H saíam dentro da Honestidade — conte cercas, linhas de lista e de tabela antes e depois de qualquer reformatação, e leia aviso de Div do pandoc como erro.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: book/95-perfil-dotnet.md (f4bf8a0: `:::` final apagado; 6138e2b restaura); aviso "Div at build/md/95-perfil-dotnet.md … closing implicitly" no make all; reverificação independente do bump (achado 1)
- last seen: 2026-09-14T12:00:00Z

### L-053 - Texto que o leitor copia não pode quebrar no impresso: o Chrome partia `kit--v0.5.6` no hífen em 11 lugares (títulos de painel, terminal, painel de documento), e o pdftotext sem -layout junta a quebra com um hífen só, então a checagem que procurava a quebra literal passou no PDF defeituoso — prove a checagem de forma com o PDF ruim antes de confiar nela.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: tools/filters/tag-inteira.lua + styles/print.css; tools/check-forma.py (mutante: PDF anterior 11 erros, primeira versão da regex 0 — falso verde; PDF novo 0); commit 6138e2b
- last seen: 2026-09-14T12:00:00Z

### L-054 - Teste cujo comentário promete mais do que o laço confere passa com o defeito que promete pegar: o test-hooks.sh dizia provar "que as cópias nos samples são idênticas a hooks/" e comparava só protect-paths e guard-bash, enquanto três cópias do orders-sample tinham ficado para trás desde a v0.2 — ao ler um teste herdado, confronte o cabeçalho com o laço e rode-o contra o defeito que ele diz cobrir.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: agentic-engineering-kit tools/test-hooks.sh (kit--v0.5.6: laço fixo em dois hooks; kit--v0.5.7: todo *.sh com par, 3 falhas antes de sincronizar, 36 ok depois)
- last seen: 2026-09-14T18:00:00Z

### L-055 - Conserto de uma afirmação precisa varrer todos os lugares que dizem a mesma coisa, não só o que a issue cita: o #28 pôs a conferência de formatação na linha "Formatação" da tabela e no "Gate Build" do exemplo, e a linha "Gate" logo acima e o gotcha do mesmo AGENTS.md continuaram dizendo o gate antigo — depois de corrigir, faça grep pelo conceito (aqui, "gate") e leia cada ocorrência; a catraca confere todas.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: kit--v0.5.7 docs/perfil-node-ts.md (linha Gate) → kit--v0.5.8 (42d33c2, gate_formata no test-dotnet.sh); samples/orders-sample/AGENTS.md:18 → kit #31; revisão e reverificação independentes do bump do livro
- last seen: 2026-09-14T18:00:00Z

### L-056 - No zsh, "$var:x" aplica modificador (":a" vira caminho absoluto, ":h" diretório, ":t" nome): `git show $t:agents/…` pediu um objeto inexistente, o grep contou zero, e eu quase recusei um achado certo do revisor — use ${var} antes de ":" e desconfie de contagem zero que confirma o que você esperava.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `tools` · harmful: 0
- features: 000-livro
- evidence: conferência do "desde a versão 0.5.2" do cap. 10 (14/09/2026): "kit--v0.5.1gents/contract-reviewer.md: unknown revision"; refeita com ${t}: a redação entra na v0.5.2
- last seen: 2026-09-14T18:00:00Z

### L-057 - Caixa Honestidade só entra se diz o que o leitor não vai ver rodando ou o que a evidência não prova; o que nós ainda não fizemos é bastidor — onze specs exigiam a caixa sem esse crivo, e o refrão 'quando tivermos, entra aqui' repetido oito vezes lia como rascunho.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 000-livro
- evidence: docs/guia-de-estilo.md:44 (book)
- last seen: 2026-09-16T21:59:14Z

### L-058 - Aviso de reprodutibilidade ('nenhum teste confere X') se prova rodando no kit fixado antes de reescrever a caixa, nunca copiando a caixa anterior — o teste do AsyncAPI existia desde a kit--v0.5.2 e a frase falsa sobreviveu a duas reescritas.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 006-contratos
- evidence: book/06-contratos.md:239 (book)
- last seen: 2026-09-16T21:59:14Z

### L-059 - Conclusão negativa ('não existe medição publicada') exige busca declarada pelo tema no arXiv/Scholar com data e escopo registrados na ficha, e reconferência a cada bump — a de 07/09 não achou dois artigos de jan/fev 2026 sobre o próprio artefato do capítulo.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book` · harmful: 0
- features: 003-agents-md
- evidence: .specs/features/003-agents-md/spec.md:64 (book)
- last seen: 2026-09-17T02:06:13Z

### L-060 - Tirar uma marca de texto de máquina produz a marca vizinha: no piloto do cap. 10 o aforismo cortado voltou mais comprido (pego pelo leitor-teste), a frase longa partida virou fôlego igual (pego pelo piso de variação) e o travessão voltou como vírgula + 'e' em 34 % das frases (pego só pelo revisor) — gate de voz mede a marca e a saída fácil dela, e toda rodada de voz passa por leitor e revisor mesmo com o script em zero.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,tools/check-voz.py` · harmful: 0
- features: 010-revisor-independente
- evidence: .specs/features/010-revisor-independente/validation.md (rodada de voz, AD-055) (book,tools/check-voz.py)
- last seen: 2026-09-19T16:59:54Z

### L-061 - Script de voz em zero, leitor-teste 4/5 e PASS do revisor não provam que o capítulo deixou de soar máquina: o fundador leu o cap. 10 e disse que parecia não ter passado pela detecção, e um detector em contexto limpo achou 104 sinais — as marcas tinham saído e os moldes ficado (dois-pontos virou ', que é'; frase-veredito virou oração pendurada por 'porque'). Rende cortar o veredito em vez de pendurá-lo e decidir onde cada ideia mora; na terceira passada a reescrita começa a oscilar e o que falta só o autor fornece, por entrevista.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,tools/check-voz.py,.claude/agents/detector-de-voz.md` · harmful: 0
- features: 010-revisor-independente
- evidence: .specs/features/010-revisor-independente/leitor-teste-voz.md (três rodadas do detector, AD-055) (book,tools/check-voz.py,.claude/agents/detector-de-voz.md)
- last seen: 2026-09-19T19:18:17Z

### L-062 - Entrevista com o autor vem ANTES da reescrita do capítulo, não depois: no piloto ela corrigiu um fato do livro (os repositórios foram entregues à IA), o arco de uma seção (não houve virada única) e a autoria de uma regra (um membro do time, não o fundador) — e o próprio fundador disse que era para perguntar antes de sair escrevendo e queimar tokens, porque a rodada de revisão devolvia texto ainda escrito para IA ler.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `book,docs/autorizacoes,.claude/agents` · harmful: 0
- features: 000-o-codigo-ficou-barato
- evidence: docs/autorizacoes/entrevista-voz.md (V15, V1b, V22, V14; AD-055) (book,docs/autorizacoes,.claude/agents)
- last seen: 2026-09-20T16:13:21Z

### L-063 - Comprimir fala de entrevista corta o sujeito antes do objeto: ao encurtar, 'Se eu tenho um processo melhor, eu acelero' virou 'com um processo bom, acelera', e cinco 'você' viraram uma tríade nominal — o fato sobrevive, a pessoa some, e é a pessoa que separa texto de autor de texto de máquina; corte o complemento, o advérbio ou o segundo exemplo, nunca o pronome.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,docs/guia-de-estilo.md` · harmful: 0
- features: 010-revisor-independente
- evidence: .specs/features/010-revisor-independente/leitor-teste-voz.md (rodada 6, AD-055) (book,docs/guia-de-estilo.md)
- last seen: 2026-09-20T20:47:17Z

### L-064 - Fala nova do autor reabre decisão já tomada: a D3 (19/09) fixou 'nós' no cap. 10 e, no dia seguinte, o material da V17 entrou em primeira pessoa do singular — com a spec emendada prescrevendo a frase assim, o que transformou o deslize em regra. Ao trazer entrevista nova, releia as decisões do mesmo bloco antes de emendar a spec, e confira a qual episódio pertence cada medida da fala (a caixa nova tinha emprestado 'centenas de arquivos' de um PR rejeitado para o PR que passou).
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book,.specs/features` · harmful: 0
- features: 010-revisor-independente
- evidence: .specs/features/010-revisor-independente/validation.md (verificação da V17, AD-055) (book,.specs/features)
- last seen: 2026-09-20T20:49:04Z

### L-065 - Pergunta de entrevista sem o trecho do livro ao lado se perde: depois de muitas rodadas o autor não reconstrói de memória de onde veio a dúvida. Toda pergunta vai num arquivo com o trecho como está hoje no livro (extraído do arquivo, não parafraseado), a razão em duas linhas e então a pergunta — foi o que o fundador pediu e aprovou em 20/09.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `docs/autorizacoes,book` · harmful: 0
- features: 000-o-codigo-ficou-barato
- evidence: docs/autorizacoes/entrevista-voz.md (D8, 20/09/2026) (docs/autorizacoes,book)
- last seen: 2026-09-20T21:48:34Z

### L-066 - Fala de entrevista pode trocar a etiqueta de autorizacao de uma caixa: o caso do PR grande entrou como autorizacao=propria e, perguntado, o autor respondeu que era de cliente e que aconteceu em mais de um — atributo de evidencia se confirma com ele, nunca se infere do enredo; e quando a instrucao dele sobre nome de cliente for ambigua ('nao podemos cortar os nomes'), nada entra em lugar nenhum ate a confirmacao.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book,docs/autorizacoes` · harmful: 0
- features: 010-revisor-independente
- evidence: docs/autorizacoes/entrevista-voz.md › D11-D12 (AD-055) (book,docs/autorizacoes)
- last seen: 2026-09-21T02:25:49Z

### L-067 - Isentar um bloco do gate por causa do conteudo isenta tambem a forma: as caixas .caso-real ficaram fora da medida de voz porque fato e fonte nao se reescrevem, e acabaram com 21,9 travessoes por mil enquanto a prosa revisada ia a zero — ilhas de texto de maquina dentro do artefato de prova, vistas pelo fundador e nao pelos tres leitores. Isencao de gate vale para o fato, nunca para a sintaxe; o que nao se barra, mede-se no relatorio.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,tools/check-voz.py` · harmful: 0
- features: 000-o-codigo-ficou-barato
- evidence: docs/guia-de-estilo.md › A caixa de caso real também se lê (AD-055) (book,tools/check-voz.py)
- last seen: 2026-09-21T02:53:29Z

### L-068 - Nem todo texto sobre o capitulo e tique: introducao que diz ao leitor o que ele vai encontrar, e ponte que retoma o capitulo anterior, servem ao leitor e ficam; o que sai e a avaliacao de estrutura ('falta por nele...', 'este capitulo fecha X com duas coisas'), que fala do capitulo como quem o revisa. Eu tinha juntado as duas coisas e ia cortar quatro introducoes legitimas no rollout - a distincao e do fundador.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `book,docs/guia-de-estilo.md,.claude/agents` · harmful: 0
- features: 010-revisor-independente
- evidence: docs/guia-de-estilo.md › Introdução de capítulo não é tique (21/09/2026) (book,docs/guia-de-estilo.md,.claude/agents)
- last seen: 2026-09-21T09:34:36Z

### L-069 - Painel renderizado curou o muro de Markdown cru e criou o defeito oposto: a prosa de um arquivo de agente sai na fonte do corpo, dentro de caixa igual as outras, e o leitor perde a fronteira entre o arquivo e o livro. O fundador leu a secao 3 do cap. 10 assim mesmo depois da regra 'painel se le, nao se despeja'. Um painel, um registro: front matter sai sozinho (vira bloco de codigo), instrucao, lista e formato em recortes proprios; a frase antes diz o que e o trecho, a de depois nao o repete; o arquivo inteiro ganha ponteiro para o anexo.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,docs/guia-de-estilo.md,styles` · harmful: 0
- features: 010-revisor-independente
- evidence: docs/guia-de-estilo.md › Documentos injetados (21/09/2026) (book,docs/guia-de-estilo.md,styles)
- last seen: 2026-09-21T17:13:05Z

### L-070 - Cerca de div aberta e nunca fechada nao reprova em gate nenhum e o estrago so aparece no PDF: a epigrafe do cap. 00 saiu do reenrolamento de paragrafo com quatro aberturas e um fechamento, o pandoc engoliu o livro inteiro dentro da div, e o impresso saiu em italico numa coluna de 2,8 polegadas com 578 paginas no lugar de 315. O check-forma acusou 26 paginas ralas sem saber a causa, e o check-cercas so media cerca colada no texto. Toda cerca agora e contada por pilha; e nenhum capitulo se declara pronto sem make pdf rodado depois da ultima edicao de prosa.
- signal: `gate_fail` · recurrence: 1 feature(s) · scope: `book,tools/check-cercas.py` · harmful: 0
- features: 000-o-codigo-ficou-barato
- evidence: tools/check-cercas.py (balanco de cercas, 21/09/2026) (book,tools/check-cercas.py)
- last seen: 2026-09-21T17:28:46Z

### L-071 - Se um corte pede substituicao, o que devia sair era a frase inteira, nao a moldura: comprimir uma avaliacao de estrutura promove-a a maxima. O detector pediu para cortar o paragrafo que explicava o leiaute da secao 3; ele foi comprimido em doze palavras e virou a frase mais citavel do trecho. Na mesma passada, tirar 'Sao quatro campos.' deixou o desfile campo a campo intacto, e absorver duas frases de apresentacao comprou fluidez com as duas ultimas frases curtas da secao — molde visivel trocado por molde audivel. Convencao do livro inteiro se declara uma vez, no 'como ler' da abertura, como ja se faz com a cena composta.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `book,docs/guia-de-estilo.md` · harmful: 0
- features: 010-revisor-independente
- evidence: .specs/features/010-revisor-independente/leitor-teste-voz.md (rodada 9, AD-055) (book,docs/guia-de-estilo.md)
- last seen: 2026-09-21T17:42:29Z

### L-072 - Regua feita medindo o proprio livro so descobre o que o livro ja faz: conferida contra uma lista externa (no-ai-slop, de Peter Yang, registrada no vault em dicas-de-ia/no-ai-slop), apareceram duas familias que nenhum gate media — negrito decorativo no meio da frase (piloto aprovado em 0,4 e 0,0 por mil; cap. 12 em 9,2) e metadiscurso interpretativo. Seis outras familias mediam zero e viraram catraca na lista proibida, que e o uso certo de uma lista externa: guardar o que ainda nao aconteceu. Antes de declarar uma regua pronta, confira-a contra uma lista que outra gente escreveu.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `tools/check-voz.py,tools/check-forbidden-words.py,docs/guia-de-estilo.md` · harmful: 0
- features: 010-revisor-independente
- evidence: docs/guia-de-estilo.md › Conferencia externa (27/09/2026) (tools/check-voz.py,tools/check-forbidden-words.py,docs/guia-de-estilo.md)
- last seen: 2026-09-27T17:59:47Z

### L-073 - Bloqueio herdado de sessao anterior e uma alegacao, nao um fato: tres sessoes escreveram 'Paperclip sem registro (Unauthorized)' e eu repeti a terceira sem testar, depois de o fundador ja ter dito que tinha resolvido. A causa era o cabecalho — a API quer Authorization: Bearer, e com X-API-Key responde 403 — e o registro da AD-055 ja existia havia seis dias. Antes de repetir um bloqueio que veio do historico, reconfira; e nunca reescreva um campo que a API devolve truncado, porque o que nao da para ler e o que se apaga.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `.specs/STATE.md,AGENTS.md` · harmful: 0
- features: 000-livro
- evidence: .specs/STATE.md › AD-055 (27/09/2026), WHI-105 (.specs/STATE.md,AGENTS.md)
- last seen: 2026-09-27T18:13:37Z

### L-074 - O detector de voz roda antes de a PERGUNTA ser escrita, nao so antes da reescrita: no cap. 01 eu escrevi seis perguntas lendo o capitulo sozinho, e o relatorio dele apontou tres enderecos de maior retorno dos quais DOIS nao estavam la — a cena de quando se percebeu que nao havia linha de base (o paragrafo que ele elege como um dos dois mais humanos do capitulo, contado de fora) e a decisao de nao ensaiar o restore. Quem escreve as perguntas e quem escreveu o texto, e enxerga o que quis dizer; a leitura em contexto limpo e que diz onde falta gente. Ordem do lote: detector -> perguntas a partir do relatorio -> respostas verbatim -> reescrita.
- signal: `spec_precision_gap` · recurrence: 1 feature(s) · scope: `AGENTS.md,docs/autorizacoes` · harmful: 0
- features: 001-fundacao-antes-do-agente
- evidence: .specs/features/001-fundacao-antes-do-agente/leitor-teste-voz.md (rodada 1, 27/09/2026) (AGENTS.md,docs/autorizacoes)
- last seen: 2026-09-27T18:57:07Z

### L-075 - Artefato que o fundador precisa reabrir nao mora em build/ nem no scratchpad: as onze perguntas da entrevista existiam so como PDF numa pasta ignorada pelo git, com a fonte Markdown num diretorio temporario que foi apagado, e em 01/10 ele perguntou onde estavam. Fonte de pergunta e de resposta vai versionada em docs/autorizacoes/ (fora do snapshot publico e isenta do hook de nomes), e o PDF vira saida descartavel de um script (tools/perguntas-pdf.sh). Regra geral: se o artefato tem de sobreviver a sessao, ele tem de estar no git.
- signal: `spec_deviation` · recurrence: 1 feature(s) · scope: `docs/autorizacoes,tools` · harmful: 0
- features: 001-fundacao-antes-do-agente
- evidence: docs/autorizacoes/perguntas-cap01-e-cap10.md (01/10/2026) (docs/autorizacoes,tools)
- last seen: 2026-10-01T22:29:53Z

### L-076 - Gate que corre numa direcao so deixa passar a volta: o check-glossario media que todo verbete do G.1 aparece na prosa, e nunca que todo jargao da prosa tem verbete. Um leitor de ponta a ponta achou o buraco em 01/10/2026 — descobriu o glossario no fim do livro, e dos termos que citou um (mutation score, cap. 09) nao tem verbete nenhum. A varredura dos italicos achou 27 termos de jargao sem entrada. Ao escrever um gate de cobertura, pergunte qual das duas direcoes ele mede e escreva a outra no mesmo dia, nem que seja como aviso.
- signal: `surviving_mutant` · recurrence: 1 feature(s) · scope: `tools/check-glossario.py,book` · harmful: 0
- features: 096-apendice-g-glossario
- evidence: tools/check-glossario.py › sem_verbete() (01/10/2026) (tools/check-glossario.py,book)
- last seen: 2026-10-01T22:35:42Z

### L-077 - Contagem tirada do git log nesta maquina passa pelo hook do rtk, que trunca a saida: em 02/11 o registro do editor contou 36 commits de setembro, todos Opus 5, quando eram 260 (161 Fable 5.1, 98 Opus 5, 1 Fable 5), e o fecho do livro afirmou uma troca de modelo em outubro que nao houve. Quantidade tirada do git (commits, datas, autoria) se conta com rtk proxy git log, e o numero vai para o registro com o comando. E o add do scripts/lessons.py do tlc, rodado em 12/11 para registrar esta licao, podou 73 licoes do arquivo (window_days); restaurado da HEAD e reaplicado a mao: depois de qualquer add, grep -c '^### L-' .specs/LESSONS.md tem de subir de um.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `git log,rtk,STATE.md,entrevista-voz.md,scripts/lessons.py` · harmful: 0
- features: 016-o-que-fica-quando-os-nomes-passarem
- evidence: book/16:75-76; validation.md rodada 6 e reverificacao (12/11/2026) (git log,rtk,STATE.md,entrevista-voz.md,scripts/lessons.py)
- last seen: 2026-11-12T19:00:00Z

### L-078 - Numero herdado de uma licao ou de uma regra nao e contagem: em 12/11/2026 tres fatos entraram na primeira pessoa do fundador, no cap. 02, vindos de registro secundario e sem recontagem no git — dezesseis arquivos com a versao errada no titulo (eram 11 capitulos e 29 paineis; 16 era o total de arquivos que o commit tocou, copiado da L-010), duas sessoes seguidas anotando na STATE.md (a nota estava no plano de uma revisao, e de uma segunda sessao nao ha artefato) e um desde entao que errava a data em tres dias. O revisor conferiu no git e reprovou. Texto em primeira pessoa de uma pessoa real so leva o que o artefato primario mostra (git show, git grep na ref, a mensagem do commit), com o comando no registro; licao, regra e nota de estado apontam onde procurar e nao sao a fonte. E reescrita que acrescenta caso real mede o teto de paginas da spec antes de pedir revisao: as tres passagens levaram o capitulo de 17,6 a 18,3.
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `book/02,entrevista-voz.md,LESSONS.md,git` · harmful: 0
- features: 002-onde-cada-coisa-vive
- evidence: book/02 (passagens das secoes 1, 2 e 7); validation.md da feature 002, rodada 8 (12/11/2026); entrevista-voz.md Bloco J item 7 (book/02,entrevista-voz.md,LESSONS.md,git)
- last seen: 2026-11-13T12:00:00Z

### L-079 - Passada de corte apaga frase que uma revisao anterior pediu: em 25/11/2026, no lote de voz do cap. 11, o corte dos paragrafos de fecho depois de painel levou junto a ponte "pre-condicao" (pedida na revisao de 09/09) e uma oracao da caixa Honestidade. Antes de cortar, procurar a frase no validation.md da feature; na mesma rodada, "tres decisoes de desenho" foi escrito sem contar no plano (eram oito) e um relato marcado "inventado: tudo" entrou com um "Prossiga" que nao era confirmacao do fato
- signal: `ac_gap` · recurrence: 1 feature(s) · scope: `book/11,validation.md,entrevista-voz.md` · harmful: 0
- features: 011-ruido-para-sinal
- evidence: validation.md da feature 011, rodada de 25/11/2026 (1 bloqueante e 4 altas); entrevista-voz.md Bloco J itens 93 e 94 (book/11,validation.md,entrevista-voz.md)
- last seen: 2026-11-26T12:00:00Z

## Quarantined (failed when applied - ignore)

A confirmed lesson that recurred alongside failure. Kept for the maintainer to review.

_none_
