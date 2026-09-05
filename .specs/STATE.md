# STATE

## Decisions

### AD-001
- **Decision**: Markdown é a fonte única do livro; EPUB 3 (Kindle), PDF de impressão, HTML e DOCX saem do mesmo texto via Pandoc.
- **Reason**: KDP aceita EPUB para e-book e PDF com fontes embutidas para paperback (help do KDP, verificado 2026-08-29); um só texto, zero drift.
- **Trade-off**: Layout de impressão limitado ao que CSS paginado (Paged.js) entrega; LaTeX/Typst só como fallback.
- **Scope**: todo o repositório
- **Date**: 2026-08-29
- **Status**: active

### AD-002
- **Decision**: Trim 7 × 10 in, P&B, papel branco, sem sangria; margens interna 0,875 in, externa 0,625 in, topo 0,75 in, pé 0,875 in.
- **Reason**: livro técnico ~250 pp precisa de 88 colunas de código e tabelas de 4 colunas; gutter já cobre a faixa 301–500 pp.
- **Trade-off**: formato menos comum que 6 × 9; custo de impressão um pouco maior.
- **Scope**: `styles/print.css`, capa
- **Date**: 2026-08-29
- **Status**: active

### AD-003
- **Decision**: Código e saídas são injetados de repositórios em referência pinada (`book.yaml`: `kit.ref`, `des.ref`), nunca digitados à mão.
- **Reason**: o que o leitor lê é o que existe; bump de ref é PR com re-revisão dos capítulos afetados.
- **Trade-off**: escrever exige diretivas em vez de colar código.
- **Scope**: `book/**`, `tools/inject.py`
- **Date**: 2026-08-29
- **Status**: active

### AD-004
- **Decision**: Clientes anônimos por padrão; nome só com autorização escrita registrada em `docs/autorizacoes/`; números só com `aprovado=` em `numeros.md`.
- **Reason**: decisão do autor e política de evidência classe D.
- **Trade-off**: casos perdem cor local; ganham reprodutibilidade e segurança jurídica.
- **Scope**: `book/**`, `assets/des/**`, hooks
- **Date**: 2026-08-29
- **Status**: active

### AD-005
- **Decision**: Tipografia do miolo: Source Serif 4 + JetBrains Mono + Audiowide (SIL OFL), embutidas no PDF; capa segue o design system Whitebeard.
- **Reason**: KDP exige fontes embutidas; Hans Kendrick (corpo do design system) não tem licença de embed confirmada.
- **Trade-off**: miolo não usa a fonte de corpo do design system.
- **Scope**: `styles/print.css`, `assets/fonts/`
- **Date**: 2026-08-29
- **Status**: active

### AD-006
- **Decision**: O repositório do livro é construído com o método que ensina: `AGENTS.md`, `.specs/` do tlc-spec-driven (cada capítulo = feature), DoR de capítulo, gates em script, `book-reviewer` independente, hooks que bloqueiam nomes e números não autorizados.
- **Reason**: pedido do autor ("precisa ter a spec deste repositório"); o livro é a prova do próprio método.
- **Trade-off**: cerimônia por capítulo.
- **Scope**: todo o repositório
- **Date**: 2026-08-29
- **Status**: active

### AD-007
- **Decision**: Este repositório é também um marketplace do Claude Code: `kit` (github whitebeardit/agentic-engineering-kit, **ref pinada**; à época `kit--v0.5.0`; desde 03/09 `kit--v0.5.1`, sincronizada com `book.yaml › kit.ref`) e `tlc` (git-subdir do repositório Tech Leads Club, `main` — rastreia, nunca vendorizado).
- **Reason**: o leitor instala o plugin do livro com um comando; o tlc é sempre o original.
- **Trade-off**: dependência de repositórios externos.
- **Scope**: `.claude-plugin/marketplace.json`
- **Date**: 2026-08-29
- **Status**: active

### AD-008
- **Decision**: Figuras estáticas (SVG impresso / PNG 300 DPI Kindle) geradas de `.mmd` no build; mermaid proibido no texto final; tabelas com 5+ colunas viram lista no EPUB.
- **Reason**: Kindle não renderiza mermaid nem confia em cor.
- **Trade-off**: figuras precisam de build.
- **Scope**: `book/**`, `assets/figuras/`, `tools/filters/wide-tables.lua`
- **Date**: 2026-08-29
- **Status**: active

### AD-009
- **Decision**: O eixo do livro é o processo, stack-agnóstico; stacks entram como perfis em apêndice (Node/TypeScript do serviço real; .NET do kit).
- **Reason**: o gap do leitor é organização e escala, não linguagem.
- **Trade-off**: menos profundidade em cada stack.
- **Scope**: sumário
- **Date**: 2026-08-29
- **Status**: active

### AD-010
- **Decision**: O fio condutor é um serviço de enriquecimento de dados em produção, construído com IA, apresentado anônimo; trechos só via `make des-sync` (`assets/des/`, sanitizados), com acordo verbal registrado e formalização antes da revisão externa.
- **Reason**: caso real com os artefatos que o livro ensina; autorização por escrito é gate de M6.
- **Trade-off**: até a formalização, o repo fica privado e o serviço não é nomeado.
- **Scope**: `assets/des/`, `docs/mapa-des-livro.md`, `docs/autorizacoes/`
- **Date**: 2026-08-29
- **Status**: active

### AD-011
- **Decision**: O laboratório público do leitor é o kit (`samples/orders-sample` .NET hoje; `samples/enrichment-lab` Node/TS no kit v0.3, espelhando a arquitetura do serviço real).
- **Reason**: o serviço real não é executável por terceiros.
- **Trade-off**: dois laboratórios para manter.
- **Scope**: sumário, apêndices E/F
- **Date**: 2026-08-29
- **Status**: active

- **AD-012 (2026-08-29)** — Base científica **dentro** do capítulo que ela sustenta (nunca um capítulo/interlúdio "de teoria" antes):
  seção curta "O que já foi medido", citação inline `[Chave, ano]`, detalhes em caixa técnica, limites em caixa Honestidade,
  lista completa no Apêndice H. Toda chave existe em `docs/referencias.md`, verificada na fonte por `evidence-checker` com
  nível de confiança; número no corpo só com confiança alta. Gate: `tools/check-citations.py`. Motivo: decisão do fundador
  ("sem deixar a leitura pesada, mas com a base necessária") e política de evidência classes B/C.

- **AD-013 (2026-08-30)** — Documento Markdown injetado (contexto canônico, spec, tasks, relatório do Verifier, skill, agente)
  entra como **painel renderizado** (`render: doc`): cabeçalho repositório · caminho, títulos internos como rótulos (fora do
  sumário), front matter como bloco yaml, tabelas reais, links relativos como texto. Cru só quando a sintaxe é a lição.
  Código continua como bloco de código. Motivo: legibilidade (Kindle e impresso; −5 pp no livro) e o painel expôs cortes
  errados que o texto cru escondia. Aprovado pelo fundador após piloto no cap. 09.

### AD-014 — Um laboratório executável no texto: Node/TypeScript (`samples/enrichment-lab`); .NET vira apêndice F
**Data**: 2026-08-30 · **Decisão do fundador** · supersede AD-011 (dois laboratórios); AD-009 (eixo = processo) mantido.
**Decisão**: o texto dos capítulos injeta código de um único laboratório, `kit:samples/enrichment-lab` (Node 22 LTS, TS strict,
npm, jest + ts-jest, supertest, express + express-openapi-validator, Ajv 2020-12, @faker-js/faker, dependency-cruiser, eslint 9 +
prettier), sintético e escrito do zero, espelhando a arquitetura e as práticas do serviço real (POST /v1/eventos → Ajv → 202 →
fila FIFO em processo → worker → guardas → merge por unidade → gravação condicional por versão → store em memória; GET com
ETag/304; DLQ). `samples/orders-sample` (.NET) continua no kit, sustenta o e-book .NET e vira o apêndice F ("Perfil .NET").
Regras `RN-ENR-001..005`; a **RN-ENR-004** faz o papel da RN-ORD-012 (cláusulas ING-01..07; `DomainRuleViolation(ruleId,
motivo)` logada pelo worker). Legado = `legacy/calcula-apto.js` (2015, CommonJS, sem tipos) com characterization por snapshot
(faker seed fixo; `jest --ci` falha sem baseline; `npm run baseline` só humano; hook bloqueia `.snap` e `jest -u`).
Arquitetura = dependency-cruiser embrulhado em teste jest. Contrato = OpenAPI 3.0.3 + JSON Schema 2020-12 + AsyncAPI 3.0.
Rampa = tsconfig strict + eslint por regra com dono/data. Gate = `tsc --noEmit && eslint && jest --ci`.
**Por quê**: o leitor lê o serviço real e roda o laboratório na mesma linguagem; o piloto do `leitor-teste` (persona: 16 anos, JS,
Claude Code no básico) entendeu os conceitos do cap. 07 e não soube o primeiro passo em 4 de 5 itens por causa do exemplo .NET.
**Escopo**: kit v0.3 (fases 0–3 do plano), rebase dos caps. 02–10 (fase 5), tag `v0.4.0-m4a`. Plano: local, fora do repositório.

### AD-015 — Parte IV sobre o kit v0.4: dois capítulos, números aprovados e demonstração real no laboratório
**Data**: 2026-08-30 · **Decisão do fundador** (cifras exatas; reuso dos casos 4 e 8 com ângulo novo).
**Decisão**: cap. 11 "Ruído → sinal" (três perguntas por sinal + amostragem por regra; casos 3, 5, 6, 27; `telemetry-cost-auditor`
e `alert-auditor` com execuções reais) e cap. 12 "Sub-agentes de logs e traceId" (logs primeiro → `trace_flags` → traces →
linha do tempo → um próximo movimento; casos 7, 24, 8, 4; `trace-finder` + `debug-prod`; demonstração real no laboratório
via `tools/lab-trace-finder.cjs`). Números do vault aprovados e registrados em `docs/autorizacoes/numeros.md`
(`aprovado=2026-08-30` nas caixas). Referências novas verificadas: `[W3C Trace Context, 2021]`, `[OpenTelemetry, 2026]`,
`[Beyer et al., 2016]` (alta), `[Majors et al., 2022]` (baixa — só paráfrase), `[Grafana Cloud docs, 2026]` (unidade de
cobrança, com ressalva de fornecedor). Apêndice E = `book/94-perfil-node-ts.md`.
**Por quê**: a Parte IV foi prometida nos caps. 05, 07 e 10; os artefatos do serviço real e do kit v0.4 já existem sanitizados.
**Escopo**: `book/11-*.md`, `book/12-*.md`, `book/94-*.md`, `.specs/features/{011,012,094}-*`. Plano: local, fora do repositório.

### AD-016 — Abertura (cap. 00): casos próprios do autor sem atribuição, epígrafe só-CSS e `autorizacao=propria`
**Data**: 2026-08-30 · **Decisão do fundador** (título definitivo "O código ficou barato"; lista SES/SNS/SQS/Lambda fica;
material verbatim da sessão 3 da entrevista).
**Decisão**: cap. 00 = `book/00-o-codigo-ficou-barato.md`, feature `.specs/features/000-o-codigo-ficou-barato/` (coexiste
com `000-livro`; nenhum script parseia o prefixo; cap. 80 futuro = `080-sobre-o-autor`). Epígrafe = construto novo, só CSS
(`::: {.epigrafe}` + `[— …]{.assinatura}`; regras em `styles/{print,epub}.css`; zero Lua — `boxes.lua` e `check-forma.py`
ignoram a classe). Casos `bio-escala` e `bio-generalizacao`: classe D, fonte = a entrevista, `autorizacao=propria`
(vocabulário novo na política — experiência do próprio autor, nunca lida como autorização da empresa); zero atribuição
organizacional; guarda de grep (`times`/`chapters`/`fintech` + blocklist via hook). Sem artefato injetado: LIVRO-02 vale
por vacuidade; LIVRO-05 atendido pelas caixas. `[Martin, 2026]` criada com URL verificada (alta nos 280 primeiros
caracteres; média na cauda — aspas só no trecho alto). Fecho em prosa com a frase curta, sem aspas e sem assinatura
(hierarquia registrada na entrevista).
**Por quê**: a abertura é relato do autor (sessões 2–3 aprovadas), não caso de cliente; as regras de segurança do fundador
("é uma vulnerabilidade falar disso") exigem mecanismo, não intenção.
**Escopo**: `book/00-*.md`, `.specs/features/000-o-codigo-ficou-barato/`, `styles/`, `docs/politica-de-evidencia.md`,
`docs/referencias.md`. Plano: `.specs/plans/2026-08-30-cap-00-o-codigo-ficou-barato.md`.

### AD-017 — Cap. 13: as lições voltam ao kit antes do capítulo; procedência carimbada pela ferramenta
**Data**: 2026-08-31 · **Decisão do fundador** (consertar antes de escrever; só o diagrama, sem ilustração).
**Decisão**: as seis lições generalizáveis do repo do livro viraram `docs/licoes-do-metodo.md` no **kit v0.5.0**
(L-002 e L-003 são de impressão e ficaram; L-001 foi absorvida) — o capítulo conta a história resolvida, não a
dívida. Regra da operação: **só adicionar arquivos ao kit**, para não mover painéis já publicados; não-regressão
provada por `make stats` antes/depois do bump de `kit.ref`. Cap. 13 = `book/13-kit-como-plugin.md`, casos 10 (eixo,
inédito), 18/17/9 (ângulos novos) e **`livro-03`** (novo no inventário: este repo como 2º repo e como catálogo).
**Procedência**: a ref **nunca** se escreve à mão no `title:` — `tools/inject.py` a carimba e agora a põe em code
span (`titulo()`), porque o `--` virava travessão na impressão; `tools/capture-tree.sh` ganhou `sha_de()`, que aborta
se o arquivo capturado tiver mudança não commitada. Lição **L-010** registrada.
**Por quê**: o revisor bloqueou uma captura que declarava um commit sem o conteúdo mostrado; a varredura achou o
mesmo defeito em 16 arquivos (títulos dizendo `kit--v0.4.0` enquanto injetavam de v0.5.0).
**Escopo**: kit `docs/licoes-do-metodo.md`; livro `book/13-*.md`, `.specs/features/013-*`, `tools/{inject.py,capture-tree.sh}`,
`.claude-plugin/marketplace.json`, `assets/figuras/duas-rotas.*`. Plano: `.specs/plans/2026-08-30-cap-00-*.md` (substituído).

### AD-018 — Cap. 14: a lacuna do capítulo é medida no próprio disco, e a medição foi refeita três vezes
**Data**: 2026-08-31 · **Decisão do fundador**: autorizações resolvidas (cliente A por aceite escrito, produtos C e D
autorizados); sem mexer no sanitizador.
**Decisão**: cap. 14 = `book/14-governanca-multi-repo.md`, casos **37** (carga: ondas de adoção, cliente A), **38**
(repositório dedicado e combinado de escrita), **28** (ondas de produção, produto C) e **29** (o critério mora no
repo). Casos **30 e 31 ficam fora** mesmo autorizados — são matéria dos caps. 04/05 e 06: autorização destrava o
uso, não muda o capítulo a que o caso pertence. O segundo repositório do cliente entra **descrito, não mostrado**
(o sanitizador cobre um repositório só) — limitação declarada na Honestidade.
**Evidência**: a lacuna do capítulo é medida, não afirmada — e a medição errou duas vezes antes de acertar.
Provar que um artefato instalável nunca foi instalado exige a **assinatura do conteúdo**, não o nome (a instalação
renomeia: `AGENTS.root.md` → `AGENTS.md`); e contagem por profundidade de busca é artefato do comando. A medição
final conta repositórios git e afere com `git ls-files`: **oito** versionam um `AGENTS.md`, dois têm `.claude/`,
**um** versiona o enforcement. Registrada como **L-011**.
**Por quê**: o capítulo cumpre promessas feitas nos caps. 06 e 08 ("o contrato como código, no repositório dono") e
mede o que aconteceu com a rota do repositório que o cap. 13 descreveu.
**Escopo**: `book/14-*.md`, `.specs/features/014-*`, `docs/autorizacoes/{cliente A, produto-c, produto-d}`,
`docs/inventario-casos.md` (casos 37 e 38), `tools/capture-tree.sh`, `assets/figuras/ordem-entre-servicos.*`.

### AD-019 — Cap. 15: a régua serve para se localizar, o critério de entrada vira exemplo declarado, e o comando impresso vira gate

**Contexto.** Último capítulo do corpo do livro. A tabela das 7 fases é a peça central e a menos injetável — o plano
já apontava a §2 como o ponto mais vulnerável, pelo mesmo padrão do cap. 14 (maior densidade normativa, menor
densidade de artefato). Três leituras independentes rodaram antes da revisão: `evidence-checker` sobre as §§ 2 e 6,
`leitor-teste` no capítulo e `leitor-teste` no apêndice E (o único artefato aprovado que nunca tivera leitura de
persona).

**Decisões.**
1. **A régua da §2 passa a servir para duas coisas.** O leitor-teste travou na pergunta dirigida — sabia testar um
   critério, não sabia qual era o dele. A regra "pare na primeira linha cujo critério você não consegue provar hoje"
   resolve a localização com a tabela que já estava lá, sem fonte nova.
2. **O critério de entrada da §2 é exemplo declarado, não prática nossa.** A primeira redação apresentou um como
   sendo o nosso — invenção, e da espécie que o repo proíbe. O texto agora diz que o nosso é a coluna de semanas
   que o próprio capítulo critica, e o modelo vem rotulado como modelo.
3. **"Segunda equipe operando" deixa de ser beco sem saída para equipe pequena.** Vira o caso exemplar do título:
   a fase 5 é onde uma organização de um time decide não escalar, por escrito, com o gatilho que a reabre.
4. **O painel da lição sai da §6 e entra na §7.** Na §6 ele dizia pela terceira vez o mesmo princípio; na §7 ele
   prova o loop da quinzena — lição confirmada vira regra distribuída — em vez de descrevê-lo.
5. **A caixa `.honesto` passa a ter critério escrito** (`docs/guia-de-estilo.md`): lacuna do método, limite da
   evidência ou regra que furamos; nunca pendência administrativa. As 18 caixas do livro foram auditadas por ele.
6. **O comando impresso numa captura vira gate** (`tools/check-capturas.py`, ligado ao `make check`): compara os
   estágios do pipeline impresso com os do executado. Achou de imediato um defeito no cap. 14 já aprovado (um `sed`
   e um `sort` invisíveis) e outro na captura nova deste capítulo. Lição L-012.
7. **O placar de rodadas do cap. 10 deixa de emitir veredito.** A heurística procurava `**Overall ✅` e marcava
   reprovação em todo `validation.md` de outro formato — dizia que capítulos aprovados tinham falhado. Passa a medir
   só o número de rodadas, que é o que sustenta a tese, e a prosa do cap. 10 foi alinhada ao painel.

**Consequência.** O capítulo fecha em 15,2 pp (teto 16), o corpo do livro fecha em 15 capítulos, e ficam registradas
duas dívidas de conteúdo: a fase 4 do `docs/fases-checklist.md` do kit não tem linha de critério (está só no vault) e
o apêndice E precisa de reforma estrutural (organizado pelo repositório, não pelo leitor; sem catraca da Parte II).
### AD-020 — Apêndices A–D e F–H: o carimbo de versão vira obrigação da ferramenta, a bibliografia é gerada e contada, e a única isenção do hook é a captura que o prova

**Contexto.** Três rodadas de revisão (4, 5 e 6) e uma leitura de teste (A, B, D, F, H) sobre os apêndices escritos em
01/09. O padrão registrado na L-015 repetiu-se em todas: o defeito novo nasce na frase escrita para corrigir o
anterior ("os dois primeiros", "os outros quatro", "nos seis blocos do laboratório"). Três achados eram sistêmicos,
não de frase: (1) **25 dos 86 painéis do kit saíam sem carimbo de versão**, porque o `inject.py` só carimbava título
sem `title:` ou com `{ref}` — o A, o G e o H afirmavam o contrário; (2) o apêndice de fontes **não imprimia
bibliografia nenhuma** e trazia as contagens de confiança de cabeça (34/12/2; a tabela tem 35/11/2); (3) a
demonstração do hook de nomes no cap. 04 imprimia `exit=0` desde que a conta fictícia entrou na allowlist no mesmo
commit que aprovou o capítulo — a demonstração deixou de demonstrar e ninguém viu por cinco marcos.

**Decisão.**
1. O carimbo é da ferramenta: `tools/inject.py` acrescenta ` (kit @ {ref})` a todo título de `snip: kit:` sem `{ref}`
   e **levanta erro** se um painel do kit sair sem a tag. Zero de 86 sem carimbo no build.
2. A bibliografia é gerada (`tools/bibliografia.py` → `docs/bibliografia.md`, injetada na H.5) e o mesmo script
   **reprova o `make inject`** se o total ou a contagem por confiança escritos no H divergirem da tabela. Uma linha da
   tabela tem um `|` a mais numa célula: o script procura a célula de confiança em vez de fixar a coluna.
3. O hook de nomes tem **uma** isenção, por caminho exato e só no modo `--files`: a captura que demonstra o próprio
   hook. A conta fictícia saiu da allowlist; o gerador a monta em duas partes para não conter um identificador de
   doze dígitos; o comando impresso na captura é, agora, o executado (`./book/x.md`).
4. Apêndice também é feature: o H ganhou spec depois do texto (L-018, `spec_deviation`). Ferramental lateral fechado
   na mesma passada: `check-commit.sh` barra `-n`, `-an`, `-qn`; o workflow do GitHub lê a tag do kit do `book.yaml`
   (apontava `kit--v0.2.0` à mão); `orders-sample-tree.txt` (não gerado nem lido) removido.

**Consequências.** 262 pp no impresso (eram 255: bibliografia de 48 entradas, 9 verbetes e 3 linhas no glossário, 2
servidores MCP e 4 parágrafos novos no D). Apêndices: A 3,8 pp · B 5,5 · D 3,0 · F 5,9 · G 7,9 · H 7,4 — todos sob
o teto. O `check-remissoes` cobre 86 remissões (eram 75). Aberto: `check-capturas` só confere blocos
de uma linha (seis de 24); os outros 17 — inclusive os do laboratório Node — saem listados como não conferidos, e o
H diz exatamente isso. Conferir a forma inline é o próximo passo do gate, não deste marco. **Feito em 05/09 (AD-022):
14 blocos conferidos, 9 fora — os de várias linhas do laboratório Node.**
### AD-021 — Apêndice E reformado no molde do F: cinco mecanismos, serviço real e laboratório lado a lado

**Contexto.** A leitura de teste de 01/09 achou no E cinco bloqueios estruturais (organizado pelo repositório; seção
sem prosa; nenhuma catraca da Parte II; "sete arquivos" que eram documentos; "cinco mecanismos" inexistentes) e três
perguntas de leitor sem resposta; três dos nove painéis repetiam faixas dos caps. 03, 06 e 07. Decisão do fundador em
03/09 (plano `.specs/plans/2026-09-03-reforma-apendice-e.md`): reformar no molde do F, com **serviço real sanitizado +
laboratório do kit** (nada novo sanitizado; autorização inalterada) e ciclo completo.

**Decisão.**
1. Um mecanismo por seção (E.2–E.6), na ordem dos capítulos; cada seção mostra o que o serviço real tem — ou declara o
   que não tem, com o comando que mediu — e, ao lado, o arquivo do laboratório. Tabela de tradução **do autor** na E.1
   (a do kit já é o F.1). Observabilidade sem seção (não é mecanismo); uma linha na E.7 com `npm i traceability`.
2. Nenhuma faixa repetida: as três da v1 saíram; os hooks do laboratório são byte a byte os do kit (`diff` vazio) e por
   isso **não são reimpressos** — a prosa diz e remete ao cap. 4; o bloco `deny` do `settings.json` foi trocado pela
   última linha do `CLAUDE.md` do laboratório quando o evidence-checker mostrou que era o do cap. 4 menos uma linha.
3. A conta que o E inteiro sustenta, medida em `assets/des/`: o serviço tem **dois** dos cinco mecanismos como catraca
   no caminho do agente (contrato validado em runtime nos dois sentidos; sufixo de teste imposto pelo executor com piso
   de cobertura no CI); regra com identificador, rampa e hook de agente só existem no laboratório; o gancho de commit
   barra depois, no git, e só o lint; `oasdiff` está prescrito na regra por caminho do laboratório e não roda em nenhum.
4. Forma: teto de 10 páginas reais medido no PDF (a régua do `make stats` superestima painéis com tabela); seis painéis
   com `longo: yes` para fechar buracos de paginação — decisão registrada, não acidente.

**Consequências.** E: 11 painéis (4 do serviço, 7 do laboratório), 10 pp reais (232–241), livro em 263 pp; rodada 2 PASS
com reverificação pontual. Spec 094 v2
(NODE-01..11), design v2 com a lista fechada de quantidades e o comando ao lado, `leitor-teste` v2 (as três perguntas
respondidas em 1–2 min; leveza 4/5, replicar 4/5), evidence-checker com 5 divergências e 6 observações, todas
aplicadas. Fora do E: C:43-44, F (caixa), G (verbete laboratório), H.4, `docs/mapa-des-livro.md`, ficha 43 do inventário
(`svc-09`, que não tinha ficha; `svc-01..08` seguem sem — fora de escopo, registrado). Lição candidata: faixa livre pelo
caminho não é livre pelo texto — `diff` entre laboratório e kit antes de injetar (aconteceu três vezes na mesma reforma: hooks, bloco `deny`, última linha do `CLAUDE.md`) — registrada como L-019.

### AD-022 — Reprodutibilidade dos caps. 04 e 13: ponte e remissão em vez de reimpressão; captura inteira; o gate vê a forma inline

**Contexto.** Leitura externa (05/09, persona "engenheiro começando com agentes") deu fluidez 4/5, compreensão 4/5 e
reprodutibilidade 3/5: o leitor entende o mecanismo e não consegue repetir o primeiro passo sem caçar no repositório.
Verificação no repo confirmou quatro dos sete achados e achou a causa de um deles no ferramental: o gerador de capturas
executava `head -n 13 | cut -c1-140` e imprimia só o `head` — a lição L-012 reincidindo na forma que o `check-capturas`
declarava não cobrir (o cap. 4 imprimia um `settings.json` sem fechar e com três strings partidas, p. 62).

**Decisões.** (1) O `check-capturas.py` confere a forma inline `{ echo "\$ …"; cmd; } > arquivo` (14 blocos, eram 6);
acendeu em cinco `cut` escondidos, todos removidos; o `settings.json` do livro sai por `cat`, inteiro e JSON válido. Os
quatro `cut -c1-88` do laboratório também saíram (a p. 105 cortava uma palavra ao meio) e o laboratório rodou de novo.
(2) Cap. 04 ganha uma **ponte** antes do "Você consegue" (arquivo inteiro no kit e no instalador, registro no apêndice
B.3, prova pela captura) e não reimprime os hooks inteiros: os painéis mostram o trecho que decide, e a ponte diz o que
falta neles; o passo 2 pede o arquivo completo e o registro; o passo 3 diz que o hook de comando lê `command`. (3) Cap.
13 ganha remissão operacional ao apêndice D.1 e ao A; o livro não dá a URL do catálogo (placeholder no D.1) porque o
repositório de publicação é privado — passo do lançamento no M7, inclusive o painel da §7 que imprime o repositório de
trabalho. (4) `overflow-wrap: anywhere` no `pre` do impresso e do EPUB: era o único token sem espaço acima de 88 colunas
em todo o build; fecha a lateral da p. 59 sem tocar no texto. (5) Glosses só onde o termo chegava antes da definição:
*hook* e *exit 2* no cap. 04 §2, *mutation testing* no cap. 00. (6) O placar de rodadas do cap. 10 foi recapturado e a
frase recontada: nenhum artefato fechou em uma rodada; 7 de 24 precisaram de seis ou mais.

**Processo.** Rodada 6 do cap. 04 (PASS WITH FIXES → reverificação PASS; leitor-teste 4/5 em replicabilidade, os três
tropeços fechados) e rodada 5 do cap. 13 (PASS WITH FIXES → reverificação PASS). O revisor do 13 executou os hooks do
kit com `command` e `file_path` para medir o passo 3, e achou que o próprio registro dele ("rodada 9", citando o painel)
entrava no placar do cap. 10 como rodada — o gerador conta qualquer `rodada N` do arquivo.

**Trade-off.** Uma frase do cap. 10 e uma do apêndice B.3 mudaram por consequência (drift exposto pelas capturas
novas). **Dívida declarada**: os blocos de várias linhas do laboratório imprimem `npx jest …` e executam `jest | grep |
sed` — seleção de linhas, não truncagem; o gate continua sem conferir esses nove blocos. **Lição candidata (L-020)**: um
gate que declara não cobrir uma forma é onde a lição reincide — a cobertura declarada vira a próxima tarefa, não uma
nota.

**Data.** 2026-09-05. **Status.** active. Commits `50a92dc`…`53f8909` (8).

### AD-023 — Harness público, texto privado: o livro é vendido; o repositório de publicação leva só o ferramental

**Contexto.** O plano herdado (NOTICE, README, roadmap) abria o repositório inteiro junto com a 1ª edição — texto
incluído — enquanto o livro é vendido na Amazon. Nunca tinha sido decidido como "livro grátis"; nasceu de "o
repositório é a prova do método" e do catálogo de plugins que o leitor registra a partir dele. Além da receita, o
KDP Select exige exclusividade digital e a Amazon pode igualar o preço a zero quando o conteúdo está grátis em outro
lugar (a confirmar nos termos). Três caminhos foram postos ao fundador: livro aberto; harness público com texto
privado; nada público. Decisão do fundador em 05/09/2026: **harness público, texto privado**.

**Decisão.** `tools/snapshot-publico.sh` deixa de levar o conteúdo do livro (`book/`, `assets/figuras/`, `assets/capa/`,
`docs/sumario.md`, `docs/inventario-casos.md`, `docs/glossario-bruto.md`, `docs/anexos/`), o material do cliente
(`assets/des/`, `assets/saidas/des-*.txt`, `docs/mapa-des-livro.md`), os nominais (`docs/autorizacoes/`, salvo README,
allowlist e números aprovados — a allowlist é o que libera `whitebeard.dev` no hook de nomes) e o CI
(`.github/workflows/`, que constrói o livro). Vai o resto: catálogo, `.claude/`, `AGENTS.md`, `tools/`, `.specs/`
(specs, validações, leitor-teste, STATE, LESSONS), `assets/saidas/` do kit e deste repo, fontes, estilos, `Makefile`,
`book.yaml`, docs de processo, referências e bibliografia. A verificação do snapshot troca `make check` (precisa do
texto) por hook de nomes na árvore, `check-capturas`, compilação dos `tools/*.py` e sintaxe dos scripts, e passa a
conferir que nenhum caminho privado está na árvore. README e NOTICE dizem isso ao leitor.

**Consequências.** M6 (autorização escrita do cliente) deixa de bloquear a abertura do repositório: o material do
cliente não vai. Os oito snapshots anteriores a 05/09 carregam o texto inteiro — a linha `publico` tem de ser
**reiniciada** antes de abrir (branch local apagado, snapshot sem pai, repositório de publicação recriado, porque
`--force` é proibido); o script avisa enquanto houver snapshot com `book/` na linha. Abertas para o fundador: a
identidade de e-mail dos commits da linha (hoje o Gmail) e a licença do harness (não há `LICENSE`; o `NOTICE` reserva o
texto). O leitor não perde nada: a evidência que os capítulos pedem já está impressa como captura, e o caminho
operacional (catálogo → `claude plugin install kit@cercando-a-ia`) continua no repositório público.

**Data.** 2026-09-05. **Status.** active.

### AD-024 — O harness para o leitor: entender, instalar por um caminho só, reproduzir; nomes semânticos; `.specs/` sem a prosa

**Contexto.** Depois da AD-023 o snapshot público era o harness de produção do livro, não um harness para o leitor:
README escrito para quem constrói o livro; dois caminhos de instalação que discordam (o README do kit por
`whitebeard-kit`, o livro por `cercando-a-ia`, os mesmos nomes de plugin nos dois catálogos); `.claude/settings.json:15`
apontando o catálogo para o repositório de construção, privado para sempre — e as capturas dos caps. 04 e 13 imprimindo
esse ponteiro; apêndice D com a URL em placeholder; errata prometida no H e inexistente; o caminho de máquina do instalador na captura da
árvore; e `.specs/` vazando texto e cliente (`context.md` com a tese de cada capítulo verbatim; `validation.md` citando
prosa e nomes de produtos internos que o texto sanitizou). O hook de nomes perdia a detecção de nomes em silêncio sem a
blocklist; `make check` sem `book/` morria em erro de shell. Objetivo do fundador (05/09): o leitor entende o que o
livro explica, instala o que é instalável e reproduz no contexto dele.

**Decisões.** (1) Nomes semânticos: `cercando-a-ia-livro` (texto e produção, privado), `cercando-a-ia-harness`
(ferramental e exemplo de aplicação, público no lançamento), o kit como está; o catálogo continua `cercando-a-ia`.
(2) Um caminho de instalação, escrito nos três lugares: README do kit ("veio do livro? registre o catálogo do livro"),
README do harness ("comece em 5 minutos") e apêndice D.1 (os dois comandos reais, com a URL do harness). (3) README do
harness reescrito para o leitor e `docs/guia-do-leitor.md`: conceito em poucas frases → onde vive aqui e no kit →
reproduza no seu contexto → o que ler no livro; nenhuma frase literal do texto (conferido por script). (4) `.specs/`
público = `spec.md` das 26 features + `STATE.md` + `LESSONS.md` + `lessons.json`; privado o resto (context, design,
tasks, validation, leitor-teste, plans); `docs/autorizacoes/numeros.md` privado. (5) Identidade da linha pública por
`git config publico.email/name` (noreply do GitHub, como o kit); LICENSE MIT para o harness; errata em `docs/errata.md`
com modelos de issue. (6) Ferramental: o hook de nomes avisa em stderr sem blocklist; `.codex/hooks` viram wrappers e
os agentes TOML são gerados de `.claude/agents/*.md` (`tools/sync-codex.py`); o vault do `evidence-checker` sai da
máquina para `.private/vault.path`; `make harness-check` e a guarda `_texto`; o snapshot verifica o hook em duas formas
(sem e com blocklist), caminhos de máquina (til) em todo o histórico, a identidade dos commits, a ausência dos registros de
revisão e o ponteiro do catálogo. (7) Capturas regeradas com o carimbo `cercando-a-ia-livro @` e o `git clone` visível
antes do `apply.sh`.

**Consequências.** Texto tocado em cinco arquivos por uma frase cada (D.1, A, H em quatro pontos, 12, E) — rodadas
de reverificação registradas nos `validation.md`. Os registros históricos que citam `whitebeardit/cercando-a-ia`
referem-se ao repositório de construção, renomeado em 05/09. Antes de abrir o harness: reiniciar a linha `publico`
(os oito snapshots anteriores a 05/09 carregam o texto) num repositório novo, porque `--force` é proibido.

**Data.** 2026-09-05. **Status.** active.

## Handoff

- **Feature**: o **corpo e os apêndices do livro estão escritos e revisados**. 263 pp no impresso, epubcheck 0/0/0,
  dez checadores em zero, `check-forma` só com avisos (M6b).
- **Phase / Task**: M5 concluído. Falta só o registro externo do marco (vault, Paperclip) e o snapshot público.
- **Completed**: caps. 00–15 e 80; apêndices **A** (árvore, 3,9 pp, rodada 7), **B** (modelos, 5,5 pp, rodada 6),
  **C** (checklists, 8,5 pp), **D** (plugin, 3,5 pp, rodada 8), **E** (perfil Node/TS, 8,9 pp, rodada 3), **F** (perfil .NET,
  5,9 pp, rodada 6), **G** (glossário, 8,1 pp, 47 verbetes, rodada 11 em 092) e **H** (fontes, 7,6 pp, rodada 5). Cap. 12 rodada 4 (05/09). Cap. 04
  reconfirmado (rodada 5) depois da regressão da demonstração; cap. 12 rodada 3 pela linha a mais do painel.
- **Reprodutibilidade (05/09, AD-022)** ✅: caps. 04 e 13 com ponte e remissões; captura do `settings.json` inteira;
  `check-capturas` cobre a forma inline (14/23 blocos); `overflow-wrap` no `pre`; caps. 04 (rodada 6) e 13 (rodada 5)
  com reverificação PASS; leitor-teste do cap. 04 em 4/5. Dívida: o filtro de linhas dos nove blocos do laboratório. Push em `origin/main`
  (`e1a5de1..bde9c09`) e snapshot público `94216b0` (8 na linha, todas as verificações em zero) em `publico/main`, 05/09.
- **Harness público, texto privado (05/09, AD-023)** ✅ decisão do fundador; snapshot reescrito e verificado; README e
  NOTICE atualizados. Antes de abrir o repositório: reiniciar a linha `publico` (os snapshots anteriores levam o texto),
  identidade de e-mail e licença do harness.
- **Harness para o leitor (05/09, AD-024)** ✅: README e guia do leitor; D.1 com os comandos reais; `settings.json` e
  capturas apontando `cercando-a-ia-harness`; `.specs/` sem os registros que citam a prosa; LICENSE MIT; errata e
  issues; `harness-check`; hook que avisa sem blocklist; snapshot verificado na situação do leitor.
- **In-progress**: nada em revisão.
- **Next step**: nada em curso. M5 (WHI-77) e a reforma do E (WHI-82, commit `94c1922`, snapshot `c1dfaeb`, CI verde)
  estão registrados; o que resta é decisão do fundador (abaixo).
- **Reforma do apêndice E** ✅ 03/09 (AD-021): spec 094 v2, leitor-teste v2 (perguntas em 1–2 min; 4/5), evidence-checker,
  revisor rodada 2 **PASS** com reverificação; 10 pp reais; `status: approved`. Lateral registrada para a passada
  tipográfica (M6b): no cap. 4, a linha 14 do `protect-paths.sh` (141 colunas) sai cortada fora da moldura na p. 59 —
  `check-code-width.py:13` isenta blocos `text`.
- **Registro do verificador**: `validate_state.py` → validate_state: 0 error(s) across [000-o-codigo-ficou-barato, 001-fundacao-antes-do-agente, 002-onde-cada-coisa-vive, 00. O gate do tlc junta
  todas as linhas `**Result**:` de um `validation.md` e qualquer PASS vence — um reprovado numa rodada posterior não
  derruba o veredito lido; a rodada mais recente de cada arquivo é a que vale, e está escrita por extenso.
- **Bloqueiam a publicação (decisões do fundador)**: **M6b** a passada tipográfica (7 páginas com mais de 44 % da
  mancha vazia e 14 entre 56 % e 72 %, todas por caixa ou painel que não pode quebrar — a lateral da p. 59 fechou
  em 05/09 com `overflow-wrap` — deixar esses blocos
  partirem é decisão editorial, e o `print.css` já desenha as bordas de bloco partido); **M6** anexar os registros
  de autorização (não bloqueia a abertura do harness: o material do cliente não vai); **M7** ISBN e conta KDP, o
  reinício da linha `publico` com a identidade nova (repositório novo) e a visibilidade do harness no dia — a URL do
  catálogo, a licença e o guia estão feitos (AD-024); lombada
  recalculada para 263 pp antes da capa impressa. Capa, contracapa e
  o snapshot limpo (`publico`, `tools/snapshot-publico.sh`) estão feitos; o repositório de publicação é
  `cercando-a-ia-publico` (privado até o lançamento).
- **Gates novos desta sessão**: carimbo obrigatório no `inject.py`; `tools/bibliografia.py` (bibliografia gerada e
  contagens do H conferidas no `make inject`); isenção única e nominal no hook de nomes; `check-commit.sh` vê `-n`.
- **Lições**: L-011 a L-019. Candidata L-020 (05/09): gate que declara não cobrir uma forma é onde a lição reincide.
- **CI**: verde em 03/09 (run 33754289531, 2 min) — a primeira vez em pelo menos 30 runs. Quatro dívidas do workflow
  fechadas no mesmo dia: token do kit (público, dispensa), `mkdir` de `tools/bin` e `.private`, `cd` do npm vazando
  para as linhas seguintes, e `poppler-utils` + `imagemagick` + `pillow` ausentes. A tag do kit vem do `book.yaml`.
- **Branch**: main (livro); main (kit, tag `kit--v0.5.1`, público)
- **Roadmap**: `docs/roadmap.md` (M5 ✅ 03/09; M6/M6b dependem do fundador)
