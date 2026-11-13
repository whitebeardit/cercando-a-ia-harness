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
- **Decision**: Este repositório é também um marketplace do Claude Code: `kit` (github whitebeardit/agentic-engineering-kit, **ref pinada**; à época `kit--v0.5.0`; desde 03/09 `kit--v0.5.1`; desde 09/09 `kit--v0.5.2`; desde 13/09 `kit--v0.5.3` (AD-046), sincronizada com `book.yaml › kit.ref`) e `tlc` (git-subdir do repositório Tech Leads Club, `main` — rastreia, nunca vendorizado).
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

### AD-025 — Revisão externa contra-verificada (caps. 01–03): ficha envelhece para a frente; garantia da plataforma só lida na plataforma

**Contexto.** Em 06/09 o fundador pediu uma leitura externa dos caps. 01–03 a um GPT (persona: leitor iniciante e
criterioso; fontes válidas, citações verificáveis), numa cópia do repositório. Os três pareceres (45 achados e 21 itens
de clareza) foram contra-verificados na fonte antes de qualquer edição: 15 corretos, 20 corretos com severidade menor ou
já cobertos pelo texto, 10 errados ou já decididos (política de números, decisão de 31/08 sobre os casos 32/33,
`npm install` do laboratório, `LESSONS.md` gerado por script, `/init` padrão, aviso do `docs/generated/` já na primeira
menção). Verificado na fonte: a METR publicou em 24/02/2026 uma atualização do RCT (−18 % e −4 % de tempo, intervalos
incluindo zero, viés de seleção declarado); Cui et al. saiu na *Management Science* em 27/02/2026 (Crossref); a página
de memória do Claude Code documenta auto memory (ligada por padrão, local à máquina). O `evidence-checker` de 29–31/08
confirmou as frases citadas e não viu o que as mesmas fontes publicaram depois. E o achado que o GPT não pegou: a `main`
do serviço real não tem proteção de branch (API da plataforma, 06/09) — só a regra de organização contra apagar branch —,
enquanto o cap. 1 §5 afirma desde 30/08 (correção da rodada 3, feita sem conferir a plataforma) que a plataforma bloqueia
merge sem esteira verde.

**Decisões.** (1) Contra-parecer e ordem de execução em `.specs/plans/2026-09-06-revisao-externa-gpt-caps-01-03.md`; os
pareceres de entrada ficam ao lado, privados; regra do fundador: trabalhar sempre no repositório principal, nunca na cópia.
(2) Fichas: `[METR, 2026]` nova; `[Cui et al., 2025]` → `[Cui et al., 2026]`; `[Claude Code docs, 2026]`,
`[Cursor docs, 2026]` e `[GitHub Docs, 2026]` com frases reconferidas (superfícies do Copilot pela página de suporte);
apêndice H em 49 referências (36/11/2), "conferidas entre 29 e 31 de agosto de 2026 — cinco delas reconferidas em 6 de
setembro". (3) Cap. 1: METR 2026 na §1 (qualitativo) e na caixa técnica (números); síntese entre estudos rotulada como
hipótese (a da própria METR); DORA como associação; Bainbridge/Parasuraman como argumento; evidência de proteção = página
da plataforma + auditoria, não `git log`; cronologia do caso 1 corrigida (prontidão e treinamento no mesmo dia; PR
validado no cutover); exercício em branch descartável com reversão. (4) Cap. 2: "não existe para o time"; casas como
modelo do livro; ORG por quem pode remover; auto memory como contexto pessoal, com citação; "relato, não medição"; VAULT
por MCP ou pasta; 150 = convenção do kit. (5) Cap. 3: "o que ele guarda não é do time" + caixa técnica (janela de
contexto, instrução persistente, auto memory, fonte versionada); Liu como inferência; linha de título + sete seções (oito
itens); superfícies do Cursor; "não localizamos"; teste de sessão limpa = comando certo + saída verde + sem mudança
indevida. (6) Proteção de branch do serviço real: a primeira decisão do fundador (06/09, tarde) foi configurar; **revista à
noite: o repositório do cliente não se toca** — o livro usa a cópia sanitizada e conta a lacuna. O cap. 1 §5, a legenda
e a caixa `svc-02` passam a descrever o serviço como está (hook local contornável, esteira que avisa, proteção ausente na
leitura de 06/09); a figura muda nos dois nós finais; a leitura da API fica registrada no vault do cliente, com a
recomendação de configurar (decisão do cliente), e é citada como `fonte=`. (7) Processo: o `evidence-checker` passa a procurar o que a fonte publicou depois da
data citada; `AGENTS.md` ganha dois gotchas (referência envelhece para a frente; garantia da plataforma só lida na
plataforma). (8) Não acatados, com motivo no plano: 01-07, 02-05, 02-09, 02-11, 02-13, 02-14, 03-05, 03-10, 03-12; os
itens de clareza ficam para a próxima leitura de teste.

**Consequências.** Caps. 01, 02 e 03 em `status: in-review` até PASS do revisor independente (rodadas de 06/09 para 02,
03 e H; a do 01 depende do item 6). `make check` 0 após as edições; `validate_spec` 0 nas três specs. Estimativas: 01
13,5 pp, 02 16,6 pp, 03 16,9 pp (teto 18; o 03 passou de 16 e o desvio está em `tasks.md`). Achado lateral da rodada do
cap. 03: `tools/sanitize-des.py` juntava duas linhas quando um nome mapeado atravessava a quebra de linha, e as cópias
sanitizadas tinham uma linha a menos que o original — corrigido preservando a quebra; `CLAUDE.md` e `Agents.md` regerados
(165/383, iguais ao original em `da5c1e3`). Lições registradas pelo
script do tlc: **L-022** (garantia "da plataforma" só lida na plataforma, com data — o mesmo gap da rodada 3 do cap. 1,
agora na casa ORG), **L-023** (fonte dinâmica conferida numa data é retrato, não garantia — procurar o que veio depois) e
**L-024** (cópia sanitizada preserva a forma do original: número e comprimento das linhas).

**Data.** 2026-09-06. **Status.** active.

### AD-026 — Revisão externa do cap. 04: paridade entre ferramentas tem data; hook é catraca só se for fail-closed; catraca 4 não existe em repositório nosso

**Contexto.** Segunda rodada da leitura externa (GPT, 07/09), contra-verificada na fonte antes de editar: 27 achados,
9 corretos, 15 com severidade menor, 3 contrários à política. Os corretos doem: a doc do Cursor passou a listar
`preToolUse` antes de qualquer ferramenta, inclusive Write, com `deny` e `failClosed` (a ficha de 30/08 dizia "não
existe hook pré-escrita" e o kit `v0.5.1` fez o fallback "desfazer depois" em cima disso); a GitHub documenta hooks do
Copilot (cloud agent e CLI, `.github/hooks/*.json`, `preToolUse` fail-closed) — a ficha concluía ausência "por
ausência"; a doc do Claude Code diz que hook que estoura o tempo não bloqueia ("don't count on a stalled hook to act as
a gate") e que exit ≠ 2 e JSON inválido deixam a ação prosseguir; o hook de nomes deste livro deixava passar, com exit 0,
JSON inválido, `file_path` ausente, caminho relativo sem `./` e python3 ausente (a rodada 5 já tinha visto a fresta do
caminho e a declarou inofensiva); e a "catraca 4" que a caixa Honestidade dizia estar em produção não existe em lugar
nenhum: serviço real sem proteção (cap. 1), livro e harness privados no plano gratuito (a plataforma não oferece
proteção), kit público sem regra (`rules/branches/main` = `[]`, 07/09).

**Decisões.** (1) Fichas: `[Cursor hooks, 2026]` reconferida (alta), `[GitHub Docs hooks, 2026]` nova, `[Claude Code
hooks, 2026]` com timeout/exit ≠ 2, `[GitHub Docs firewall, 2026]` corrigida; H em 50 referências (38/10/2). (2) O hook
do livro vira fail-closed (entrada ilegível → exit 2; caminho relativo normalizado, mensagem sem caminho de máquina);
captura regerada por `make saidas`; a caixa `livro-02` restringe a prova à captura e conta a mudança com data. (3) Cap. 04:
Perry e Reason rotulados (hipótese, analogia); tabela de camadas com a catraca 4 = proteção da branch e pre-commit /
esteira / revisor explicados fora dela, sem monotonia; caixa técnica "o que o hook não garante"; Honestidade com a
catraca 4 ausente em todo lugar; "O PR" condicional; §7 nova "O que a sua ferramenta impede — com data" (Cursor, Copilot,
tabela com falha do hook e fonte; painel de paridade do kit datado); §8/§9 renumeradas; exercício com clone descartável,
testes de falha, prova do `deny`, leitura das regras da plataforma; frase-regra sem marca. (4) Spec 004: Goals, AC 6 e
quatro Assumptions; rodada 7 do revisor. (5) Kit: **anotar agora, bump depois** — a próxima versão do kit troca o
fallback do Cursor pelo `preToolUse` com `failClosed` (issue a abrir pelo fundador); o livro segue em `kit--v0.5.1` com
o painel datado. (6) Não acatados: painéis parciais (AD-022 já cobre), artefato extra para casos do vault (política de
evidência), persona (a da spec é a do livro).

**Consequências.** `make saidas` regerou dez capturas: além do carimbo, o painel de gotchas do cap. 03 ganhou as duas
linhas de 06/09 (16,9 pp, dentro do desvio aceito), o placar de rodadas do cap. 10 subiu (texto continua verdadeiro) e a
contagem de repositórios com `AGENTS.md` do cap. 14 mudou (8 → 9; `.claude/` 2 → 3; `settings.json` 1 → 2) — a prosa
do cap. 14 que cita esses números é ajustada nesta rodada. Cap. 04 em 16,3 pp (spec ≤ 16; teto 18) — desvio a registrar
como nos caps. 02 e 03. Lição candidata: **paridade entre ferramentas tem data** — o que a ferramenta "não impede" é
classe B e envelhece para a frente como qualquer doc de produto (L-023 aplicada).

**Data.** 2026-09-07. **Status.** active.

### AD-027 — Passada do livro inteiro: toda fonte dinâmica reconferida "para a frente"; frase literal se prova por busca exata

**Contexto.** Depois de AD-025/026, a regra L-023 foi aplicada às 20 fichas dinâmicas restantes (três verificadores em
paralelo, `.specs/plans/2026-09-07-reconferencia-fichas/`) e a L-022 às frases de garantia dos caps. 05–15. Achados:
o cap. 06 citava entre aspas uma mensagem de erro do middleware de contratos que **nunca existiu** no código nem na doc
(a ficha de agosto a registrou de um resumo); o site do Gemini CLI avisa desde 18/06/2026 que a ferramenta foi
substituída pelo Antigravity CLI para contas gratuitas e Google One (anterior à conferência de agosto, que não viu); o
CHANGELOG do Claude Code registra que, até a 2.1.259, política gerenciada com arquivo malformado era ignorada em
silêncio e que, até a 2.1.260, regra de caminho com parênteses era descartada; o modo `auto` é o inicial nos planos
Pro/Max/Team; a OpenAPI 3.2 existe desde set/2025; a DORA não publicou o levantamento 2026 (há um companheiro de abril,
visto só por fonte secundária); o oEmbed público do X passou a cobrar; o resto não mudou. Nas frases de garantia, uma só
afirmava mais do que a fonte: cap. 15 §4, "hook versionado que ninguém pode desativar".

**Decisões.** (1) Cap. 06: mensagens confirmadas no lugar da inventada; "só a partir da 3.1"; **L-027** (frase literal se
confere por busca exata na fonte, não por resumo). (2) Cap. 03: linha do Gemini CLI qualificada com a data da
substituição. (3) Cap. 04: modo `auto` com data; dependência de versão da regra `deny` (2.1.260); ressalva da política
gerenciada (2.1.259, "política gerenciada também se testa"). (4) Cap. 15: hook versionado só equivale à política
gerenciada se desativá-lo exigir revisão e proteção da branch. (5) Fichas anotadas com "reconferido 2026-09-07" e
"posterior"; colunas "Caps." corrigidas (DORA, tlc, Pact). (6) Kit: `whitebeardit/agentic-engineering-kit#1` aberta
(Cursor `preToolUse` + `failClosed`, v0.5.2; bump do livro em ciclo próprio). (7) Reverificação única do revisor
independente sobre 03, 04, 06 e 15.

**Consequências.** Todas as 50 fichas têm data de conferência ou reconferência em setembro; estimativas: 03 17,0 pp,
04 16,8 pp (desvios aceitos), 06 11,1, 15 16,1. A verificação por oEmbed sai do procedimento (arquivamento no lugar).

**Data.** 2026-09-07. **Status.** active.

### AD-028 — Revisão externa do cap. 05: promessa no tamanho da evidência; claim de pesquisa impresso exige ficha, mesmo injetado

**Contexto.** Terceira rodada da leitura externa (GPT, 07/09), contra-verificada: 25 achados, 7 corretos, 14 com
severidade menor, 4 contrários à política. Nenhum fato falso no texto autoral; o que pesa é alcance — "o teste é a
prova", "com ID é grep", "catraca" para um teste que só bloqueia com esteira obrigatória, "o mesmo mecanismo" para a
rastreabilidade parcial do serviço real — e processo: spec, contexto e design da feature ainda descreviam o exemplo
.NET de antes do rebase de 30/08 (AD-014). O "bloqueante" de fonte se resolveu ao contrário do GPT: a frase da skill
"TDD forçado no loop do agente não compensou: Thoughtworks, ago/2026" tem fonte — Böckeler, *Exploring Gen AI*,
10/08/2026 (sem diferença discernível de qualidade; ≥ 3× tokens) —, mas o livro a imprimia sem ficha.

**Decisões.** (1) Ficha `[Böckeler, 2026]` e uma frase no §7 ao lado do painel; H em 51 referências (39/10/2); issue
`agentic-engineering-kit#2` para a skill citar. (2) Texto: evidência no lugar de prova; `verified` = evidência no escopo
do teste; exceção quando recusa, resultado observável quando transforma; os quatro lugares como convenção; `grep` acha,
não confere; teste de arquitetura = sensor + esteira obrigatória; serviço real = rastreabilidade parcial, adaptação
didática; hipótese do caso 8 e leitura do caso 20 rotuladas; casos motivam, não medem; EARS expandido (cap. 05 e
glossário); agregado e domain service definidos; ciclo de vida do ID; `grep` por ID exato. (3) Feature 005: Assumptions
da spec atualizadas; `context.md` e `design.md` anotados como registro do intake original. (4) Não acatados: decompor
EARS (cap. 08 o faz); o diagnóstico de "fonte inexistente".

**Consequências.** Cap. 05 em 15,0 pp estimadas e **16 reais** (pp. 74–89 do PDF de 07/09; critério ≤ 16 no limite);
rodada 4 PASS WITH FIXES → correções → reverificação → `approved`; livro em 272 pp; regra que fica: **conteúdo injetado que afirma
resultado de pesquisa recebe ficha como se fosse texto autoral** (a política de evidência já dizia; o `check-citations`
não vê chaves dentro de painéis — cobertura declarada, não gate).

**Data.** 2026-09-07. **Status.** active.

### AD-029 — Nenhum documento Markdown inteiro sai cru: a sintaxe que é lição fica num painel curto; o corpo, renderizado

**Contexto.** AD-013 (30/08) renderizou 90 painéis Markdown e deixou cinco crus pela regra "cru só quando a sintaxe é a
lição": o esqueleto do `AGENTS.md` e o `CLAUDE.md` do kit (cap. 03), as rules `legacy.md` (cap. 04) e `contracts.md`
(cap. 06) e o front matter do ADR-0003 (cap. 06). O fundador, lendo o PDF em 07/09, achou o bloco monoespaçado difícil
de entender; a página 43 (esqueleto cru) confirmava: prosa quebrada em fonte de código, sem ganho — o leitor não copia
dali, copia do kit. O painel renderizado já preserva front matter como bloco YAML, então `paths:` e `enforced-by`
continuam visíveis renderizados.

**Decisões.** (1) Os cinco painéis passam a `render: doc`; onde a sintaxe é a lição, ela fica num painel próprio e curto
(a linha `@AGENTS.md` do `CLAUDE.md`) ou no bloco YAML que o painel renderizado já imprime. (2) No cap. 06 a rule de
contratos imprime só o corpo (`# Contratos` em diante): o cabeçalho `paths:` já está no cap. 02 (L-019). (3) Guia de
estilo e `AGENTS.md` refinados: "cru só o trecho em que a sintaxe é a lição; o corpo do mesmo documento vai
renderizado". (4) Rodada curta do revisor (gates E e F) nos caps. 03, 04 e 06.

**Consequências.** PDF em 273 pp (+1); páginas 43, 54 e 61 conferidas na imagem: título, YAML e listas legíveis.

**Data.** 2026-09-07. **Status.** active.

### AD-030 — Garantia de ferramenta se prova rodando a ferramenta na versão em uso, não lendo quem a configurou

**Contexto.** A revisão externa do cap. 06 (07/09) apontou que o capítulo prometia "campo a mais na resposta quebra em
runtime". O contrato OpenAPI 3.0 do serviço real não tem nenhum `additionalProperties: false`; o middleware segue a
semântica do JSON Schema e aceita campo a mais em objeto aberto. A frase tinha vindo da lista de armadilhas do contexto
canônico do próprio cliente ("a new endpoint or field without a contract update fails at runtime") — o livro citou a
afirmação como se fosse comportamento observado. Um experimento com a versão exata do lockfile (4.13.9) e com a do
laboratório (5.6.2) fechou a questão em minutos: aberto → 200; fechado → 500; tipo errado → 500; rota fora → 404.

**Decisões.** (1) O cap. 06 diz o que o runtime pega e o que não pega (tabela de quatro colunas) e conta que o livro
repetiu a armadilha por uma rodada; a caixa `svc-06` passa a "o contrato que grita, e o que ele não vê". (2) "Catraca"
para o diff de contrato só com check obrigatório (L-022 estendida); rule "lembra", não "protege"; `enforced-by` é
ponteiro sem o gate. (3) A ordem "contrato → produtor → consumidor" é de quem introduz a mudança; a retirada é o
inverso — no livro, uma frase; no kit, issue #4 (expand/contract, teste de 500 e evento contra AsyncAPI no laboratório).
(4) O repositório do cliente não se toca e a rule do kit muda por bump: o livro conta a verdade do serviço como está.
(5) Lição L-028. (6) A figura do cap. 01 (`amplificador`) foi redesenhada a pedido do fundador — mesmo conteúdo da
prosa, forma de "constante → duas fundações → duas saídas", ainda mermaid P&B.

**Consequências.** Experimento arquivado no plano da revisão; ficha do middleware reconferida com as versões; a
Honestidade do cap. 06 lista dois testes que faltam no laboratório.

**Data.** 2026-09-07. **Status.** active.

### AD-031 — Documento de testes é placa; o teste é o sensor: o livro injeta o teste real, não o exemplo do documento

**Contexto.** A revisão externa do cap. 07 (07/09) apontou que a "anatomia" do teste de integração impressa pelo
capítulo (`docs/testing.md` do serviço) envia três campos genéricos que o contrato não tem e espera 201. O capítulo
tratava a divergência nome/asserção como "deslize do serviço". Lido o teste real no clone
(`eventos.create.int.test.ts`), ele monta o evento de uma fixture válida, espera 202 e confere a mensagem na fila:
o exemplo do documento envelheceu; o código está certo.

**Decisões.** (1) O teste real entra no manifesto do `make des-sync` e é injetado sanitizado; o exemplo do documento
fica impresso como o que é — placa desatualizada dentro do documento que ensina a nomear sensores. (2) As garantias do
capítulo ganham o mesmo tratamento dos caps. 01, 04 e 06: piso de cobertura "só acusa se a queda cruzar o piso"; hook
do baseline "onde há hook" (Claude Code e Cursor); Faker "na versão do lockfile"; ts-jest "perde a capacidade de checar
tipos"; rampa do lint "orientação, não catraca", com o marcador `<pessoa>` e o marco relativo nomeados. (3) Feathers
sobe a fonte primária (amostra oficial da editora); fichas do Faker, do Jest e do ts-jest; H em 54 referências.
(4) A seção do provedor externo passa a injetar o documento sanitizado, para ser auditável. (5) A figura do cap. 01 §5
é refeita a partir da proposta da revisão externa (repositório × plataforma), em mermaid; a do cap. 07 §2, que ainda
falava em `.received/.verified.txt` e feature flag (laboratório .NET), é corrigida para o fluxo do snapshot.
(6) Issue `agentic-engineering-kit#5` para o laboratório. Repositório do cliente não se toca.

**Consequências.** O manifesto do `des` tem 1 arquivo a mais; `bibliografia.py` aceita contagem no singular.

**Data.** 2026-09-07. **Status.** active.

### AD-032 — O tlc-spec-driven não é fixado por commit: o livro registra a versão e o hash usados e recomenda acompanhar

**Contexto.** A revisão externa do cap. 08 (08/09) apontou que a ficha `[tlc-spec-driven, 2026]` não pina versão nem
commit e que o `marketplace.json` do livro traz o tlc em `ref: main` — fonte dinâmica. A skill instalada é a 3.3.0,
igual à de `main` em 08/09.

**Decisão do fundador.** Não fixar. O método evolui, com benchmarks, e para melhor; a recomendação aos leitores é
acompanhar a atualização. O livro registra na ficha a versão e o hash lidos na data (3.3.0; `SKILL.md` em `main` no
commit 691ed56, 2026-08-03) e diz que a fonte é dinâmica — mesma regra das fichas de produto (L-023).

**Consequências.** Ficha atualizada na rodada do cap. 08; `marketplace.json` inalterado; a reconferência antes de cada
edição continua sendo o mecanismo.

**Data.** 2026-09-08. **Status.** active.

### AD-033 — O porteiro não decide em silêncio: três estados, e o dono de cada campo do DoR

**Contexto.** A revisão externa do cap. 08 (08/09) mostrou que "devolve, não preenche nada" é mais rígida do que o
método que o próprio capítulo imprime (tabela de premissas com default e coluna "confirmado?"), e que o briefing do
laboratório passa o card ENR-042 com "caminhos prováveis" ausente e inferido — contra a letra da skill. O DoR do kit
não diz quem é dono de cada campo.

**Decisões.** (1) A regra do porteiro passa a "não decide em silêncio", em três estados: lacuna de produto bloqueante
volta para quem escreveu; premissa reversível entra registrada, com default e marcada como não confirmada; decisão
de contrato, segurança ou dinheiro exige o dono. (2) Campo de código (caminhos prováveis) é do agente, que preenche
e marca `inferido`; campo de produto é do PO. O capítulo conta o caso do laboratório como ele é; o kit corrige na
v0.5.2 (issue #6). (3) DoR enquadrado: não está no Scrum Guide 2020; é acordo do time, revisto quando devolve
demais. (4) Instrução não é fronteira contra injeção de prompt: o que segura é permissão e aprovação (cap. 04; OWASP
LLM01:2025). (5) Plano geral aprovado pelo fundador em 08/09 (plano de sessão, local e não versionado; superado em 09/09 pelo plano v2, AD-037): revisões
dos caps. 08–15 e apêndices com edições baratas na hora; **um bump só do kit** (v0.5.2: issues #1–#6 + CI mínimo +
hooks fail-closed) depois das revisões; #3 entra; bump do livro por diff dos arquivos injetados.

**Consequências.** Fichas `[Scrum Guide, 2020]` e `[OWASP LLM01, 2025]`; H em 56. Issue kit#6; comentário na #5.

**Data.** 2026-09-08. **Status.** active.

### AD-034 — Gate herdado se testa com mutante: o validador de spec do método passou 27 vezes sem ler um critério

**Contexto.** A revisão externa do cap. 09 (08/09) duvidou da frase "um script confere antes a forma — critérios com a
sintaxe certa". Rodamos o `validate_spec.py` do `tlc-spec-driven` 3.3.0 (a versão que o kit instala) contra a spec do
laboratório e contra uma cópia com o critério 1 trocado por "O sistema deve fazer a coisa certa quando der.": as duas
responderam "0 error(s), 0 warning(s)". A regex do cabeçalho (`^\*{0,2}Acceptance Criteria\*{0,2}\s*:?\s*$`) não casa
o cabeçalho que o próprio template gera. Contado no repositório: **nenhuma das 27 specs deste livro** tem os critérios
lidos. A checagem de fase do `validate_tasks.py` também é muda; a de dependência contra o diagrama funciona (mutante
morto). Issue upstream `tech-leads-club/agent-skills#162`, aberta desde 08/08/2026.

**Decisões.** (1) O cap. 09 conta o episódio com a captura real (`assets/saidas/tlc-validador-mutante.txt`, gerada por
`make saidas` — bloco novo em `tools/capture-tree.sh`) e diz o que cada script confere e o que não confere. (2) Lição
**L-030**: gate que só sabe dizer "zero erros" precisa de um mutante para provar que enxerga. (3) Issue kit **#7**:
smoke test dos validadores contra spec e tasks quebrados, no CI da v0.5.2 — quando o upstream corrigir, o teste segue
verde; se emudecer de novo, o kit percebe no dia. (4) A ficha do tlc registra o resultado do experimento e a issue
(AD-032: não fixar, registrar). (5) A tabela "evidência ou zero" ficou no laboratório .NET; no atual a evidência por
critério é rederivada pelo Verifier — o capítulo passa a dizer isso.

**Consequências.** `make saidas` regerou dez capturas (o placar de rodadas estava defasado). H em 58.

**Data.** 2026-09-08. **Status.** active.

### AD-035 — Reformatação em massa é mudança estrutural: metadado colapsado saiu impresso, e virou gate

**Contexto.** Ao reenrolar os parágrafos dos caps. 09 e 10 (linhas longas), o script tratou o front matter YAML como
prosa e juntou as suas linhas. O `inject.py` só reconhece `---\n…\n---\n`; sem isso o bloco deixou de ser metadado e
**saiu impresso** no PDF (pp. 132 e 147), no EPUB e no site. `make check`, `check-forma` e `epubcheck` deram 0 — nenhum
gate olhava a estrutura do arquivo. O cap. 09 chegou a ser commitado assim (`c20b1ca`); o revisor independente do cap.
10 pegou.

**Decisões.** (1) Front matter dos dois capítulos restaurado do último commit bom. (2) `tools/check-front-matter.py`
entra no `make check` como primeiro checador: bloco que abre e fecha com `---` sozinho na linha, uma chave por linha,
nove campos obrigatórios, linha em branco depois — testado com um mutante colapsado (exit 1) e com os 25 capítulos
(0 erros). (3) Lição **L-032**: transformação em massa precisa de um gate que conheça a estrutura, não só o conteúdo.
(4) A L-031 (conferir no artefato, não no comando) reincidiu duas vezes nesta rodada — script que casa a linha antiga
e não grava; o `git diff --numstat` é a conferência barata.

**Consequências.** O `make check` tem 11 checadores. O cap. 09 precisa do PDF regerado no próximo build (feito).

**Data.** 2026-09-09. **Status.** active.

### AD-036 — Documento que passa na validação não vai para artefato de exibição, nem "sintético"

**Contexto.** A revisão externa do cap. 12 (09/09) apontou que a fixture pública do `trace-finder`, no kit,
demonstrava a guarda de LGPD com `52998224725`. Rodei o algoritmo: o número **passa** nos dígitos verificadores de
CPF, e o repositório do kit é público desde 03/09. Chamar de sintético não prova que não é de alguém. A guarda dispara
por **formato** (onze dígitos), então a demonstração não precisava de um número válido.

**Decisões.** (1) Corrigido no kit fora do ciclo do bump, porque é exposição de dado em repositório público: commit
`b0937d0` em `main` troca o valor por um que reprova na validação, documenta o `CPF_VALIDO` dos testes (a RN-ENR-001
valida, o caminho feliz precisa) e reescreve a guarda do agente como arame de tropeço por formato, não definição de
dado pessoal. Gate do laboratório verde. (2) O livro **não muda**: segue fixado em `kit--v0.5.1`, e o painel que ele
injeta não é esse. (3) Issue kit **#9** para o que falta: o valor continua no histórico e na tag que o leitor clona
(decisão do fundador: errata ou reinício da linha pública junto do AD-024), a regra escrita no README e no `AGENTS.md`
do laboratório, um gate que varre artefatos de exibição procurando 11/14 dígitos válidos, e o mesmo para o
`CNPJ_VALIDO`. (4) A regra do livro passa a valer para os dois repositórios: **nenhum artefato de exibição usa
documento que passe na validação**; onde a validade é necessária, o valor fica no teste e não é reaproveitado.

**Consequências.** Uma decisão do fundador no M7: histórico público do kit.

**Decisão do fundador (09/09, noite).** (1) A renomeação do clone do serviço é definitiva: `.private/des.path` fica
apontando para o clone novo (o nome real fica só no arquivo gitignorado) e o backup foi apagado. (2) Para o número
no histórico do kit: **errata, não reescrita** — `ERRATA.md` criado no kit (commit `b951fe6`), com o que estava
publicado nas tags `kit--v0.4.0`–`kit--v0.5.1`, o que passou a valer, a regra que fica e o que fazer com um clone
antigo; o README aponta. Razões: o valor é o CPF de teste mais difundido do desenvolvimento brasileiro, reescrever 39
commits e nove tags invalidaria todos os clones (inclusive o que o livro manda fazer) e o livro não imprime o número.
A tag que o leitor clonará no lançamento nasce limpa no bump da v0.5.2 (issue kit#9, itens 2–4 seguem abertos).

**Data.** 2026-09-09. **Status.** active.

### AD-037 — Fundamentação teórica mora onde é lida (cap. 1 e Fecho), não em apêndice; plano v2 em ondas

**Contexto.** O fundador pediu (09/09) uma revisão do livro à luz de um brief de pesquisa sobre "Harness Engineering"
e "Loop Engineering" — com o objetivo de explicar os conceitos por trás das práticas sem deixar a leitura densa.
Três pesquisas em fonte primária (termos e alegações industriais; autocorreção, verificação e variação por harness;
METR, DORA e confiabilidade composta) e o levantamento do que o livro já cita mostraram: o livro **não contém** os
três números industriais do brief (2–3×; Vercel 80 %; LangChain top 30 → 5) nem usa os termos como disciplinas;
METR, DORA e Kamoi já estão com a ressalva certa; e há um degrau de evidência de nível A/B que o livro ainda não usa
— variação por andaime (OpenAI 2024; Kapoor 2026), autocorreção intrínseca que piora (Huang 2024), subespecificação
em conversa longa (Laban 2025), confiabilidade composta com a ressalva de independência (NIST; METR horizonte).

**Decisões.** (1) A teoria entra **onde muda o que o leitor acredita ou faz**: as medições no cap. 1 §3, que já se
chama "O que já foi medido" (duas subseções e uma caixa), um parágrafo-ponteiro no fim do cap. 0 §4, e meia frase
junto do mecanismo nos caps. 2, 4 e 8. O cap. 0 continua ensaio; o cap. 9 não muda (no limite). (2) O livro ganha um
**Fecho** — conclusão de ≈ 2 pp que hoje não existe — com a tabela prática → fundamento anterior → o que foi medido e
a resposta à regra final do brief: sem os nomes, o argumento fica de pé. Não é o "cap. 16 second brain" vetado em
31/08. (3) Nada de teoria em apêndice: apêndice é pulado. (4) "Loop engineering" não entra (sem fonte primária); os
números industriais não entram (sem métrica, n = 5, snapshot autorreportado). (5) A ordem de fechamento do livro
passa a ser **texto → kit → diagramação por último**; o plano de 08/09 é substituído por
`.specs/plans/2026-09-09-plano-v2-ondas.md` (Ondas 0–7).

**Consequências.** Sete fichas novas (59 → 66); cap. 1 ≈ +1,3 pp; capítulo novo com feature própria; a lombada e a
passada tipográfica ficam para a Onda 6, com o texto congelado.

**Data.** 2026-09-09. **Status.** active.

### AD-038 — Apêndice A: a prova clona da origem que imprime, falha à vista e carimba o commit; o gate compara argumentos e prova que enxerga

**Contexto.** A revisão externa do apêndice A (10/09) achou o que a validação já declarava como "melhoria": o painel
imprimia a URL pública do kit e o gerador clonava do caminho local, na mesma tag; as três operações terminavam em
`|| true`; e o `check-capturas.py` comparava só o programa de cada estágio, de modo que `git clone URL` e `git clone
$K` passavam como iguais. A captura era real e reproduzível (refeita hoje: `kit--v0.5.2` → `db6605c`, doze arquivos),
mas o mecanismo não provava o que o texto afirmava — e a lição L-012 é exatamente "o comando impresso é o executado".
O GPT chamou tudo de bloqueante; nada era afirmação falsa. Os outros achados que ficaram eram contradições internas:
"cerco inteiro" contra as catracas 3 e 4 do cap. 4; "quatro precisam de você" contra o B.6 (e contra o próprio
parágrafo seguinte); "o kit vira plugin e some daqui" contra as duas rotas do cap. 13; "`dotnet-format.sh` em lugar
nenhum" contra o apêndice F, que o nomeia.

**Decisões.** (1) O bloco do apêndice A em `capture-tree.sh` clona da URL do `book.yaml › kit.repo` — a mesma
impressa —, imprime e executa `mkdir alvo`, imprime o commit para o qual a tag resolveu (`rev-parse`), não engole
falha (clone, instalador e listagem abortam com mensagem) e só substitui a captura depois de conferir que o `find`
listou o que o instalador disse "criado" e que são doze. Recusada a variável de ambiente para clonar do caminho
local: imprimiria um caminho de máquina no painel, que a AD-024 tirou; `make saidas` já exigia rede para o `npm ci`.
(2) `check-capturas.py` compara argumentos (aspas fora, redirecionamentos fora, variáveis como texto — os dois lados
têm de usar a MESMA variável; a cadeia `&&` inteira, não só o primeiro comando) e roda dois mutantes embutidos (URL
impressa × `$K` executado; cadeia `&&` × primeiro comando) antes de conferir qualquer bloco; a versão anterior do
script reprova na linha 52 (L-030). (3) O texto: "esqueleto do cerco", com as catracas 3
e 4, testes e esteira nomeados como o que falta; A.2 vira tabela dos doze com ação e momento, e o `settings.json`
se lê no primeiro dia — o B.6 passa a dizer o mesmo; a linha do segundo repositório segue a regra das duas rotas; os
três repositórios são nomeados na Honestidade; HEAD destacado, `../kit` existente e "leia o `apply.sh`" ditos em
prosa; perfil declarado (Claude Code) com o cap. 4 §7 para o Cursor. Recusados: descrever o alcance da catraca no
apêndice (o cap. 4 o faz), "dezessete" como erro (00–16), o hook de build como problema (a caixa já diz "de
propósito"), comparar argumentos expandindo variáveis (frágil; o gerador usa a mesma variável dos dois lados).
(4) Spec 090: ARV-01 e ARV-02 endurecidos, ARV-09 novo (ação e momento por arquivo; o que falta do cerco); rodada 8
do `book-reviewer` na `kit--v0.5.2`, porque entre as tags cinco dos doze arquivos mudaram de conteúdo (DoR, dois
hooks, `contracts.md`, `AGENTS.md` do kit) e a rodada 7 reproduziu de fora só a 0.5.1.

**Consequências.** A captura mostra o commit e vem da mesma origem que o leitor usa; um 13º arquivo numa tag futura
reprova a captura em vez de envelhecer o texto; o gate tem mutante. Issue do kit **#17** (10/09) para a v0.5.3: `apply.sh:85` emite
os três "próximos passos" numa linha de 208 colunas e diz "revertido (Cursor)" onde a própria `cursor-paridade.md`
diz "negado antes" (`preToolUse` + `failClosed`). Apêndice A: 3,9 → 6,8 pp estimadas (teto 8). Lição L-035 (gate por
token + `|| true` no gerador de evidência).

### AD-039 — Apêndice B: número em prosa se remede a cada bump; garantia de ferramenta ou de padrão sai com chave e dentro do que a fonte promete

**Contexto.** A revisão externa do apêndice B (11/09) achou três contagens da 0.5.1 na tabela B.1 (`AGENTS.md` 55, não 54;
`contracts.md` 19, não 17; DoR 21, não 19): a revisão por diff da Onda 5 releu os capítulos cujos **painéis** mudaram, e a
tabela é prosa — os três arquivos que mudaram não são injetados no B. Achou também "um cabeçalho … força a exportação de
ponta a ponta" (B.5), que é a frase do modelo do kit (`templates/debug-prod.md:26`) e contradiz o cap. 12, que cita o W3C
como recomendação ("may have recorded"; "SHOULD respect"); o matcher `Edit|Write|MultiEdit` apresentado como "toda escrita
em arquivo" (a referência de hooks de 11/09 não contém `MultiEdit`, cita `NotebookEdit` como ferramenta de edição, e o que o agente
escreve pelo shell passa pelo hook do `Bash`); "os sintomas valem em qualquer stack" (os cinco são os do serviço real —
também no A, escrito na véspera); B.6 com seis de oito modelos; e as duas regras chegando com `paths` preenchidos, o que
faz a regra carregar sozinha no primeiro caminho que casar. Recusados: caixa de classe D para o **título** de uma seção do
modelo público do kit ("estas vieram de um serviço real"); "uma madrugada" como número; voltar a `draft`; tag nova do kit
antes do bump (AD-037); teste da cadeia de tracing como critério do apêndice.

**Decisões.** (1) B.1 remedida na tag; spec MOD-02 passa a exigir "remedidos a cada bump" — lição **L-036**: número medido
do kit que vive em prosa escapa da revisão por diff dos painéis. (2) B.5 diz "pede a exportação… e obtém numa cadeia que
respeita a flag", com a ressalva sobre o "força" do modelo e a chave `[W3C Trace Context, 2021]`; issue do kit **#18**.
(3) B.3 diz o que o matcher cobre e o que não cobre, com `[Claude Code hooks, 2026]`; o `settings.json` **deste livro** e o
cap. 4 (`:129`) passam a `Edit|Write|NotebookEdit` (commit `c87c9bc`, captura `livro-settings.txt` regerada); issue do kit
**#19**. `$CLAUDE_PROJECT_DIR` = raiz do projeto onde a sessão começou (worktree fica; `cwd` acompanha). (4) B.6 com oito
linhas na ordem de B.1; regras: "revisar os `paths` antes da primeira sessão" no B e na A.2; DoR: "confirmar quem preenche
cada campo"; "o formato sintoma → primeiro movimento vale em qualquer stack; os cinco sintomas do modelo pressupõem rastro
distribuído, fila morta, breaker e fornecedor pago — troque os que a sua stack não tem" no B e no A (a primeira
versão dizia "são os do serviço real", atribuição que o modelo não faz — pega na rodada 7). (5) B.2: o agente encontra o ADR pelo contexto canônico e a decisão é cobrada pelo teste que `enforced-by`
nomeia; sigla ADR uma vez; Honestidade "só ficam completos", "cada laboratório (apêndices E e F)". (6) Duas fichas
reconferidas em 11/09 com frases literais (`curl | grep`), coluna Caps. com B; spec MOD-04 exige chave para comportamento
de ferramenta ou padrão.

**Consequências.** B: 5,6 → 6,6 pp estimadas, **pp. 251–257 (7 impressas)**; livro em **303 pp**. Rodada 7 do
`book-reviewer` na `kit--v0.5.2`, com reverificação lateral do A e do cap. 4. Numeração das lições: o store deu L-035
(apêndice A) e L-036 (este); as duas candidatas do cap. 14 chamadas de L-035/L-036 no handoff daquele capítulo seguem
sem registro e receberão L-037/L-038.

### AD-040 — Apêndice D: o catálogo do livro pina tag e commit; instrução não é catraca; sucesso se confirma com inventário, não com silêncio

**Contexto.** A revisão externa do apêndice D (11/09) achou: "`ref` pinado numa tag … só muda de versão quando alguém
edita esta linha" — contradiz o cap. 13 e a doc ("Git-based plugin sources support both `ref` and `sha`"; "When both
… the `sha` is the effective pin"), e a entrada `kit` do catálogo só tinha `ref`; "o único que escreve é o
`test-designer`, e escreve teste" — o agente tem `Write` e um prompt que promete "o hook bloqueia o resto", mas o
plugin registra um hook só (`SessionStart`) e o `protect-paths.sh` do instalador não nega escrita fora de `tests/`;
"deu certo quando o hook de sessão está no lugar" — o `tlc-version.sh` fica calado sem rede, sem `curl` e com
cache, então silêncio não prova nada; escopo padrão `user` não dito ("installs to user scope unless you pass
`--scope`"); os dois servidores MCP (Atlassian, ClickUp) tratados como inventário, quando "start automatically when
the plugin is enabled"; "atrasada" onde o cap. 13 diz "diferente"; mensagens do hook fixando `@whitebeard-kit`;
"`AGENTS.md`: ninguém pode escrever por você" (o `apply.sh` copia um esqueleto); D.2 misturando o que o plugin carrega
com o que fica no repositório; zero chaves de fonte; spec e validação na 0.5.1. Recusados: harness "público" como
bloqueio (é o gate M7 — medido em 11/09: PRIVATE, anônimo 404; o teste de aceite entrou no checklist da WHI-63),
`draft`, tag nova do kit antes do bump, leitor-teste com outra persona, semver no hook.

**Decisões.** (1) A entrada `kit` do catálogo do livro passa a trazer `ref` **e** `sha`
(`db6605cf63e32dd698bcd502798be3bbf646c31c`, o commit da tag; commit `218acf7`); as capturas do catálogo mudam de
faixa (`11,21p` / `22,35p`) e o cap. 13 diz "pinada numa tag — e, desde esta edição, também no commit"; o gotcha do
bump no `AGENTS.md` inclui o `sha`; o harness recebe isso na próxima republicação (ato do fundador). (2) D.1 diz o
escopo padrão e o `--scope project` para time; diz que os MCPs sobem com o plugin e pedem autorização; e troca o
silêncio do hook por verificação positiva (`claude plugin list` + `claude plugin details`, inventário 3/9/1/2), com
chave. (3) D.2 ganha a coluna "Chega por" (plugin · `apply.sh` · repositório); `test-designer` "instruído a escrever
só em `tests/` — instrução, não catraca"; produção "quando o ambiente já dá acesso só de leitura"; `hooks.json` é
configuração de hooks, o manifesto é `plugin.json`. (4) D.3 diz que a dependência rastreia `main` sem restrição
(AD-032), a versão testada (3.3.0), "diferente da de origem", "aviso proativo", e que as mensagens citam
`@whitebeard-kit`. (5) D.4 e Honestidade reescritas (esqueleto do `AGENTS.md`; "dois barram, dois formatam, um
avisa; leia o manifesto, os agentes e o `.mcp.json`"). (6) Kit: issues **#20** (prompt do `test-designer`) e **#21**
(mensagens do `tlc-version.sh`). (7) Spec 093: PLG-02 com MCP e "chega por", PLG-03 sem "podem escrever", PLG-08
novo; rodada 9 do `book-reviewer` na `kit--v0.5.2`; ficha `[Claude Code plugins, 2026]` reconferida em 11/09 com
frases literais, Caps. + D.

**Consequências.** O catálogo do livro aplica a si mesmo o que o cap. 13 ensina. D: 3,5 → 4,8 pp estimadas (teto 6) = pp. 266–270, 5 impressas; livro em 304 pp.

### AD-041 — Apêndice C: a tabela "demonstrado × prometido" se remede a cada bump; garantia de ferramenta na prosa só com chave e dentro da fonte; o checklist marca o projeto, não o kit

**Contexto.** A revisão externa do apêndice C (11/09) achou a linha do gerador em C.7 ("prometido — não há gerador na
ref pinada") um bump atrasada: na 0.5.2 o kit marca `[x]` a fase 2 (gerador no laboratório) e o cap. 2 já imprime a
saída real — a Onda 5 releu o cap. 2 e não o C (L-036, a mesma espécie da B.1). Com ela caem "seis × seis" e "três
dependem de trabalho que ninguém fez". Achou também: C.0 com quatro métricas da DORA citando o levantamento de 2024,
quando o cap. 15 e `[DORA metrics, 2026]` dizem cinco (a quinta, taxa de retrabalho de deploy, desde 2024) e o
"+ rework" do kit é medida local (issue #15); "OTel de chamadas de ferramenta torna a sessão reconstruível" sem dizer
que, por padrão, a telemetria oculta prompt, argumentos e conteúdo (doc de 11/09: "Spans redact user prompt text,
tool input details, and tool content by default"); "irrecuperável" e "sai da prosa" desalinhados com o próprio cap.
15 ("não se refaz depois — o histórico reconstrói uma parte"; "mais o ponteiro de uma linha"); `[x]` pré-marcado num
modelo de adoção; `CODEOWNERS` "declara quem revisa" (GitHub: pede revisão; obrigar é proteção de branch); `/context
< 10 %` sem dizer o que se mede nem que o teto é do kit; hook "não deixa"; N/A sem decisor nem releitura; spec e
design na 0.5.0, tasks em andamento e **leitor-teste nunca feito** para o C. Recusados: caixas de classe D para
ponteiros a capítulos que carregam a evidência (cap. 1 `:205-206`, cap. 4 `:199-200`, cap. 15 `:195-197`); tag nova
do kit antes do bump; `draft`; fórmulas de métrica e protocolo de reconstrução dentro do apêndice.

**Decisões.** (1) C.7: linha do gerador vira "demonstrado no laboratório — cap. 2; no serviço real a casa GERADO
ainda é convenção", tabela 7 × 5, prosa recontada; spec CHK-04 exige a régua e a remedição a cada bump. (2) C.0 nomeia
as cinco da DORA com `[DORA metrics, 2026]`, chama o "+ rework" de medida local, e diz onde cada número sai (histórico
+ registros de deploy da esteira; "mede a variação — desde que meça o fenômeno"; proteção de branch se confere na
plataforma). (3) Duas fichas novas — `[Claude Code monitoring, 2026]` (os `OTEL_LOG_*` e o "redact … by default") e
`[GitHub Docs code owners, 2026]` (pede revisão; obrigar é proteção de branch) — e a página de comandos entra em
`[Claude Code docs, 2026]` (linha do `/context`); apêndice H em **72** referências (60 altas). (4) Frase depois do
painel da fase 2: o `[x]` é do laboratório do kit, não do projeto; comentário na issue **#15** do kit (terceiro defeito
no mesmo arquivo). (5) Meia frase em cada limite: hook "nega a tentativa que ele cobre"; N/A "com o gatilho, quem
decidiu e quando olha de novo — a função continua, muda quem a exerce"; "≤ 400 linhas" é orçamento do kit; "primeiro
merge" no lugar de "primeira semana"; "gabarito escrito antes de rodar"; "horizonte indicativo"; C.6 com o ponteiro
de uma linha; C.0/C.7 com "não se refaz depois" e os campos da linha de base. (6) Feature 092: spec (0.5.2, CHK-04,
CHK-08), design, tasks; **leitor-teste rodado pela primeira vez** e rodada 12 do `book-reviewer` na `kit--v0.5.2`.

**Consequências.** C: 8,6 → 10,0 pp estimadas (teto 12) = pp. 258–266, 9 impressas; H 9,8 pp; livro em 306 pp. Regra que fica: **o checklist marca o projeto que
instala; o que o kit provou no laboratório vai no CHANGELOG ou entre parênteses, nunca na caixa.**

### AD-042 — Apêndices com voz de referência; o momento de instalar volta ao capítulo 13 e o endereço do harness ao capítulo 0

**Contexto.** Leitura do fundador (12/09): "a prosa dos apêndices é difícil de ler, pouco fluida; o apêndice do plugin
não devia ser capítulo?". Medido na prosa (sem tabelas, painéis e caixas de código): remissões a capítulo/apêndice/seção
por mil palavras — capítulos 1,4–7,6; apêndices A–F 10,3–16,1; frase média do D 22,8 palavras com 12 % acima de 45 (o
maior do livro; capítulos ≤ 8 %). Travessões não diferenciam (~20 por mil em ambos). Causa: os apêndices herdaram a
estrutura de capítulo do guia (tensão → … → honestidade) — cada spec **exigia** a caixa `.honesto` (ARV-07, MOD-06,
PLG-06, NODE-10, DOT-06), o E tem caso real, E.8/F.6 são o "você consegue" — e as rodadas de revisão externa
acrescentaram orações de ressalva em vez de reescrever frases. Achados do leitor-teste ainda no texto: "tese do livro
em miniatura" no D.2 ("argumento, não referência"), preâmbulo de 400 palavras no C, tabela repetida A.2 × B.6, três
linhas de escrituração na Honestidade do A. O gate de leitura não pegou porque avaliou consulta (leveza 4/5); o
fundador leu corrido. Estrutural: **nenhum capítulo manda instalar nada** — fora do 13, `plugin install`,
`marketplace add` e `apply.sh` não aparecem em capítulo; o 13 §3 manda ao D.1; o cap. 0 §7 promete "um laboratório
público que você executa na sua máquina" sem dizer onde; os caps. 7–12 usam agentes e skills do kit antes do 13.
Plano em `.specs/plans/2026-09-12-apendices-voz-de-referencia.md`.

**Decisões (do fundador, 12/09).** (1) O D **não** vira capítulo: o momento de instalar entra no 13 §3 (os dois
comandos, a prova positiva por `plugin list`/`details`, a escolha de catálogo e as duas linhas de segurança — MCPs
sobem com o plugin; leia os cinco hooks antes), o endereço do harness entra no cap. 0 §7, o cap. 12 aponta o cap. 0
em vez do D, e o D encolhe para referência (≤ 3 pp; "qual catálogo é o seu" respondido; a "tese em miniatura" migra
para o 13 §2). (2) Prova: a afirmação fica na prosa e o comando que a mediu entra uma vez, numa tabela "O que
medimos" no fim do apêndice — vale para os seis `grep` do E (na Onda 1) e para o D. L-034 não muda. (3) Guia de
estilo ganha a seção **Apêndice** (voz, ≤ 1 remissão por parágrafo e ≤ 6 por mil, frase ≤ 40 e média ≤ 20, ≤ 1 par de
travessões, prova em tabela, Honestidade só pelo critério da caixa) e o gate `tools/check-apendice.py` em `make
check` — A–D agora; E–H quando a Onda 1 os revisar. (4) Specs 090–095: `.honesto` deixa de ser obrigação. (5) Cortes
nomeados: A (abertura em um parágrafo; "três linhas da tabela… a razão é literal" fora; Honestidade sem os hooks
deste livro), B (B.6 vira remissão à A.2 com as razões que A.2 não traz), C (preâmbulo em quatro linhas; DORA +
rework em tabela), D (reescrito). (6) Leitor-teste de apêndice com duas perguntas: consulta e leitura corrida.

**Consequências (12/09, fechadas).** Guia › Apêndice + `tools/check-apendice.py` no `make check` (A–D; E–H na Onda 1);
specs 090–095 com Honestidade condicional, ARV-10/MOD-08/CHK-09/PLG-09 e PLUG-10 (cap. 13). Leitor-teste com as duas
perguntas: A leveza 4/replicabilidade 3→4; B 4→5/3→4; C 3→4/3→4; D 4/3 (duas regressões do corte — README do harness e
carimbo do painel — reabertas e fechadas). Revisor: A rodada 9, B 8, C 13, D 10, cap. 13 rodada 10 — todos PASS WITH
FIXES → reverificação PASS; caps. 00 (rodada 3) e 12 (rodada 6) PASS por diff. Achados que valem lição: "hook
declarado no manifesto" (é `hooks/hooks.json`); `jscpd` "gratuito" sem ficha; "duas partes"/"tabela" no lugar de
"para o seu efeito prático"/"formato" no A; e um `\g<1>` literal de regex que apagou uma linha em três specs
(090/091/092) — os revisores acharam. Métricas finais na prosa: remissões/mil A 3,9 · B 3,0 · C 5,2 · D 4,4 (eram
9–13); frase média do D 22,8 → 17,1. Páginas: estimativa −3 pp; **impresso inalterado, 306 pp** (cap. 13 pp. 193–207 =
15; A 244–250 = 7; B 251–257 = 7; C 258–266 = 9; D 267–271 = 5) — a AD-042 pedia D ≤ 3 pp e ficou em 3,8 est.; a spec
(≤ 6) vale. `make all validate` 0, epubcheck 0/0/0. L-037 registrada. **Snapshot republicado em 12/09 pelo fundador** (`git push publico publico:main`, `c340860..6ced25d`, árvore de
`75c2774`, verificação limpa): a cópia pública pina `kit` por `ref` **e** `sha` — o 13 §3 e o D.1 batem com o artefato
(P-47 fechado). **Fica**: E–H na Onda 1 com a mesma régua. Regra que fica: **apêndice é consulta; o que
é argumento vai para o capítulo, e o que é escrituração da produção vai para `docs/`.**

### AD-043 — Revisão externa do apêndice E na mesma passada da voz de referência; ausência se afirma no commit integral; "nada cobre X" exige grep nos hooks (12/09/2026)

**Contexto.** A revisão externa do apêndice E (12/09, `capitulo94_GPT.md`, 20 achados + 9 de clareza, 7 "bloqueantes")
chegou no dia em que a AD-042 mandou reescrever o E em voz de referência (`check-apendice.py` acusava 15 erros: 16,5
remissões por mil, um parágrafo com seis). Contra-verificação (parecer `.specs/plans/2026-09-12-revisao-externa-gpt-apendice-e.md`):
três contagens nossas envelheceram com o bump e a re-sanitização (L-036) — 24 → **25** arquivos em `assets/des`
(`commitlint.config.js` entrou em 09/09 pelo cap. 12), "linha 14" do `protect-paths.sh` → linha 43 na 0.5.2 (byte a
byte continua verdadeiro: `diff` vazio ×3), *Never* com **cinco** itens (o quinto imposto pelo CI do kit, não pelo gate
do laboratório); a prova de ausência media `assets/des` e a prosa concluía sobre o serviço — **`git grep` no commit
integral `da5c1e3` confirmou as cinco ausências** (`RN-`, characterization/snapshot, dependency-cruiser, `PreToolUse`:
0 arquivos; `migration`: 8 linhas em 6 arquivos, todas comentário ou README, 0 pastas; em `.cursor/rules/` um
submódulo de playbooks cujas duas regras por caminho são do próprio vault); `traceability` sem autoria nem escopo na
prosa (a ficha já tinha os dois; o serviço trava 3.2.3 no lockfile — fonte privada); NODE-09 ambígua; "copie tudo"/
"nada", "sem mudar uma linha", "documento nenhum é catraca", `npm install` como ajuste (o instalador não instala nada),
rota de saúde como receita universal, "é a saída que quebra o consumidor". O GPT inflou severidade (nenhum bloqueante
era afirmação falsa central) e pediu `draft`, legenda de definições no E, procedimento de permissões e manual do npm
no E.8 — recusados (cap. 13 §5, A.2 e cap. 4 carregam isso; o apêndice é consulta).

**Decisões (do fundador, 12/09 — as sete recomendadas).** (1) Uma passada só: parecer + AD-042. (2) Prova de ausência
em duas colunas na tabela **E.9 "O que medimos"** — cópia sanitizada (25) e commit integral (`git grep`, 12/09), com os
comandos no `design.md`; nada novo sanitizado. (3) `traceability@3.2.3`, MIT, "do autor deste livro", correlação e
`traceparent` — não *spans*. (4) NODE-09 estreitado para "dependência que o texto manda instalar". (5) Seis verbetes no
G (baseline, casos dourados, dependency-cruiser, `enforced-by`, placa, `PreToolUse`) em vez de legenda no E. (6) Issue
kit **#22** (*Never*: item 4 não cita as catracas; item 5 é o CI do kit). (7) Sem `draft`. Regras que ficam:
**ausência no serviço só se afirma medida também no commit integral, com o universo na frase** (NODE-02 v3);
**número de linha de hook não entra na prosa** — âncora do cap. 4 (NODE-04 v3); **antes de escrever "nada cobre X",
`git grep X` em todos os hooks e no `deny` da tag** (L-038).

**Consequências (12/09).** E reescrito (1 650 palavras de prosa; 5,5 remissões por mil; média 17,1; `check-apendice` 0;
`Makefile` cobre `book/94-*.md`); E.9 nova; caixa `svc-09` e Honestidade sem repetir contagens; fichas `[traceability,
2025]` reconferida e `[Jest, 2026]` com a página do CLI (`--testNamePattern`, duas frases literais por `grep -c`); G +6
verbetes; spec v3 (NODE-02/04/09/11), design v3 (comandos do commit integral, lockfile, `-t` rodado: 5/46/51), tasks
T12. Leitor-teste (duas perguntas): consulta 4/5, leitura corrida 3/5, (a)(b)(c) ≈ 1 min cada, leveza 4, replicabilidade
4 — cinco pedras aplicadas. **Rodada 4 PASS WITH FIXES**: um bloqueante **meu** — "nada para `--no-verify`" quando
`guard-bash.sh:32` nega antes de executar (L-034 reincidiu pelo caminho dos apêndices B e D: o remédio virou achado; a
issue #22 nasceu com o mesmo erro e foi corrigida — título, corpo e comentário); "seis comentários" eram 8 linhas em 6
arquivos; "seis exemplos" eram cinco + README; tabela HTTP sem colunas; NODE-11 recalibrado (9,5 estimadas = 10
reais). Reverificação **PASS** (todas aplicadas; resíduo no design — a célula "sem rampa" media a cópia, passou a medir o lint do commit integral: 0 `warn` em 27 linhas). E = **pp. 272–281, 10 impressas** (teto); **306 pp**; `make check` 0.
Faltam na Onda 1: apêndices F–H.

### AD-044 — Apêndice não é lista de frases: a régua de referência precisa de ligação, e coesão não tem métrica (12/09/2026)

**Contexto.** Horas depois de o apêndice E fechar a rodada 4, o fundador o leu como leitor: *"uma leitura sem fluidez;
li e não entendi o que se deseja mostrar; parece um conjunto de frases diretas sem ligação com a seguinte nem com o
contexto"*. Medi antes de responder. Frases que abrem retomando a anterior: E 6,2 %, contra 10,8–16,3 % nos capítulos e
26,7 % no apêndice D — o E era o texto menos amarrado do livro. A variação do tamanho da frase caiu de 11,5 para 9,0 na
passada da AD-042, ou seja, quase toda frase passou a ter o mesmo fôlego. Três causas, todas minhas: (1) o gate novo
mede excesso (remissão, tamanho) e **nada** que produza ligação, então otimizei para ele e cortei as orações que
explicavam; (2) a decisão D2 da AD-042 — tirar os `grep` da prosa para uma tabela — vale para A–D, onde o comando era
acessório, e não valia para o E, onde a medição **é** o argumento: sobraram sete "(E.9)" no meio das frases, cada um
uma parada sem recompensa; (3) o teto de 10 pp me fez cortar explicação em vez de fato — o parágrafo que lia a tabela
de tradução virou um aforismo de dezoito palavras, e o leitor passou a receber o slogan sem o fato. Somo um quarto: o
`leitor-teste` tinha dado **3/5 em leitura corrida** e eu embarquei no 4/5 de consulta.

**Decisões (do fundador, 12/09: "faça isso; preciso que esteja bom para o leitor").** (1) **Regra de ligação** no guia ›
Apêndice: cada seção abre dizendo o que está em jogo e fecha dizendo o que o leitor leva; a medição que sustenta uma
ausência é narrada na frase; parágrafo novo retoma o anterior. (2) **Ponteiro seco proibido** — `check-apendice.py`
ganha a regra 6 e reprova "(E.9)", "(D.5)" e afins na prosa; achou dois fora do E, no A e no C, corrigidos dizendo a
coisa na frase. (3) **Coesão não vira métrica.** Testei duas (frase que abre retomando a anterior; frase que repete
termo de conteúdo da anterior) e nenhuma separa prosa ligada de prosa picada — pela segunda, a versão reprovada
pontuava **melhor** que a reescrita (25,4 % contra 16,0 %). Quem julga é a pergunta de leitura corrida do
`leitor-teste`, com piso 4, e o gate B do revisor. (4) **Teto do E vai a 11 pp**: a passada gastou uma página em
ligações, e cortá-la de volta desfazia o conserto — medi isso no meio do caminho, quando um enxugamento derrubou a
coesão de 11,8 % para 7,8 %. Regra que fica: **quando a conta de página não fechar, tire um painel ou peça a página,
nunca a ligação**. (5) A caixa `.caso-real` do E sai: a síntese que ela repetia passa a fechar a E.1, onde o leitor
precisa dela; o registro do caso continua na ficha 43 do inventário, com fonte, classe e sanitização, e o front matter
vai a `cases: []`, como nos outros sete apêndices — o guia › Apêndice não prevê caso real.

**Consequências (12/09).** E reescrito por inteiro (prosa 1 650 → 2 060 palavras; nenhum ponteiro no corpo; E.9 vira
consulta); spec v4 com **NODE-12** (ligação, ponteiro, piso de leitura corrida) e NODE-11 em 11 pp; guia › Apêndice com
a regra de Ligação e o registro de que coesão não se mede; `check-apendice.py` com a regra 6, rodando em A–E.
Passada de coesão também em **A–D** (23 parágrafos, a partir de uma leitura
independente): aberturas e fechos de seção, pontes, e ponteiros trocados pela coisa dita na frase. Caixa `.caso-real`
do E removida, com `docs/politica-de-evidencia.md` ganhando a seção **"Apêndice: classe D sem caixa"** (fonte e classe
na ficha, sanitização no painel e na ficha, autorização em `docs/autorizacoes/`) e a ficha 43 atualizada. Glossário com
`isolatedModules`. **Leitor-teste v4: leitura corrida 4/5** (era 3) e as nove seções entendidas uma a uma.
**Rodada 5 PASS WITH FIXES → PASS nos cinco apêndices.**

**O preço do conserto, medido (12/09).** A passada de forma custou **quatro fatos falsos meus** numa sessão, todos na
oração nova que liga: a razão de a rota de saúde ficar fora do contrato (inventei "quem a chama não manda corpo"; a
fonte diz outra coisa), o motivo do time do cliente ("mecanizar nunca chegou ao topo da fila" — classe D sem
evidência), "a 3.3.0 é o que você deve esperar" contra uma entrada pinada em `main`, e ADR como termo que "o livro
quase não usa". Três os pegou o revisor, um eu peguei sozinho; nenhum chegou ao impresso. Antes deles, a troca de um
ponteiro por prosa no apêndice C tinha inventado a razão de a fase 4 não ter critério e **contradito a caixa da própria
seção** (L-039). Lição que fica: **L-040 — passada de forma é passada de conteúdo disfarçada; oração que explica um
porquê exige a mesma conferência na fonte que um número, e sem fonte a frase fica no observável.**

### AD-045 — O scanner de harness entra como instrumento de leitura, não como modelo; a formulação de Böckeler entra no Fecho (13/09/2026)

**Contexto.** O fundador descobriu a skill `harness-score` (CLI 1.6.5, MIT) com o livro já escrito e pediu para ver se os
níveis, as dimensões e os índices dela têm a ver com o livro, com foco no leitor. Medido só leitura: livro L2, kit L1,
laboratório L2, serviço real L1. O scanner mede presença de arquivo na casa REPO — o esqueleto do cerco do apêndice A —
e declara não medir prática de time. Diverge do livro em sete pontos (plano `.specs/plans/2026-09-13-harness-score.md`
§ 3): a escada começa pelo contexto e a do cap. 1 pela fundação; hook registrado ≠ hook que nega; pipeline que chama
teste ≠ check obrigatório; o *effective* soma o contexto pessoal; plugin invisível; sensor fora do ecossistema não
conta; `--min-level` contra o loop de encolher do cap. 15 §7.

**Decisões (do fundador, 13/09).** **D1 sim**: a C.0 ganha a linha de base do cerco — comando com versão fixada, o que o
score não vê e onde conferir — e o G a ponte de vocabulário, na Onda 1, C.0 antes do G. **D2 sim**: issue pública no
projeto do scanner sobre plugin invisível, com o texto em inglês aprovado por ele antes de publicar. **D3 sim, nesta
edição** — contra a recomendação, que era não: a formulação de Böckeler (guias e sensores, o harness como regulador
cibernético) entra no Fecho › "Sem os nomes", com ficha nova. **D4 não**: nenhum nível, porcentagem ou badge impresso.

**Consequências (13/09).** C.0 com parágrafo, tabela de cinco linhas e fecho sobre a ordem, cada linha provada por
mutante na 1.6.5 (hook que deixa tudo passar e pipeline que chama teste que imprime "ok" ganham o ponto; skill de
plugin não conta; skill pessoal conta só no *effective*) — o M2 corrigiu a linha "pipeline presente", que sozinho só leva
um dos três checks de CI (CHK-10). Fichas `[harness-score, 2026]` e `[Böckeler harness, 2026]`; H em 74 (62/11/1). G:
ponte em `harness` e `placa` ("guia quando o guia é só texto" — no artigo, guia inclui script de bootstrap e codemod);
`catraca` sem ponte ("guardrail" não está no artigo). Kit #23 (`.env` fora de dois `.gitignore`); `.gitignore` do livro
corrigido. CTX-04 do laboratório (comentário antes do frontmatter das `.mdc`, também em `cursor/rules/` que a rota
`--cursor` entrega) sem conclusão: o teste no `cursor-agent` pede login. Primeiro build: Fecho em 4 pp — a frase nova
empurrou a frase final do livro para a p. 240.

**Revisão e fechamento (13/09).** Frase do Fecho encurtada ("guias que antecipam, sensores que observam depois") → 3 pp.
Leitor-teste da C.0 4/4 (consulta/leitura corrida), quatro emendas. Evidence-checker: as duas fichas conferem. Revisores
independentes: **C rodada 14** PASS WITH FIXES → reverificação (M2c: jobs `test`/`lint` que só rodam `true` levam CI-02/03 —
a linha virou "o arquivo do pipeline cita teste e lint"; campos `level`/`effective.level`; "sempre na mesma versão"; R14-6
quebra de palavra na p. 261 corrigida); **G** PASS WITH FIXES → PASS (ponte do `placa` só para documento e comentário,
"não impedem a ação", remissão "(Fecho)", abertura do G com a regra nova; `check-remissoes.py` passou a ler todo "(N)" do
verbete e "(Fecho)" = 16, com dois mutantes — 93 → 97 conferidas; L-041); **Fecho rodada 2** PASS WITH FIXES → PASS (P-1
"vocabulário **de controle** anterior aos nomes"; P-2 base da comparação na ficha). **Teste no Cursor** (depois do login do
fundador): o carimbo antes do `---` faz a rule `.mdc` não carregar (0/2 × 2/2) — kit **#24**, que alcança o plugin do Cursor,
o `--cursor` e os laboratórios; o CTX-04 do scanner acertou. **Pendentes do fundador**: D5 (o texto do livro sobre as rules do
Cursor; recomendação: meia frase na caixa de paridade do cap. 13) e aprovar o texto da issue upstream. `make all validate` 0,
todos os checadores 0; C pp. 258–267, Fecho 237–239; livro com uma página a mais (309 no PDF).

### AD-046 — Corrigir em vez de avisar: segundo bump do kit antes do lançamento, só com as rules do Cursor (13/09/2026)

**Contexto.** O teste no `cursor-agent` provou que as duas rules por caminho que o kit entrega ao Cursor (plugin,
`apply.sh --cursor`, laboratórios) não carregavam em nenhuma tag publicada, de `kit--v0.2.0` a `kit--v0.5.2`: o carimbo do
gerador ficava antes do frontmatter (kit#24). A primeira proposta foi uma decisão de texto (D5: meia frase na caixa de
paridade do cap. 13). O fundador perguntou por que não corrigir — e a resposta era que o livro fixa a tag, e tag não se
move; corrigir só na `main` não alcançaria o leitor.

**Decisão (do fundador, 13/09: "Faça a opção A").** Tag nova do kit só com #24 e #23 e bump do livro antes do
congelamento, revendo a regra "um bump só do kit" (plano v2 › O que não muda). As outras issues abertas passam para a
v0.5.4. A D5 deixa de existir: com as rules carregando, o texto não precisa de ressalva.

**Consequências (13/09).** Kit `kit--v0.5.3` (`bd7a200`, tag anotada, CI verde): carimbo como comentário YAML dentro do
frontmatter; `build-cursor.py --check` reprova `.mdc` sem `---` na linha 1 e `--selftest` prova com mutante; quatro `.mdc`
dos laboratórios corrigidas à mão; `.env` no `.gitignore`; CHANGELOG e ERRATA. Reteste no `cursor-agent` sobre os arquivos
reais: 2 de 2 e 3 de 3 rodadas válidas, controle da v0.5.2 0 de 2. Livro: `book.yaml`, `kit_ref` ×26, catálogo com `ref` e
`sha`, README, guia do leitor, inventário, 11 capturas (as nove que só mudavam pelo carimbo `@ sha` ou pela data
revertidas; as duas da Onda 6 seguem revertidas); `make all validate` 0; PDF sem `kit--v0.5.2`. **Revisor por diff: PASS
WITH FIXES, nada no texto.** O achado médio foi meu: a mensagem do commit `e6b31c8` afirma que "nenhum arquivo injetado
muda de conteúdo", e dois mudam — `plugin.json` (só a versão, antes do trecho impresso) e `docs/cursor-paridade.md` (uma
linha em branco movida para depois do `end`); os dois painéis saem idênticos no PDF (p. 72 comparada antes e depois). A
prova falhou calada porque passei a lista de caminhos numa variável sem aspas e o zsh não a dividiu em palavras — o
`git diff` recebeu um caminho só e saiu vazio (L-042); o mesmo tipo de falha já tinha escrito "na tag ``" na ERRATA do kit
na mesma sessão, e foi pego no artefato. O commit não foi reescrito, porque a captura do catálogo carimba `e6b31c8`
(L-010); a correção fica aqui e na linha M5f do roadmap. Também corrigidos: STATE › Branch, o "3/3" do roadmap e os corpos
de onze issues do kit que ainda miravam a v0.5.3. Snapshot público refeito com a tag nova; o push foi autorizado pelo
fundador na sessão.

### AD-047 — Apêndice F: o mecanismo do exemplo se descreve pelo efeito medido; kit corrigido na v0.5.4, no fim da Onda 1 (13/09/2026)

**Contexto.** O parecer do GPT (12/09) chegou antes das mudanças de 13/09; contra-verificado na `kit--v0.5.3` com o SDK
.NET 10.0.103. O bloqueante procedeu e alcançava o leitor: o `Directory.Build.props` do exemplo — idêntico ao que o
`--dotnet` copia — fixa `AnalysisLevel=latest-Recommended`, e o valor composto prevalece sobre o `AnalysisMode=Minimum` do
projeto legado; o build carregou o conjunto Recommended nos dois. O texto dizia que a rampa "não estava em uso porque não
há legado grande o bastante" (causa inventada, L-040) e citava o cap. 2 por um "gerador ausente" que envelheceu com a v0.5.2.

**Decisões (do fundador, 13/09: "Siga e faça a A").** D-F1 = A: corrigir o kit (issues #25 rampa, #26 reprodutibilidade,
#27 permissões do perfil .NET) numa **v0.5.4 única no fim da Onda 1**, junto com o que G e H trouxerem; até lá o texto
descreve a tag fixada, com a troca testada. #28 (formatação) e #29 (contrato e comentário sem fonte) ficam abertas.

**Consequências (13/09).** F reescrito: três mecanismos com seção; gate cobra quatro de cinco; contrato .NET é política;
specification é o predicado e o resto mora no agregado; tabela de prefixos com arquivo; a precedência medida e a troca
(e o que acontece sem a linha do modo); SDK, `nuget.config`, código confiável, `--no-build` no gate; Honestidade com data,
SDK e resultado. Três fichas (MSBuild props, `dotnet format`, `dotnet test`); H em 77 (65/11/1), e a H.5 e o título do
painel, que estavam parados desde 09/09, corrigidos. F no `check-apendice` (0 erro); spec com DOT-08..10; `tasks.md` criado.
**Gate**: o `check-citations.py` não lia chave começando por minúscula — onze citações do livro nunca tinham sido conferidas;
corrigido com mutante (151 conferidas; L-043). Evidence-checker confere; leitor-teste 4/4; rodada 7 PASS WITH FIXES →
reverificação fechada. F nas pp. 284–291; `make all validate` 0. Pareceres de G e H prontos, aguardando o fundador.

### AD-048 — Apêndice H: a lista impressa traz só o que o texto cita, a confiança sai inteira e cada material diz como o leitor o reconhece (13/09/2026)

**Contexto.** O parecer do GPT (lido sobre o H de `fe89e9c`, 10/09, 70 referências) foi contra-verificado na árvore de
13/09 sem desfazer o que mudou depois (H.1 e H.5 em 77, fichas do C, da AD-045 e do F, chave minúscula). Procederam, com
mutante reproduzido, o gate que aceitava chave escrita fora da tabela; cinco fichas nunca citadas contadas como se
sustentassem o texto; confiança composta virando selo único; a MIT e o texto do livro tratados por paráfrase; "quinze
nesta edição" (são 17); e dois defeitos nossos: "nenhum trecho de código foi digitado à mão" (os comandos de instalação
são) e Cihan classificada média pela régua errada.

**Decisões (do fundador, 13/09).** D-H1 e D-H2 como recomendado: Cihan para alta (número lido na fonte primária; a
ressalva de *preprint* no "O que NÃO diz") e a lista impressa só com as fichas citadas, as outras marcadas "leitura de
apoio". D-H3 "sempre em prol do leitor": o teto é o que o PDF medir. D-H4: redação sugerida por nós para os direitos do
texto. **Canal do pedido de autorização: contato do site `whitebeard.dev`, confirmado pelo fundador em 13/09 ("segue do jeito que tá").**

**Consequências (13/09).** `tools/citacoes.py` passa a ser a leitura única da tabela e das citações: chave só da primeira
célula, chave duplicada e linha com ≠ 7 células reprovam, célula com `\|` respeitada. `bibliografia.py` imprime só as 72
citadas (65 alta, 7 média), mostra a confiança composta inteira, confere a marca de apoio e as contagens da H.1 — 18
mutantes. H.1–H.5 reescritas na voz de referência (`check-apendice` 0; o H entra no gate); H.3 com versões e licenças
das ferramentas e as famílias tipográficas medidas no PDF; H.4 em tabela (material · onde está · licença · o que você pode
fazer), com o material reconhecido pelo começo do título do painel e o canal do pedido; `NOTICE.md` igual; spec com
FON-02/04/07/08 reescritos e FON-09/10. Leitor-teste (um bloqueio: a quem pedir) e três rodadas do `book-reviewer`: a 8
reprovou a lista impressa (cinco citações cortadas pela barra dentro de célula; L-045) e três afirmações de processo; a 9
reprovou quatro afirmações do livro sobre si mesmo, uma nascida da correção anterior (famílias tipográficas: o PDF embute
oito; L-046), e o cabeçalho do gerador impresso; a 10 aprovou com correções (uma afirmação de processo — o que foi proibido nos títulos —, um painel do cap. 9 sem prefixo de origem, fechos de H.3 e H.5), todas conferidas no PDF; o `inject.py` ganhou a catraca que reprova título de painel sem prefixo (kit, laboratório, este livro, serviço real), com mutante. L-044 (mutante que reprova pelo motivo errado). H nas
pp. 301–313 (13 pp, a última com 4 linhas, viúva para a Onda 6); livro com 313 pp; `make all validate` 0.
Fora do escopo, para a Onda 6: emoji colorido na p. 148; capturas públicas de arquivos que o snapshot exclui.

**Data.** 2026-09-13. **Status.** active.

### AD-049 — Apêndice G e Fecho: a régua do glossário vira gate, e a régua de classificação do Fecho se aplica linha a linha (13/09/2026)

**Contexto.** Os pareceres do GPT sobre o G (lido em `c7f0c0b`, 09/09) e o cap. 16 (lido em `c7f0c0b`, 10/09) foram
contra-verificados na árvore de 13/09. No G, seis verbetes ensinavam o contrário do livro ou da fonte (`pinado`, `plugin`,
`OpenAPI`, `OpenTelemetry`, `/context`, `sub-agente`), a estatística da G.2 tinha envelhecido, e a contagem da régua do G.1
era refeita à mão e já errara em quatro registros. No Fecho, a tabela chamava de *direta* uma linha que o próprio cap. 1
diz medir "andaime, não repositório", a abertura falava pela indústria contra a fonte citada, e *loop engineering* aparecia
como tendência sem fonte e ausência sem busca declarada.

**Decisões (do fundador, 13/09: "Siga").** D-G1: a régua do G.1 vira gate (`tools/check-glossario.py` no `make check`).
D-16-1: a linha vira "O andaime decide", *direta*, "em benchmark". D-16-2: *loop engineering* sem afirmar circulação, com a
busca declarada. Na rodada do revisor, a régua das classes aplicada linha a linha pôs também a tarefa atômica (Kwa,
experimento com agentes) em *indireta* — mudança além da D-16-1, aplicada pela orientação do fundador de seguir as
recomendações em prol do leitor; reversível numa palavra.

**Consequências (13/09).** G: abertura com a régua como condição necessária e o filtro de escopo; verbetes corrigidos
contra os capítulos citados (inclusive `catraca`, que dava o pre-commit como catraca, contra o cap. 4); verbete novo `CI`
(leitor-teste); G.2 sem a estatística e com o fecho como critério de marcação; `check-glossario.py` conta por parágrafo e
não conta chave de citação (mutantes M1–M4); G no `check-apendice`; 56 verbetes, 23 linhas, 9 pp. Fecho: régua das
classes antes da tabela, contagem 1/6/2/1, Hashimoto só para nome e data, loop como reavaliação, Honestidade com a
remissão ao cap. 1, 3 pp. Leitor-teste do G (4/5, 4/5); `book-reviewer` PASS WITH FIXES nos dois, com reverificação PASS WITH FIXES e as correções conferidas (N1–N5). L-048 (régua linha a linha; medir a folga antes de cortar) e L-049 (gate de contagem conta o universo).

**Data.** 2026-09-13. **Status.** active.

### AD-050 — Kit v0.5.4: a Onda 1 fecha no kit, com teste e mutante para cada conserto (13/09/2026)

**Contexto.** As revisões externas contra-verificadas dos caps. 13 e 15 e dos apêndices A–F abriram catorze issues no kit
marcadas para a v0.5.4 (D-F1 = A, AD-047): instalador que escrevia por link simbólico e dizia `= mantido` sem ler
conteúdo (#10), hook de versão que comparava texto e citava o catálogo errado (#11, #21), CLI do TLC sem versão (#12),
fase 4 sem critério (#15), lições que o instalador não entregava (#16), textos que prometiam mais do que o kit faz (#17,
#18, #20, #22), `NotebookEdit` fora da proteção (#19), rampa .NET que não acontecia, exemplo não reproduzível e
permissões npm/npx no perfil .NET (#25–#27).

**Decisão (do fundador, 13/09: "Siga").** Uma tag única, com as catorze issues; #13, #14, #28 e #29 ficam abertas.

**Consequências (13/09).** Kit em `kit--v0.5.4` (tag anotada `1c4f2ec` → commit `42f0b32`; CI verde no run 34798459547 com
os jobs `kit`, `enrichment-lab` e `orders-sample`). Três testes novos no CI, cada um provado com mutante: `test-apply.sh`
(23 casos; o `apply.sh` da v0.5.3 reprova 13), `test-tlc-version.sh` (15 casos herméticos; o hook da v0.5.3 reprova 11),
`test-dotnet.sh` (restore bloqueado, build, 14 testes, globalconfig por projeto). `ERRATA.md` do kit com os quatro
defeitos de comportamento das tags publicadas. O primeiro run falhou antes de qualquer job por um nome de passo com ": "
no YAML (L-050). **O livro continua em `kit--v0.5.3`**: o bump (inventário em `.specs/plans/2026-09-13-kit-v0.5.4.md`)
muda texto aprovado em F, B, D, A, E, cap. 13 §5, cap. 15 e C, e fica para uma rodada própria com revisão por capítulo.

**Data.** 2026-09-13. **Status.** active.

### AD-051 — Bump do livro para o kit v0.5.6: o defeito que a revisão acha no kit se corrige no kit, e a forma impressa ganha catraca para a tag (14/09/2026)

**Contexto.** O bump inventariado na AD-050 (`.specs/plans/2026-09-13-kit-v0.5.4.md`) mudou texto aprovado em A–F e nos
caps. 4, 12, 13 e 15. A recaptura da `kit--v0.5.4` parou na árvore do apêndice A: o `apply.sh` passou a imprimir o
caminho absoluto resolvido (L-051) — daí a `kit--v0.5.5` (`dcc7f7b`). Três revisões independentes do texto do bump
(cap. 13 + D reprovado; A + B + C e E + F + caps. 4 e 15 com correções) acharam, além de frases desatualizadas, que os
manifestos do plugin diziam 0.5.3 nas tags v0.5.4 e v0.5.5, e o cap. 13 manda o leitor conferir a versão com `claude
plugin details`.

**Decisão.** Seguindo a orientação do fundador de corrigir em vez de avisar (AD-046): kit **`kit--v0.5.6`** (`d194187`,
CI verde) com os dois `plugin.json` em 0.5.6 e `tools/check-versao.py` no CI (manifestos = CHANGELOG = tag, com mutantes);
issue #30 para o `rc 22` do hook de versão. O livro fixa a v0.5.6 e aplica as três revisões (`f4bf8a0`); capturas com a
ref do kit recapturadas (`707c531`).

**Consequências (14/09).** A reverificação independente de `f4bf8a0` reprovou por dois bloqueantes do próprio commit — o
reenrolamento de parágrafos longos apagou o `:::` que fechava a Honestidade do apêndice F (o pandoc só avisou, e G e H
saíam dentro da caixa; L-052) e as capturas ainda na v0.5.5 — e onze pontos, todos conferidos na tag e aplicados
(`bf67237`): "Hoje" no cap. 13, "cada um desses casos tem teste" (o quarto não tem), `global.json` com piso e não SDK
fixado, o hook que guarda a resposta por 24 h, a remissão do cap. 15 à medição que saiu. Na compilação, o PDF partia
`kit--vX` no hífen em 11 lugares (títulos de painel, terminal, painel de documento): `tools/filters/tag-inteira.lua` +
`print.css` seguram a tag e o `check-forma.py` reprova tag partida — mutante: o PDF anterior dá 11 erros; o novo, 0
(`6138e2b`; L-053). `make check` e `make all validate` exit 0, EPUBCheck limpo, 315 pp, todos os capítulos tocados no
teto. Rodadas registradas nos `validation.md` de 004, 012, 013, 015 e 090–095. Snapshot público ainda em `664288d`
(árvore de `e17e4ac`, kit v0.5.3): republicar é ato do fundador.

**Data.** 2026-09-14. **Status.** active.

### AD-052 — Resolver as issues do kit antes de publicar: v0.5.7 com as cinco abertas, v0.5.8 com o que a revisão achou nela (14/09/2026)

**Contexto.** Depois da AD-051, o snapshot público seguia em `664288d` (catálogo em `kit--v0.5.3`) e o kit tinha cinco
issues abertas — #13 (o `impact-analyzer` prometia o vault via MCP sem ferramenta de MCP), #14 (a ordem entre serviços só
no sentido de acrescentar), #28 (formatação .NET que falhava em silêncio, sem gate), #29 (contrato .NET sem gate, afirmação
sem fonte no `.editorconfig`) e #30 (qualquer HTTP ≥ 400 virava "caminho mudou") —, quatro delas em texto que o livro
imprime (caps. 2, 4, 10, 13, 14, D e F).

**Decisão (do fundador, 14/09: "Vamos primeiro resolver as issues. e depois fazemos as verificações e publicação";
"segue recomendação").** Kit v0.5.7 com as cinco → bump → revisão → verificação e publicação do snapshot, uma vez só; o
harness é privado até o lançamento (AD-024), então o snapshot atrasado não afeta leitor. D-13 = mapa transversal no pedido
(funciona em qualquer instalação; o teste confere o que os arquivos prometem, não o modelo). D-29 = marcar o contrato .NET
como "política, sem gate" (o livro já dizia; implementar seria feature nova).

**Consequências (14/09).** Kit `kit--v0.5.7` (`34f9aff`, CI verde no push e na tag; cinco issues fechadas com comentário;
`tools/check-agentes.py` com seis mutantes, os arquivos da v0.5.6 dão 12 erros; `test-tlc-version` 18 casos, a v0.5.6
reprova 3; `dotnet format --verify-no-changes` no gate e no CI, com um `.cs` desindentado como mutante; `test-hooks`
passou a comparar todas as cópias — só duas eram comparadas e três cópias do `orders-sample` estavam antigas, L-054;
ERRATA). A revisão independente do bump deu PASS WITH FIXES e achou a linha "Gate" da tabela .NET contradizendo a linha
seguinte — o conserto do #28 tinha parado na linha que a issue citava (L-055) —, e o kit ganhou a **`kit--v0.5.8`**
(`42d33c2`, CI verde). A reverificação deu PASS WITH FIXES (quatro correções aplicadas em `5fcf15a`); o gotcha do gate no
`AGENTS.md` do exemplo, que o livro não imprime, virou kit #31. Livro em `kit--v0.5.8`: `make all validate` 0, EPUBCheck
limpo, `check-forma` 0, **316 pp**, capítulos tocados no teto. Rodadas em 002, 004, 010, 013, 014, 093 e 095. Uma
conferência minha sobre o cap. 10 deu resultado falso por um modificador do zsh (`$t:a`), e só a repetição com `${t}`
mostrou que o revisor estava certo (L-056).

**Adendo (16/09).** A varredura pelo conceito que a L-055 pede mostrou que o kit #31 era maior do que a linha citada:
o perfil `templates/profiles/dotnet.md` (o que o leitor cola no `AGENTS.md` dele), o gotcha do exemplo e a coluna de gate
do README ainda escreviam o gate .NET sem a conferência de formatação — em contradição com o que o F.6 passou a mandar.
Kit **`kit--v0.5.9`** (`b7ad904`, CI verde no push e na tag; `gate_formata()` confere toda linha `dotnet build … dotnet
test` nos quatro arquivos que definem o gate, e os da v0.5.8 reprovam em três; #31 fechada, nenhuma issue aberta). Os
registros de execução em `.specs/` do exemplo ficam como atas de 29/08. Livro em `kit--v0.5.9` (`032747b`, capturas
`380e697`): bump só de carimbo — o diff das regiões injetadas entre as duas tags mostra apenas os carimbos —, sem revisão
nova do texto; `make all validate` 0, `check-forma` 0, 316 pp. Snapshot público republicado nesta rodada.

**Data.** 2026-09-14. **Status.** active.

### AD-053 — Caixas Honestidade lidas como leitor: 24 → 14, uma casa por confissão, refrão só no cap. 1, honestidade antes do "você consegue" (16/09/2026)

**Contexto.** O fundador pediu uma leitura das 24 caixas `.honesto` com olhos de leitor — fluidez e reprodutibilidade —,
porque "às vezes não vale a pena ter ela por não estar agregando ao aprendizado". O parecer
(`.specs/plans/2026-09-16-revisao-caixas-honestidade.md`) leu cada caixa com dez linhas antes e oito depois, mediu
posição e repetições por `grep`: 14 pagam a página; 10 repetem a prosa logo acima (cap. 9, três vezes na mesma caixa),
repetem outra caixa (política gerenciada em 02/04/A; `oasdiff` em 06/14/E; *mutation testing* em 07/09; "a pesquisa não
mede o cerco" em 01/16) ou levam bastidor que o critério de 31/08 já exclui (datas de releitura, plano gratuito da
plataforma, "entra no próximo bump", política de aprovação de números, sanitizador de um repositório). O refrão "quando
tivermos, o número entra aqui" aparecia oito vezes em seis capítulos. Onze critérios de spec exigiam a caixa sem esse
crivo. O que mais vale para reprodutibilidade está em cinco caixas (06, 07, 11, 12, 13): "o laboratório não emite
traces", "nunca sofreu a dependência de ordem", "o laboratório não roda o diff de contrato" (o parecer dizia "nenhum teste confere o evento contra o AsyncAPI", e a
rodada mostrou que isso era falso — ver Consequências), "`divergente` não separa velho de
adaptado".

**Decisão (do fundador, 16/09: "gere o plano para aplicar tudo o que foi recomendado").** (1) A caixa fica entre a
evidência que qualifica e o "Você consegue"; o guia troca a ordem dos dois últimos movimentos, e o capítulo fecha em
ação. (2) Uma casa por confissão: política gerenciada no cap. 4, diff de contrato no CI no cap. 6, *mutation testing* no
cap. 7, "a pesquisa não mede o cerco" no cap. 1; os outros remetem em meia frase ou nada. (3) O refrão só no cap. 1.
(4) A caixa boa diz o que o leitor não vai ver rodando (laboratório × serviço real) ou o que a evidência não prova e o
que provaria; o que nós ainda não fizemos é bastidor, mesmo verdadeiro. (5) O D vira parágrafo "Antes de instalar" — o
filtro `boxes.lua` rotula qualquer `.honesto`, então trocar o rótulo é sair da caixa. Regra em três lugares, mudados
juntos: guia (estrutura e critério), `AGENTS.md` › Never, `book-reviewer` gate B. Cinco critérios reescritos **antes**
do texto: FUND-06, VIVE-05, VERF-06, PLUG-08, FECHO-08.

**Consequências (16/09).** Lote 0 (regra antes do texto): guia, `AGENTS.md`, `book-reviewer`, cinco specs em
`Specified`, parecer corrigido ao planejar — a caixa do cap. 05 não está colada ao caso 22 (há um parágrafo entre
eles) e o cap. 09 §6 já cita `[Jia e Harman, 2011]` em prosa, então cortar a caixa não perde ficha. Linha de base:
**316 pp** no PDF de 16/09 — `00275d6`. Lote 1 (`d651995`): caps. 01, 02, 09 e 16, quatro caixas viram prosa ou saem.
Lote 2 (`5307946`): doze caixas enxugadas, seis movidas para antes do "Você consegue". Lote 3 (`a0cee72`): apêndices A,
B, D, E e F; F ganha "F.7 O que medimos" (14 testes, 0 falhas, SDK 10.0.103, `bash tools/test-dotnet.sh` 8 ok — medido
na tag). Lote 4 (o commit que registra esta AD): quatro `leitor-teste` (16 arquivos, pergunta de leitura corrida) e
cinco `book-reviewer` (21 arquivos) em contexto limpo, mais reverificação independente — notas em cada `validation.md`
e `leitor-teste.md`. **Cap. 06 reprovado na rodada 1**: "nenhum teste confere o evento emitido contra o AsyncAPI" era
falso desde a `kit--v0.5.2` (`cliente-atualizado.asyncapi.unit.test.ts`, três testes; o cap. 07 os conta); a caixa
antiga já carregava o erro, o parecer o listou como aviso a preservar e a reescrita o manteve → corrigido, **L-058**
(aviso de reprodutibilidade se prova rodando no kit fixado, nunca copiando a caixa anterior). Outros achados
corrigidos: caixa movida para o fim de outra seção precisa de oração de ligação que nomeie o que qualifica (04, 06,
07, 08, 13 — o leitor-teste tropeçou em todas sem ela); cap. 02 — é a política gerenciada, não a casa ORG inteira, que
está descrita sem exercício (o cap. 01 mostra ORG em uso no cliente A); cap. 04 — a proteção de branch tem o caso do
cap. 01, não "pela documentação"; cap. 10 — o recap cortado carregava a única ressalva sobre `[Cihan et al., 2025]`
(preprint, código sintético), agora na prosa que cita o número, e o placar × "rodada 1" do fecho explicado; cap. 05:74
alinhado à tag (definição única de `inferred` na skill); remissões órfãs ao cap. 14 (06, C, G) apontadas para o cap.
6; "Antes de instalar" passa a abrir a D.1; F.7 com comandos da raiz. **Cap. 03**: a caixa deixou de afirmar ausência
de medição — existem duas avaliações de 2026 sobre `AGENTS.md` que discordam entre si (Gloaguen et al., arXiv
2602.11988: sem ganho de sucesso, +20 % de custo; Lulla et al., arXiv 2601.20404: −28,6 % de tempo, −16,6 % de tokens
em 124 PRs); incorporá-las é rodada de evidência própria (`evidence-checker`, fichas, apêndice H, linha `AGENTS.md`
da tabela do Fecho) — **pendente no Handoff**. Reverificação: 16 PASS, 5 PASS WITH FIXES aplicados (00, 03, 04, 10,
B). `make check` 0, `check-apendice` 0, `check-forma` 0. **316 → 311 pp** (04: 18→17; 09, 12, 13: −1 cada; D: 6→5;
03 segue em 18). 24 → 14 caixas; refrão só no cap. 01. Exceção registrada: a caixa do cap. 01 §3.3 fica no meio da
§3, colada à pesquisa que qualifica — é a âncora do livro. **L-057** (critério da caixa) e **L-058** registradas.
Commits em `origin/main` (`1a89362`; `97e6f7f` regenera o wrapper Codex do `book-reviewer`, que o `harness-check` do
snapshot acusou); snapshot público **`a3bbef2`** publicado no mesmo dia, por decisão do fundador ("se foi modificado
vai ao snapshot sim").

**Data.** 2026-09-16. **Status.** active.

### AD-054 — As duas medições de 2026 sobre `AGENTS.md` entram no cap. 03 e na tabela do Fecho (16/09/2026)

**Contexto.** A AD-053 deixou a caixa Honestidade do cap. 03 dizendo "este capítulo não traz medição — nossa ou
publicada", ainda uma afirmação de ausência, e a rodada de revisão lembrou dois estudos de 2026 que medem exatamente
o artefato do capítulo, com resultados opostos: Gloaguen et al. (arXiv 2602.11988v2, oral no ICLR 2026 Workshop
MemAgents; benchmark CTXbench + SWE-bench Lite: "does not generally improve task success rates, while increasing
inference cost by over 20% on average"; "context files instructions are well followed, leading to more thorough
testing and exploration") e Lulla et al. (arXiv 2601.20404v2, short paper no JAWs @ ICSE 2026; 124 PRs de 10
repositórios, um agente: −28,64 % de tempo mediano, −16,58 % de tokens de saída, "comparable task completion
behavior", corretude fora do escopo). Um livro cuja marca é disciplina de evidência não pode ignorar, no capítulo do
`AGENTS.md`, as duas medições publicadas sobre ele. Plano em `.specs/plans/2026-09-16-evidencia-agents-md/plano.md`;
conferência na fonte em `…/evidence-checker.md` (agente com web; frases literais por busca exata no HTML e no PDF;
v2 dos dois; "nada posterior encontrado" em 2026-09-16; dois terceiros estudos anotados sem ficha).

**Decisão (do fundador, 16/09: "qual sua recomendação?" → "faça o plano para seguir as recomendações e resolução
desses pontos").** Fazer a rodada agora, antes da Onda 6; imprimir os percentuais com as ressalvas, como o cap. 01
faz com o DORA; refletir a medição na tabela do Fecho — que **não tinha linha do `AGENTS.md`**: a spec fixava dez
linhas e 1 direta; D-16-3 = 11ª linha "Contexto canônico (3)", *direta*, exceção de chave nova restrita a ela,
contagem 2 diretas / 6 indiretas / 2 analogias / 1 hipótese; plano B (sem a linha) só se o PDF passasse de 3 pp
depois de compactar.

**Consequências (16/09).** Specs antes do texto: AGMD-06 reescrito; 016 com emenda de 16/09 (AC 2, 3, 4, 8, Assumption,
Out of Scope); FON-07 em 75/67. Fichas `[Gloaguen et al., 2026]` e `[Lulla et al., 2026]` (classe C, confiança alta,
`acesso 2026-09-16`, v2 e venue na Citação, workshop/short paper e o que não medem no "O que NÃO diz"); a
conferência corrigiu quatro erros do meu resumo inicial — Gloaguen é v2 e oral em workshop do ICLR, não preprint sem
revisão; a frase dos traces é outra; o custo é "mais de 20 %" na média (20 %/23 % por benchmark); Lulla usou um
agente só e a economia é de tokens **de saída** (entrada e total sobem de leve). H em **75** citadas (67 altas, 8
médias, 0 baixas; 5 de apoio), data de fecho 16/09; `docs/sumario.md` idem. Texto: caixa do cap. 03 com as duas
medições, o que nenhuma mede, em que concordam e o experimento do leitor (duas citações na §7); Fecho com a 11ª
linha e a prosa "Duas linhas são diretas"; cap. 01 §3.3 "as mais próximas são … e as duas medições do arquivo de
contexto". A 11ª linha empurrou o Fecho para 4 pp (só a frase final na quarta); compactar a célula e as duas
frases devolveu as **3 pp** — plano B não foi preciso. Cap. 03 segue em 18; **311 pp**. `make check` 0 (o
`bibliografia.py` confere 75/67 contra o H), `check-forma` 0.
Rodadas (16/09): `leitor-teste` em 03 e 16; `book-reviewer` em 03+16 (refez a conferência na fonte: os nove
números e frases do cap. 03 batem; venues e v2 confirmados) e em 01+H (contagens recontadas fora do script:
80 fichas, 75 citadas, 67/8/0, 5 de apoio) — 01 e H PASS; 03 e 16 PASS WITH FIXES com **dois achados altos**:
"as duas concordam no mecanismo" não se sustenta em Lulla (lá o mecanismo é "we speculate"), e "duas medições de
2026" afirmava um censo que a busca não fez — o revisor achou arXiv 2605.10039 (adesão a arquivos de configuração),
2606.20512 (arquivo de contexto ajustado **melhora** a resolução, 33,0 % × 25,5 %) e **2607.27250** (28/07/2026,
"Do Context Files Help Coding Agents?", que explica a oposição pela faixa de dificuldade das tarefas de cada agente).
Correções: a caixa deixou de dizer "duas" e "concordam" — "as medições de 2026 … discordam entre si", "medem coisas
diferentes, por isso convivem; só o primeiro mediu o mecanismo"; "nem uma nem outra mede o arquivo que este capítulo
pede: curto, só com o que o agente não adivinha"; ">20 %" restrito ao arquivo gerado por modelo; "e mais de uma
tarefa" de volta, com o que anotar (resultado, tempo, custo reportado); no Fecho, "medido em benchmark e em pull
requests reais" no lugar de "resultados opostos", que fazia o leitor duvidar de *direta*; ficha de Gloaguen com a
significância LLM×Dev (p = 0,038) e o venue conferido só na página do SRI Lab; `guia-do-leitor` em onze linhas;
cap. 01 "Quase toda essa pesquisa". **L-059**: conclusão negativa exige busca declarada pelo tema, com data e escopo
na ficha — a busca de 07/09 não achou dois artigos de jan/fev 2026, e a de 16/09, por autor, não achou o de julho.
**Pendência opcional** (antes da 2ª edição, não da Onda 6): segunda rodada de evidência do cap. 03 com 2607.27250,
que explica a oposição, e 2606.20512, que mostra o arquivo ajustado melhorando o acerto — hoje só o AGMD-06 os nomeia.

**Data.** 2026-09-16. **Status.** active.

### AD-055 — Revisão de voz: as marcas de texto de máquina ganham nome, gate com catraca e piloto (19/09/2026)

**Contexto.** O fundador pediu: "Existem algumas práticas comuns para se detectar textos 100% produzidos por IA. E
este livro foi feito assim. Revise e veja como melhorar." Medi a prosa dos capítulos 00–16 (43 727 palavras, caixas
`.caso-real` fora) e li a abertura e o cap. 10 de ponta a ponta. O livro passa limpo na lista proibida e no
vocabulário clássico de IA; a marca está na sintaxe e no molde: 888 travessões, 20,3 por mil palavras, em 675 das
2 070 frases (33 %) e 495 das 698 unidades de prosa (71 %); antítese corretiva ("não é X, é Y") de 1,6 a 8,3 por mil,
o pior no cap. 10; anúncio numerado ("três propriedades…") até 5,4 por mil; "A cena é composta" no parágrafo de
abertura de 8 capítulos (01–06, 08, 10); `—`+`:`+`;` somados de 41,0 a 60,0 por mil. A AD-042 já tinha visto os ~20
travessões por mil e concluído que "não diferenciam" — comparou capítulo com apêndice, mesmo autor. Nenhum gate
nomeava o fenômeno: o gate D do revisor era tom + sanitização, e toda régua quantitativa de prosa valia só para
`book/9*.md`. Parecer em `.specs/plans/2026-09-19-revisao-voz-marcas-de-maquina.md`.

**Decisão (do fundador, 19/09, por pergunta direta; três respostas, todas a opção recomendada).** (D1) **Autoria
híbrida com entrevista**: agentes limpam a sintaxe no livro todo; a vitrine (00, 01, 16, 80) recebe material de uma
entrevista curta de voz, no molde da `entrevista-bio` — roteiro em `docs/autorizacoes/entrevista-voz.md`, doze
perguntas, respostas pendentes. (D2) **Piloto 00 + 10, depois lotes por Parte**, com a leitura e o "siga" dele antes
do rollout. (D3) **Catraca por capítulo**: `tools/check-voz.py` entra no `make check`, mas só barra quem está em
`docs/voz-revisados.txt` (vazio hoje); o resto aparece em `make voz`. O objetivo declarado não é enganar detector
automático: é o leitor humano não tropeçar no tique e o livro soar como o fundador.

**Lote 0 — regra antes do texto (19/09; zero arquivos de `book/`).** `tools/prosa.py` (a extração de prosa sai de
`check-apendice.py` sem mudar comportamento: `--report book/*.md` e o gate dos apêndices idênticos antes e depois);
`tools/check-voz.py` com nove regras — travessão por mil, um par por frase, soma `—`+`:`+`;` (anti-migração),
antítese corretiva, anúncio numerado, fechos curtos, frase acima de 40 palavras, **piso** de desvio-padrão do tamanho
de frase (a AD-044 é o registro de um gate que só media excesso e produziu aforismo) e moldes entre capítulos —,
modos `--report`, `--achados`, `--invariantes <ref>` (citações, números, diretivas, caixas e figuras iguais; é a
L-040 em script) e `--selftest` com seis mutantes no `make harness-check`; nos apêndices valem só as regras 1, 2, 4
e 9. Guia de estilo › Marcas de texto de máquina (cada marca, a reescrita que resolve e a que só disfarça; a cena
composta passa a ser declarada uma vez, no "como ler" da abertura); gate D do `book-reviewer` lê o `--achados`,
procura tique trocado por tique e confere na fonte toda oração nova do diff; wrapper Codex regenerado; `AGENTS.md`
(comando, matriz de testes, gotcha); specs 000 (**ABRE-10**) e 010 (**REV-09**) emendadas antes do texto.

**O que o levantamento achou e muda o piloto.** As três frases de cadência "X. Y, não." da abertura são material
aprovado pelo fundador em 30/08 — duas redigidas por ele na sessão 3, a terceira síntese de um editor externo (GPT)
que ele adotou (`entrevista-bio.md:340-358, 448-462, 505-528`). Agente não as toca: quantas ficam é a pergunta V4 da
entrevista. A declaração de autoria por agentes só existe numa célula de tabela do apêndice H
(`book/97-fontes.md:109`); a recomendação de declarar na abertura é a pergunta V5. As 65 caixas `.caso-real`
(8 744 palavras) ficam fora da medida e da reescrita — evidência não se reescreve por voz; decisão adiada para
depois do piloto. Os tetos do script são **alvos iniciais**, recalibrados no piloto aprovado, não em corpus alheio.

**Ordem no roteiro.** Antes da Onda 6/M6b (texto congelado) e do copidesque humano do M6.

**Lote 1, cap. 10 (19/09).** Reescrito só na prosa: travessões 18,3 → 2,6 por mil; `—`+`:`+`;` 45,6 → 16,7;
antítese 8,3 → 0; anúncio numerado 3,5 → 0; frases acima de 40 palavras 7,0 % → 0,7 %; 11,8 → 11,6 pp;
`--invariantes HEAD` em 0 diferença nas três passadas. `leitor-teste` (primeira leitura da feature 010 — dívida da spec
paga): leitura corrida 4/5; pegou dois aforismos **criados pela reescrita**. `book-reviewer`: PASS WITH FIXES (dez
achados) → **PASS** na reverificação. O achado alto virou regra: o travessão tinha voltado como vírgula + "e" (34 %
das frases) — regra 9 do `check-voz.py`, teto de 25 %, com mutante. O piso de variação passou de absoluto (dp ≥ 10) a
relativo (dp ÷ média ≥ 0,50), conferido pelo revisor com quatro medidas (r = 0,78 entre média e desvio; o apêndice
reprovado na AD-044 mede 0,40). Um defeito de conteúdo **anterior** apareceu por causa da passada e saiu: "o modo que
pula a confirmação ignora a lista de permissões" contradizia o cap. 4. REV-09 Verified. **L-060**: tirar uma marca
produz a marca vizinha. O cap. 10 **não** entra em `docs/voz-revisados.txt` antes do "siga" do fundador.

**Leitura do fundador no piloto (19/09).** "Cap 10, achei sem fluidez o texto", citando o bloco "Perfil" do painel do
`code-reviewer.md`, "sem boa organização e explicação que o leitor entenda". Era o arquivo do agente injetado inteiro,
com termos que o livro não explica em lugar nenhum. A §3 passou a três trechos, cada um seguido da prosa que o
explica; o "Perfil" saiu, com uma frase dizendo que existe; duas glosas; figura no fim da seção. Revisor: PASS WITH
FIXES, aplicados. **Vira regra** — "painel se lê, não se despeja" — no guia › Documentos injetados e no gate B. São 80
painéis de documento nos caps. 00–16, 17 com mais de 180 palavras: o rollout passa a ler painel a painel. O piso de
variação foi a 0,45, ancorado no apêndice E reprovado (0,40) e aceito (0,46) na AD-044; o parecer registra por
extenso que a régua mudou na passada em que o capítulo caiu abaixo dela.

**Segunda leitura do fundador (19/09): "o capítulo 10 parece não ter passado pela revisão de detecção de textos
feito por IA".** Tinha razão, com o gate em zero erro, `leitor-teste` 4/5 e PASS do revisor. Um detector em contexto
limpo achou 104 sinais (49 altos), nota 4 de 5: as marcas tinham saído e os moldes ficado — dois-pontos de
revelação (que nos capítulos de `main` está em 24 % a 45 % das frases e o diagnóstico inicial não isolou),
máximas, paralelismo, rótulo em negrito, roteiro anunciado, recapitulação. Três passadas e três auditorias: nota
4 → 3 → 2, altos 49 → 6 → 0. O método que rendeu foi **cortar o veredito em vez de pendurá-lo** e dizer cada ideia uma
vez; na terceira o detector avisou que a reescrita oscilava e que mais sintaxe piora. Revisor de fatos: um bloqueante
de forma criado por mim (checklist de saída colapsado, invisível aos gates) e duas frases além da fonte, corrigidos.
Harness: `check-voz.py` com catorze regras e doze mutantes (dois-pontos de revelação, revelação em aposto, rótulo em
negrito, pares curtos; teto de frase longa 3 % → 8 %; piso de variação com erro em 0,40 e aviso até 0,45 — terceira
mudança da régua, registrada no parecer), sub-agente **`detector-de-voz`** no processo, guia e `AGENTS.md`. **L-061**.
O que sobra no cap. 10 — texto sem dono — só o fundador fornece: V13–V16 da entrevista de voz.

**Cap. 00 com a entrevista de voz (19/09).** O fundador respondeu dez perguntas no mesmo dia (V1, V1b, V2–V7, V13,
V16; verbatim em `docs/autorizacoes/entrevista-voz.md`). A abertura foi reescrita com a fala dele: os repositórios
**foram** entregues à IA antes do cerco ("Decidi não fazer isso" estava errada e saiu), o desânimo, o erro de
memória entre duas bibliotecas que originou o passo determinístico, o inventário, "hook não existia na época"; V4
(ficam punchline e fecho) e V5 (a abertura declara a autoria por agentes — ABRE-11). Detector 4 → 3; leitor 4/5;
revisor PASS WITH FIXES duas vezes, pegando sete endurecimentos além da fala, uma ordem de fatos sem fonte e duas
frases aprovadas que o corte tinha tirado do livro — devolvidos. `--invariantes main` 0 diferença; 6,6 pp. V13 e
V16 entraram no cap. 10. Regra nova de operação: arquivo citado por linha só recebe acréscimo no fim (uma nota no
meio de `entrevista-bio.md` quebrou doze ponteiros; o revisor pegou). ABRE-10 e ABRE-11 Verified.

**Fechamento do piloto (20/09).** O fundador aprovou os dois capítulos e decidiu fechar o piloto antes do rollout
(D7). Respondeu **seis perguntas** (P1–P6) e mais cinco decisões (D4–D8): a conversa do Fibonacci com os dois
exemplos dele e o desfecho; a inversão levada a CTOs de clientes, com os cinco buracos de processo e
"automatizaríamos o caos"; o erro mais caro do livro **com o preço** (repassar o livro inteiro, gastar a sessão da
semana); a resistência dos engenheiros com a boca torta de quem fumou cachimbo e a volta deles; a regra que faltava
ao revisor (marcas de texto de máquina, entrou com painéis e listas, e só se soube por leitura humana); e a causa e
o preço do stack errado (variável de ambiente sem gate nem teste no CI; alarmes sumidos por um ou dois dias). Notas
do detector no piloto: ambos em 2 antes deste material. Sanitização: nome de cliente redigido **na transcrição** a
pedido dele; produto de observabilidade fora do livro; três fichas novas no inventário. **L-060 a L-065.**

**Terceira leitura do fundador (21/09): a §3 do cap. 10 outra vez.** "Ainda estou achando bastante confusa para um
leitor que está visualizando agora esse capítulo… não está formatado, não está explicando direito cada trecho do
código em si… está misturado com a prosa." A regra de 19/09 curou o despejo e não curou a **fronteira**: o painel de
"quem é o revisor" trazia dois registros num recorte só (bloco `yaml` do front matter e, em seguida, a prosa do
arquivo na fonte do corpo), dentro de uma caixa que no impresso é igual à `.caso-real` e à `.analogia`; a prosa
seguinte repetia o painel; as chamadas anunciavam a existência do trecho, não o que ele era. Não desfaz a decisão de
07/09 (nenhum documento Markdown inteiro sai cru): o front matter já saía como código, e agora sai **sozinho**. A §3
passou a abrir pelo conceito do arquivo (26 linhas, cabeçalho, instrução, lista), virou quatro painéis com chamada
que diz o que é cada trecho e prosa que não o repete, e ganhou ponteiro para o apêndice D; a §4 ganhou apresentação
do painel. `.documento` ganhou filete grosso à esquerda nos três alvos. `make check` exit 0, catraca do cap. 10
mantida, `--invariantes HEAD` com 9 diferenças, todas de diretiva e pretendidas. Regra no guia (› Documentos
injetados) e no gate B do revisor. **Fica para os lotes**: três painéis ainda misturam registros, medidos por script
em `build/md/` — cap. 04 (rule `legacy.md`), cap. 06 (ADR 0003) e apêndice B (`91-modelos.md`, template de ADR).
**L-069.**

**As duas leituras da §3 nova (21/09).** `leitor-teste`: "agora eu sempre sei se é o arquivo do kit ou o livro
falando", leveza 4/5, quatro achados menores aplicados (glosa de `model:`, *merge-base* antes do painel, a ressalva
sobre `Bash` dita duas vezes por mim, e o ponteiro que mandava ao apêndice D, que não tem o arquivo). `detector`
rodada 8: a §3 **piorou** de 2 para 3 pelo andaime que eu tinha posto — parágrafo sobre o leiaute, quatro chamadas
de uma linha em intervalos regulares, "São quatro campos." colidindo com outra seção e um passeio pelo arquivo com
erro de fato. Cinco cortes aplicados. Rodada 9: 3 no piso, 6A/31M (eram 7A/34M), melhor que a 8 em quatro medidas.
O achado de método: **a correção trocou um molde visível por um molde audível**, e a moldura antes do aforismo do
coautor apareceu na sexta roupa em nove rodadas, somando `, que é` e dois-pontos. Os quatro cortes de uma linha da
rodada 9 foram feitos. A frase que o detector queria fora do cap. 10 e que o leitor-teste apontava como o conserto
da queixa migrou para o "como ler" da abertura, onde a convenção se declara uma vez. **L-071.**

**A epígrafe aberta quatro vezes (21/09).** Conferir a forma impressa da §3 nova revelou o PDF com **578 páginas**
(eram ~306), o corpo todo em itálico, numa coluna de 2,8 polegadas. `book/00-o-codigo-ficou-barato.md` tinha quatro
`::: {.epigrafe}` e um `:::`, herdados do reenrolamento de parágrafo em `da1871b` e `43815d0`: o pandoc abriu a div e
nunca a fechou, e o itálico com `margin-left: 0.9in` da classe valeu do primeiro capítulo ao último. `check-cercas`
media só cerca colada no texto; `check-forma` acusou 26 páginas ralas sem dizer a causa; `make pdf` não tinha rodado
depois daquelas duas edições. Epígrafe restaurada e `check-cercas` passa a contar cercas por pilha (abertura sem
fechamento e fechamento sem abertura reprovam, com mutante conferido). Depois: **315 páginas** e `check-forma` em
**0 erros**. **L-070.**

**Conferência contra lista de fora (27/09).** A pedido do fundador, li as dicas de IA do second brain: a nota
`dicas-de-ia/no-ai-slop` (26/09) aponta a skill **no-ai-slop**, de Peter Yang, MIT. Li o `SKILL.md` e o `eval.md`
no repositório — dezoito famílias contra as oito da nota. Régua feita medindo o próprio livro só acha o que o livro
já faz; esta era a conferência que faltava. Resultado: sete famílias já medidas pelo `check-voz.py`, uma coberta
por gate mais duro (atribuição vaga, que a política de evidência barra), **seis medindo zero** no livro e agora em
catraca na lista proibida (41 expressões pt-BR, todas conferidas em zero antes de entrar), **duas que nenhum gate
media** e viraram regra — negrito decorativo no meio da frase (piloto em 0,4 e 0,0/mil; cap. 12 em 9,2) e
metadiscurso interpretativo ("repare no que", "vale notar", "em outras palavras") —, e duas que ficam com o
`detector-de-voz`, que ganhou as famílias 17 e 18 (gerúndio que finge explicar, revezamento de sinônimos). Catorze
mutantes no `--selftest`, todos pegos; catraca do piloto mantida. A regra dela sobre o fecho aforístico
("delete it, don't rewrite it into a better metaphor, do not preserve the rhythm") é a **L-071** escrita por outra
pessoa em outro idioma, seis dias antes de eu ler o arquivo. **L-072.**

**Paperclip: o `Unauthorized` era o cabeçalho (27/09).** As sessões de 19 e 20/09 registraram "API local respondeu
`Unauthorized`", e eu repeti isso em 27/09 sem reconferir, até o fundador perguntar por quê. A API quer
`Authorization: Bearer <chave>`; com `X-API-Key` ela responde 403 ("Board access required"). As rotas são
`/api/companies/{id}/issues` (o `/api/issues` sem o id diz isso na mensagem de erro). Registrada a continuação em
**WHI-105**; a AD-055 já estava em **WHI-97** desde 21/09, e eu a dera como ausente sem procurar. **WHI-63 não foi
tocada**: a listagem corta a descrição em 1 200 caracteres, não há rota de item nem de comentário com esta chave, e
reescrever o campo às cegas apagaria o que não dá para ler. **L-073.**

**Leitura de um leitor de ponta a ponta (01/10).** O fundador trouxe a review de um leitor que leu o livro inteiro —
a primeira leitura externa completa desde a Fase 2, e a primeira de alguém sem papel no processo. Cinco observações,
**todas conferidas no arquivo** antes da resposta. (1) **Navegação**: nenhum dos 17 títulos tinha número, contra 203
remissões "capítulo N" na prosa; os capítulos 1–16 passam a levar o número no H1, com travessão (decisão do fundador;
a abertura fica sem número e a única remissão a "capítulo 0" virou "a abertura"). (2) **Glossário**: não havia um
ponteiro sequer para o apêndice G nos caps. 00–16, e o `check-glossario` corria numa direção só — `mutation score`
está no cap. 09 sem verbete, e a varredura dos itálicos achou 27 jargões assim; o gate ganhou a volta como aviso
(`--sem-verbete`) e a abertura ganhou o ponteiro. (3) **"Você consegue"**: existe nos 17, mas em dois estava escondido
em título composto; caps. 05 e 09 ganharam seção própria. (4) **7 fases**: moravam no cap. 15, o penúltimo; o cap. 01
ganhou o mapa de uma linha por fase antes do "Você consegue", com o tratamento ficando onde está (decisão do
fundador). (5) **Prática cedo** — o laboratório só aparece no cap. 07 — fica **em aberto**: é a que mexe na espinha
do livro. **L-076.**

**Data.** 2026-09-19. **Status.** active — lote 0 e cap. 10 aplicados no branch `revisao-voz-ad-055`; cap. 00 aguarda a
entrevista (V1–V5); o rollout aguarda a leitura do piloto (V11–V12).

### AD-056 — E-book com menos código: painel longo vira link para o GitHub, só no EPUB (12/11/2026)

**Contexto.** O fundador propôs uma leitura mais leve no e-book, "com a teoria e menos código", trocando o código por
um link para `whitebeard.dev/book`. Medi: 146 painéis, 99 documentos renderizados e 47 de código, mais 23 de
terminal. Recomendação do editor, aceita: o documento é o assunto do livro e fica; o código e a saída longos viram
link; o impresso não muda. **Decisões do fundador (12/11):** "Só o e-book, redirecionamento para o GitHub."

**Decisão.** `tools/inject.py` marca cada painel de código e de terminal com `linhas` e, se a fonte é pública,
`link` (kit na tag fixada com âncora `#La-Lb`; harness em `main`; `.md` com `?plain=1`). `tools/filters/ebook-codigo.lua`,
só no alvo `epub`, troca painel com mais de 8 linhas e com link pelo título e uma frase com o link "Abrir em
whitebeard.dev/book". Serviço real (`des:`, `des-*.txt`) fica no e-book; `| ebook: inline` segura um painel. Gate
`tools/check-ebook-links.py` no `make check` (link do harness só para arquivo da branch `publico`; mutante
reprova). Regras do nginx em `docs/ebook-links.md` (`/book` dava 404 em 12/11). Build de 12/11: 43 painéis viram
link, 12 ficam por curtos, 15 por serem do serviço real; epubcheck 0/0/0.

**Limites.** Os 21 links do harness dão 404 até o lançamento (repositório privado, AD-024); os do kit já funcionam.
A prosa não foi tocada: frase que remete "ao painel abaixo" passa a remeter ao cartão com o título e o link — a
conferir capítulo a capítulo nos lotes de voz. O redirecionamento depende do fundador aplicar as regras no servidor.

## Handoff

- **Feature**: o **corpo e os apêndices do livro estão escritos e revisados**. 264 pp no impresso (06/09, sem a caixa do H), epubcheck 0/0/0,
  dez checadores em zero, `check-forma` só com avisos (M6b).
- **Phase / Task**: M5 concluído. Falta só o registro externo do marco (vault, Paperclip) e o snapshot público.
- **Completed**: caps. 00–15 e 80; apêndices **A** (árvore, 6,1 pp est., rodada 9), **B** (modelos, 5,9 pp est., rodada 8),
  **C** (checklists, 9,0 pp est., rodada 13), **D** (plugin, 3,8 pp est., rodada 10 — AD-042, 12/09), **E** (perfil Node/TS, 8,9 pp, rodada 3), **F** (perfil .NET,
  5,9 pp, rodada 6), **G** (glossário, 8,1 pp, 47 verbetes, rodada 11 em 092) e **H** (fontes, 7,2 pp, rodada 6). Cap. 12 rodada 4 (05/09). Cap. 04
  reconfirmado (rodada 5) depois da regressão da demonstração; cap. 12 rodada 3 pela linha a mais do painel.
- **Apêndices com voz de referência (12/09, AD-042)** ✅: guia › Apêndice, gate `check-apendice.py`, o momento de
  instalar no cap. 13 §3, o endereço do harness no cap. 0 §7, D reescrito como referência, cortes em A–C; sete
  arquivos revisados (leitor-teste + revisor + reverificação PASS); 306 pp; plano em
  `.specs/plans/2026-09-12-apendices-voz-de-referencia.md`. Snapshot `6ced25d` publicado em 12/09 (`publico/main`, com `ref` e `sha`). **Fica**: E–H na Onda 1.
- **Reprodutibilidade (05/09, AD-022)** ✅: caps. 04 e 13 com ponte e remissões; captura do `settings.json` inteira;
  `check-capturas` cobre a forma inline (14/23 blocos); `overflow-wrap` no `pre`; caps. 04 (rodada 6) e 13 (rodada 5)
  com reverificação PASS; leitor-teste do cap. 04 em 4/5. Dívida: o filtro de linhas dos nove blocos do laboratório. Push em `origin/main`
  (`e1a5de1..bde9c09`) e snapshot público `94216b0` (8 na linha, todas as verificações em zero) em `publico/main`, 05/09.
- **Harness público, texto privado (05/09, AD-023)** ✅ decisão do fundador; snapshot reescrito e verificado; README e
  NOTICE atualizados. Antes de abrir o repositório: reiniciar a linha `publico` (os snapshots anteriores levam o texto),
  identidade de e-mail e licença do harness.
- **Harness para o leitor (05/09, AD-024)** ✅: README e guia do leitor; D.1 com os comandos reais; `settings.json` e
  capturas apontando `cercando-a-ia-harness`; `.specs/` sem os registros que citam a prosa; LICENSE MIT; errata e
  issues; `harness-check`; hook que avisa sem blocklist; snapshot verificado na situação do leitor. Nomes trocados no GitHub
  (`cercando-a-ia-livro` privado; `cercando-a-ia-publico-arquivado` privado, com o texto no histórico — apagar é do
  fundador; `cercando-a-ia-harness` privado até o lançamento). **Linha `publico` reiniciada**: um só commit,
  `9505163`, 128 arquivos, identidade noreply, todas as verificações em zero, em `cercando-a-ia-harness/main`.
  Verificação de ponta a ponta num clone: 27 `spec.md` e nada mais em `.specs/features`, 0 caminhos de máquina,
  `make harness-check` 0 com o AVISO da blocklist, `make check` para com a frase, a demonstração do README bloqueia,
  o apêndice A reproduz os doze arquivos. Rodadas: A 8, D 8 (+ 2 releituras, 4/5), H 5, 12 4, E 3, G em 092 —
  todas PASS na reverificação; leitura sem o livro do README e do guia: entendi 5/5, reproduzi 4/5.
  **No lançamento**: `gh repo edit whitebeardit/cercando-a-ia-harness --visibility public` (decisão do fundador no
  dia), depois a proteção do `main` (o plano gratuito só a permite em repositório público) e a instalação testada
  de um perfil sem credenciais.
- **06/09 — duas decisões do autor no texto**: (1) a caixa Honestidade do apêndice H saiu (prestava contas da
  bibliografia e da história do LICENSE do kit — bastidor, pelo critério do guia de 31/08); a frase da errata foi para
  a prosa do H.5 e o livro termina na lista de referências; (2) o nome do projeto de 2001 não aparece mais no livro
  (cap. 80, contracapa, sumário, AUTOR-01) — fica "a integração entre serviços e setores públicos" em Aracaju; o nome
  não entra na blocklist (o hook não tem fronteira de palavra e o termo casaria dentro de outras palavras). 264 pp;
  `make all validate` 0; a antiga última página saiu da fila do M6b. Rodadas: H 6, 80 5.
- **In-progress (06/09, AD-025)**: **revisão externa contra-verificada dos caps. 01–03** — plano em
  `.specs/plans/2026-09-06-revisao-externa-gpt-caps-01-03.md`. Fichas atualizadas (`[METR, 2026]`, `[Cui et al., 2026]`,
  auto memory e superfícies do Cursor; H em 49 refs), caps. 01, 02 e 03 editados e em `status: in-review`; `make check` 0.
  Rodadas do revisor independente de 06/09: 02 (rodada 5), 03 (rodada 4) e H (rodada 7) — PASS WITH FIXES, correções
  aplicadas (inclusive um nome de cliente que a rodada 2 do cap. 02 tinha deixado no registro, e `sanitize-des.py`, que
  juntava duas linhas quando um nome atravessava a quebra — `assets/des/CLAUDE.md` e `Agents.md` regerados com 165/383
  linhas); reverificações feitas: **02 `approved`** (um token de fornecedor mascarado no registro), **H fechado** (cinco
  fichas reconferidas), **03 `in-review`** só pelas páginas — 16,7 pp estimadas contra ≤ 16 da spec (teto 18), critério
  marcado como não atendido em `tasks.md` T3, decisão do fundador (aceitar como no cap. 02 ou cortar a captura do
  `AGENTS.md` deste livro). `make all validate` 0 (epubcheck 0/0/0, 264 pp). Cap. 01 §5, legenda da figura e caixa `svc-02`
  reescritos à noite como "placa sem catraca" (decisão revista do fundador: **o repositório do cliente não se toca**);
  leitura da API registrada no vault do cliente e citada como `fonte=`; figura regerada; **rodada 6 + reverificação →
  `approved`**; cap. 00 ganhou uma frase sobre a METR 2026 (reverificada, PASS). `make all validate` 0, epubcheck
  0/0/0, **265 pp** (era 264: a lombada da capa precisa ser recalculada no fechamento, com a passada do M6b).
- **Fechamento (06/09, noite)**: fundador aceitou o desvio de páginas do cap. 03 (`approved`, spec e tasks emendados)
  e assumiu o ruleset do repositório do cliente (a regra chegou a ser criada; a remoção é dele). Rodada commitada em
  `origin/main` (`5dec09f`).
- **In-progress (07/09, AD-026)**: **cap. 04 revisado** a partir da leitura externa contra-verificada — fichas de hooks
  (Cursor `preToolUse`, Copilot hooks, Claude Code timeout), hook do livro fail-closed, catraca 4 ausente em todo
  repositório nosso, §7 nova com data, figura ⑦ regerada; rodada 7 do revisor PASS WITH FIXES → correções aplicadas,
  reverificação PASS; **16,4 pp** (spec ≤ 16, teto 18) — desvio aceito pelo fundador; **`status: approved`**.
  `tools/capture-tree.sh` conta repositórios por remoto (a cópia do GPT tinha inflado o cap. 14) e carimba a captura do
  hook por `sha_de`. Commits em `origin/main`: `ea359f2` (texto, hook, fichas, specs, registros) e `637d583` (capturas
  regeradas: cap. 14 volta a 8/2/1, carimbo do hook `ea359f2`). `make all validate` 0, epubcheck 0/0/0, **271 pp**.
- **In-progress (07/09, tarde — AD-027)**: issue `agentic-engineering-kit#1` aberta; passada do livro inteiro feita
  (20 fichas reconferidas, garantias dos caps. 05–15 auditadas); caps. 03, 04, 06 e 15 corrigidos e reverificados
  (06 e 15 PASS; 03 e 04 PASS WITH FIXES → corrigidos); `make check` 0. Commit `c7f8a3b` em `origin/main`.
- **In-progress (07/09, noite — AD-028)**: **cap. 05 revisado** a partir da leitura externa contra-verificada (ficha
  `[Böckeler, 2026]`, alcance calibrado, spec/context/design anotados, figura regerada); rodada 4 + reverificação →
  `approved`; H em 51 refs (39/10/2); issue `agentic-engineering-kit#2` (skill sem fonte; `inferred` definido de dois
  jeitos); `make all validate` 0, 272 pp; cap. 05 com 16 pp reais. Commit `3415ad6` em `origin/main`; PDF entregue ao
  fundador.
- **Kit (07/09, noite)**: issue `agentic-engineering-kit#3` aberta a pedido do fundador — a casa GERADO tem hook,
  `.cursorignore` e leitor (`impact-analyzer`), mas nenhum gerador; proposta: `deps.md`/`endpoints.md`/`eventos.md`
  gerados no laboratório (dependency-cruiser, OpenAPI, AsyncAPI) com `git diff --exit-code` no CI; no bump do livro, a
  caixa Honestidade do cap. 02 §7 sai e o cap. 14 lê um arquivo que existe.
- **In-progress (07/09, noite — AD-029)**: **painéis Markdown renderizados** a pedido do fundador (o bloco
  monoespaçado do esqueleto era difícil de ler): cinco painéis passaram a `render: doc` (caps. 03, 04 e 06); a linha
  `@AGENTS.md` é o único painel `lang: markdown` cru que sobrou em `book/`; guia de estilo e `AGENTS.md` refinados;
  B.1 corrigido. Rodada curta do revisor (E/F, fidelidade 6/6 contra `git show kit--v0.5.1`): 03 PASS WITH FIXES →
  corrigido, 04 e 06 PASS. `make all validate` 0, epubcheck 0/0/0, **273 pp** — o +1 sai inteiro do cap. 03, que foi
  a **18 páginas impressas, no teto do guia** (17,2 pp estimadas). Fila do `check-forma` de 6 + 17 (`HEAD`
  reconstruído pelo revisor) para 8 + 17 (pp. 62, 99 e 46, mesma classe). Decisões do fundador para o M6b: cap. 03
  no teto; os dois painéis do `CLAUDE.md` na p. 54 com título em estilos diferentes (CSS das classes `.codigo` e
  `.documento`) — **fundador (07/09): fica como está, tratado na passada tipográfica do M6b**; o cap. 03 no teto segue
  em aberto. Registro do apêndice G (096) virou ponteiro para as rodadas no 092 (`validate_state.py` em zero).
  Commit `82656b8` em `origin/main`; PDF de 273 pp entregue ao fundador.
- **In-progress (07/09, noite — AD-030)**: **cap. 06 revisado** a partir da leitura externa contra-verificada (parecer e
  experimento em `.specs/plans/2026-09-07-revisao-externa-gpt-cap-06*`): o bloqueante era nosso — o capítulo prometia
  que campo a mais na resposta falha em runtime, e o contrato do serviço não fecha nenhum objeto (experimento na 4.13.9 e
  na 5.6.2). §2 "três pontos de controle", §3 com o limite e a tabela *mecanismo · o que compara · o que pega · o que não
  pega*, caixa `svc-06` "e o que ele não vê", catraca só com check obrigatório, ordem produtor → consumidor nos dois
  sentidos, Pact sem contradizer o dono, Honestidade com os dois testes que faltam no laboratório, `fonte=` do caso 26
  com o nome real do arquivo do vault. Fichas do middleware e do oasdiff reconferidas (frase literal por busca exata,
  L-027). Rodada 4 do revisor PASS WITH FIXES → 11 de 12 corrigidos (P-6 lateral) → reverificação **PASS**; cap. 06
  com **14 páginas impressas** (91–104; teto 16). **Figura do cap. 01 (`amplificador`) redesenhada** a pedido do
  fundador (constante → duas fundações ✓/✕ → acerto em preto / caos tracejado; rótulos = prosa do §2, "esteira" e não
  "CI", sobrancelhas a 20 px) — gate E do revisor PASS. Issue `agentic-engineering-kit#4` (expand/contract na rule e no
  agente; teste de "campo a mais na resposta → 500"; evento emitido contra o AsyncAPI). Lição **L-028**. `make all
  validate` 0, epubcheck 0/0/0, **274 pp**; fila do `check-forma` 4 + 20. Fila de estilo do M6b: nove frases do cap. 06
  com 45+ palavras (a maior 59, `:84-87`). Commit `c973b86` em `origin/main` (21 arquivos); PDF de 274 pp entregue.
- **In-progress (07/09, madrugada — AD-031)**: **cap. 07 revisado** a partir da leitura externa contra-verificada
  (parecer em `.specs/plans/2026-09-07-revisao-externa-gpt-cap-07*`): o bloqueante era real e mais interessante — a
  "anatomia" do `docs/testing.md` é exemplo desatualizado (três campos genéricos, 201); o teste real, agora no manifesto
  do `des` e injetado sanitizado, espera 202 e confere a fila. Garantias calibradas (piso de cobertura, hook "onde há
  hook", Faker na versão do lockfile, ts-jest "perde a checagem de tipos", rampa do lint "orientação, não catraca");
  seção do provedor injetada; Feathers a fonte primária; fichas `[Faker, 2026]`, `[Jest, 2026]`, `[ts-jest, 2026]`
  (H em **54**: 43/10/1; `bibliografia.py` aceita singular). Rodada 4 PASS WITH FIXES → 9 itens corrigidos →
  reverificação **PASS** (ressalva baixa corrigida depois). `tools/inject.py` › `titulo()` escapa `_` fora de code span
  (o pandoc comia `src/__tests__/` nos títulos dos caps. 05 e 07 — 26 ocorrências no PDF). Mapa privado com a chave
  do caminho das fixtures → `fixtures/<provedor>/`. **Figuras**: `fundacao-tres-gates` (cap. 01 §5) refeita em duas
  faixas — repositório × plataforma, "AUSENTE" — a partir da proposta da revisão externa; `sensores-legado` (cap. 07)
  corrigida (falava em `.received/.verified.txt` e feature flag) e refeita em duas faixas — gate E PASS nas duas.
  Issue `agentic-engineering-kit#5`. `make all validate` 0, epubcheck 0/0/0, **277 pp**; cap. 07 = pp. 105–120 = **16
  impressas, no limite da spec** (era 14). Fila do `check-forma` 6 + 20. Commit `a29c7f7` em `origin/main` (27 arquivos); PDF de 277 pp entregue.
- **In-progress (08/09, manhã)**: **figura do cap. 02 §2 (`quatro-casas`) refeita** a partir da proposta da revisão
  externa: a pergunta ("quem quebra se ele mudar?") como eixo, em preto, e as quatro casas empilhadas com guarda e regra
  de manutenção — mesmo conteúdo da versão de 29/08, viewBox 964 px (~8 pt na página, contra ~6,5); gate E do revisor
  PASS. No caminho, o **hook de nomes** deu dois falsos positivos de "conta AWS" (coordenada de SVG gerado e código de
  catálogo de editora): a regex ganhou fronteira que exclui ponto e letra, a mensagem continua byte a byte a da captura
  `livro-hook-bloqueio.txt`, conta/ARN/e-mail/host reais seguem bloqueando (conferência do revisor PASS WITH FIXES →
  corrigido sem regerar a captura); lição **L-029**. Espelho Codex do `evidence-checker` regerado (`sync-codex.py`;
  estava defasado desde a L-023 de 06/09) — `make harness-check` 0. Um `sys` de 24 MB (PostScript do ImageMagick,
  não rastreado, gerado por um comando de conferência) apagado da raiz. `make all validate` 0, 277 pp. Commit `3e4529a` em `origin/main`.
- **Plano geral aprovado (08/09)** — plano de sessão local, não versionado (superado em 09/09 por
  `.specs/plans/2026-09-09-plano-v2-ondas.md`): Fase 1 cap. 08 (em rodada); Fase 2
  caps. 09–15 e apêndices, um por vez, mesmo ciclo; Fase 3 kit v0.5.2 (issues #1–#6, CI mínimo, hooks fail-closed,
  `.cursorignore` sem `docs/generated`, testes de 500 e AsyncAPI, geradores, rampa com dono real, DoR com dono por
  campo; ordem #2 → #6 → js-yaml/default → #3 → #4 → #5 → #1 → CI → release com tag anotada); Fase 4 bump do livro
  por diff dos arquivos injetados (lista no plano; `README.md` e `guia-do-leitor.md` entram no grep do gotcha;
  `make saidas` regera `livro-rodadas.txt`, já defasado); Fase 5 = M6b/M7 com o fundador. Decisões: um bump só; #3
  entra; tlc não é fixado (AD-032).
- **In-progress (08/09 — AD-033)**: **cap. 08 em rodada**: regra do porteiro em três estados, DoR enquadrado, OWASP,
  EARS "forma por script", caso do laboratório contado como é (caminhos inferidos; N como premissa reversível),
  caso 21 "naquela peça", Honestidade com medidas observáveis, §7 com o ramo que parou (bio), §8 com três cards;
  fichas Scrum Guide e OWASP, tlc 3.3.0 + `691ed56`; H em 56 (45/10/1); notas de rebase nos quatro registros;
  issue kit#6; `make check` 0. Rodada 4 do revisor PASS WITH FIXES (6 médias: ponte no §2, três estados numerados,
  figura `porteiro` regerada e estreitada, permissão × placa, duas na ficha do tlc) → corrigidas → reverificação
  **PASS**; baixas fechadas depois (frase literal do tlc, sem promessa de versão, `npm run *`). Cap. 08 = pp.
  121–132 = **12 impressas**; `make all validate` 0, **278 pp**. Commit `a1a9d96` em `origin/main` (16 arquivos); PDF entregue. **Paperclip**: `POST /comments` da
  WHI-63 devolve 500 desde ~13h de 08/09 — causa achada: o Postgres embutido (pid de 23/08, porta 54329) roda de um
  binário em `~/.npm/_npx/…` apagado na limpeza de cache; `pg_trgm.so` não carrega mais; dados intactos em
  `~/.paperclip/instances/default/db`. Correção (do fundador): `systemctl --user restart paperclip.service` — o
  `npx` reinstala. O fundador reiniciou o serviço às ~19h; o comentário da WHI-63 entrou em seguida (201).
- **In-progress (08/09, noite — AD-034)**: **cap. 09 em rodada** (Fase 2 do plano): gate determinístico testado com
  mutante e contado (27 specs, nenhuma lida), painel T4 sem a tabela "evidência ou zero" (ficou no laboratório .NET) e
  números certos, L-001 como candidata, `eslint .` no gate, mutation score `[Jia e Harman, 2011]`, contexto limpo ≠
  independência `[Kamoi et al., 2024]`, `git worktree` isola arquivos, caso 23 sem "publicada", caixa como "Caso de
  laboratório". Captura nova `tlc-validador-mutante.txt`; lição **L-030**; issue kit **#7**; H em 58 (47/10/1); notas
  de rebase nos quatro registros. `make all validate` 0, **280 pp**; cap. 09 = pp. 133–147 (15 impressas, 15,9
  estimadas). Rodada 4 do revisor PASS WITH FIXES → 2 bloqueantes (frase quebrada na caixa `lab-02`; quatro números
  do cap. 14 desatualizados pela captura regerada — o censo passou a 9/3/2, com os nove em remotos distintos) e 2
  altos corrigidos → reverificação **PASS WITH FIXES** (eu tinha reportado o primeiro bloqueante como aplicado, e o
  script de edição havia abortado antes de gravar: **L-031**) → segunda reverificação **PASS**. `make all validate` 0,
  epubcheck 0/0/0, **280 pp**. Commit `c20b1ca` em `origin/main` (29 arquivos); PDF entregue.
- **In-progress (09/09 — AD-035)**: **cap. 10 revisado** (Fase 2): "sem ferramenta de escrita" era falso (os dois
  revisores do kit declaram `Bash`; issue kit **#8**), "qualquer número derruba o build" era falso
  (`check-evidence.py` pega dinheiro, percentual e milhar), e a frase-regra contradizia a classe A ("sem suporte
  verificável"); revisor-agente **prioriza** em vez de delimitar, com `[Cihan et al., 2025]` (H em 59); as quatro
  fontes antigas limitadas ao que medem; caso 4 reconferido no vault; figura regerada. Rodada 4 **reprovada** por três
  bloqueantes novos (front matter colapsado — AD-035; a frase da permissão contra o cap. 04; a data falsa da caixa
  `livro-01`) → corrigidos → reverificação PASS WITH FIXES → cinco baixas → **PASS**. Lição **L-032**; gate
  `check-front-matter`. `make all validate` 0, **281 pp**; cap. 10 = pp. 148–158 (11 impressas). Commit `ce6c128` em `origin/main`; PDF entregue.
- **In-progress (09/09, noite)**: **cap. 11 revisado** (Fase 2, instrução do fundador: adotar só o que faz sentido —
  seis achados adotados, sete recusados com motivo no parecer). Três contradições **internas**: "poucas vezes por
  semana" contra a própria caixa (154 consultas em 7 dias), "nenhuma das linhas é sobre economizar" contra o documento
  injetado ("pure ingestion cost"), "cada linha tem consumidor" contra a tabela impressa (colunas: métrica, atributos,
  significado). Fontes relidas: Grafana cobra por **duas** grandezas (séries ativas e DPM, percentil 95; URL de 30/08
  agora 301 → `platform/pricing-and-usage/metrics/`) e o `TraceIdRatioBased` está **depreciado** (comportamento até
  pelo menos 01/01/2027 — ficha registra). `Bash` nos dois auditores (issue kit#8, como no cap. 10). Registro:
  `numeros.md` ganhou a linha do "99 %+" (mesma medição de 30/08; **pendente de confirmação do fundador**). `svc-08`
  saiu de `cases`. Rodada 3 PASS WITH FIXES → duas altas nascidas do próprio conserto → reverificação PASS WITH FIXES
  (regressão minha: `re.sub` com `count=0` comeu o "Não" de uma ressalva da ficha — **L-033**) → **PASS**.
  `make all validate` 0, **283 pp**; cap. 11 = pp. 159–173 (15 impressas). Commit `8a37c8a` em `origin/main` (15 arquivos); PDF entregue.
- **In-progress (09/09 — AD-036)**: **parecer do cap. 12 escrito** (`.specs/plans/2026-09-09-revisao-externa-gpt-cap-12.md`,
  50 achados; três adotados, o resto recusado com motivo). O mais grave já foi corrigido **no kit**, fora do ciclo do
  bump, por ser exposição de dado em repositório público (commit `b0937d0`, issue kit#9). Os outros dois entram na
  edição do capítulo: o replay em produção reprocessa o evento de verdade (trocar o `eventId` desliga a idempotência) e
  os "sempre/nunca" que só valem neste serviço (dois identificadores, `trace_flags: "00"`, guarda de 11/14 dígitos,
  `Bash` no `trace-finder` — issue kit#8 passa a citar os três agentes). Edição do cap. 12 **ainda não feita**.
- **In-progress (09/09, noite — cap. 12)**: dos 50 achados da leitura externa, **três adotados**. O mais grave (AD-036)
  já estava corrigido no kit. Os outros dois entraram: o replay em produção **reprocessa o evento** (aplica o merge e
  grava com versão nova) e os "sempre/nunca" que só valem no caminho instrumentado deste serviço; mais a guarda de
  11/14 dígitos como arame de tropeço, o `Bash` no `trace-finder` e o comando da captura do laboratório, que agora é o
  executado. **Rodada 5 reprovada duas vezes, as duas por defeito meu**: (a) adotei do parecer externo "publica o
  evento de saída" **sem conferir na fonte** — o serviço é pull-only (**L-034**: a contra-verificação vale para o
  remédio, não só para o diagnóstico); (b) o reenrolamento colapsou as cercas da caixa `.tech` e a sintaxe crua saiu
  impressa em duas páginas, com todos os gates em zero. → **PASS** na segunda reverificação.
  **Três gates novos hoje**: `check-front-matter` (metadado), `check-cercas` (cerca de caixa colada, no `check`, não no
  `pdf`) e `check-citations` cobrindo citação partida entre linhas — este último achou uma citação partida **já
  commitada** no cap. 11 que a contagem nem via (86 → 87). **AD-036 no repositório do livro**: `lab-contrato-400.cjs`
  com documento válido (trocado) e `sanitize-des.py` passou a mascarar CPF/CNPJ válidos em `assets/des/` (25 arquivos
  regerados, nenhum painel impresso mudou). **Lateral do ambiente**: `.private/des.path` apontava para um diretório que
  não existe mais (clone renomeado) — apontado para o que tem o `da5c1e3` do `book.yaml`, backup em
  `.private/des.path.bak-09-09`, **o fundador confirma**. `make all validate` 0, **285 pp**; cap. 12 = pp. 174–188
  (15 impressas). Commit `5140a2e` em `origin/main` (52 arquivos); PDF entregue.
- **Onda 2 fechada (09/09, commit `84bbdea`, 14 arquivos)**: sete fichas conferidas na fonte (o checker corrigiu um par de
  números errado da pesquisa — L-034 em ação); cap. 0 ponteiro; cap. 1 caixa da confiabilidade + §3.4 "O andaime
  decide" + §3.5 "Sem sinal externo, corrigir-se piora" + DORA 2025 + Honestidade; cap. 2 nome; caps. 4 e 8 Laban;
  glossário "andaime"; H com 66/54. Rodada 7 por diff: PASS WITH FIXES (bloqueante meu: advertência atribuída ao NIST e
  invertida — em série, correlação faz P(todos acertam) ≥ produto) → reverificação → fechada. 288 pp; cap. 1 = 15.
- **Onda 3 — Fecho ✅ (09/09, commit `cc06602`)**: `book/16-o-que-fica-quando-os-nomes-passarem.md`
  (parte "Fecho", 3 páginas impressas, pp. 228–230; 291 pp no total), feature 016 pelo processo inteiro — intake,
  spec (FECHO-01..10), tasks, leitor-teste (7 achados, aplicados), rodada 1 do `book-reviewer` PASS WITH FIXES (um
  bloqueante: "com teste" onde Huang usa oráculo) → reverificação **PASS**. Fora do capítulo: sumário (linha 16),
  guia do leitor (`## Fecho`), caps. 00 e 15 remetem ao fecho, contagens de capítulos em 90/92/96/97 contadas no
  arquivo, 14 fichas com `16` em "Caps.". Sete rodadas de corte para caber em 3 páginas (a lista "Você consegue"
  virou parágrafo). `make all validate` 0, epubcheck 0/0/0.
- **Onda 4 — kit v0.5.2 ✅ (09/09, tag anotada `kit--v0.5.2`, 12 commits desde a v0.5.1)**: #1 hooks fail-closed nos
  dois harnesses + Cursor `preToolUse` com `failClosed` (doc lida em 09/09) + `tools/test-hooks.sh` (28 casos); #2
  Böckeler na skill + `docs/referencias.md` do kit; #3 casa GERADO produzida (`npm run generate`, `--check` no gate,
  mutante provado); #4 expand/contract + testes "campo a mais → 500" e evento contra o AsyncAPI (mutante provado);
  #5 rampa com dono e marco, cortes do legado com oráculo explícito; #6 DoR com dono por campo; #7 smoke test dos
  validadores do tlc contra o estado documentado; #8 agentes "só leem pela permissão"; #9 `check-documentos.py` +
  regra escrita; CI mínimo (`.github/workflows/ci.yml`). Gate do laboratório: 51 testes. 26 arquivos injetados pelo
  livro mudaram entre as tags (lista no handoff da Onda 5).
- **Onda 5 — bump do livro para `kit--v0.5.2` ✅ (09/09, sete commits até `31f054e`)**: ponteiros (book.yaml, marketplace,
  README, guia, `kit_ref` ×26); texto que a versão nova libera nos caps. 2, 3, 4, 5, 6, 7, 8, 10, 12 e 14; `make
  saidas` na tag — 16 capturas regeradas e três novas (`lab-generated`, `lab-contrato-500` com os dois casos nomeados,
  `lab-hooks-matriz` com os dezoito casos); `make stats`: 12 capítulos mudaram, 14 idênticos (os que mudaram são
  exatamente os que injetam arquivos que mudaram entre as tags). Rodada do revisor por diff PASS WITH FIXES → PASS:
  quatro bloqueantes (62 linhas, 51 testes, quem/quando no cap. 8, linha órfã da paridade — corrigida também no kit,
  `985c85c` fora da tag). **Desvios de páginas aceitos para a Onda 6**: cap. 3 = 18, cap. 4 = 18 (era 17; a matriz
  + a tabela), cap. 7 = 17 (era 16). 294 pp.
- **Onda 1 — cap. 13 ✅ (10/09, commits `464bfb1` + `0eefd83`; parecer em
  `.specs/plans/2026-09-10-revisao-externa-gpt-cap-13.md`)**: leitura externa do GPT contra-verificada na doc relida em
  10/09 (CLI 2.1.267) e em quatro experimentos no kit na tag `kit--v0.5.2`. O achado grave é **do kit**: o `apply.sh`
  segue `.claude` simbólico (7 arquivos escritos fora do alvo), faz `chmod +x` em `.sh` alheio (0644 → 0755), deixa
  instalação parcial com link quebrado (4 arquivos, exit 1), diz `= mantido` sobre arquivo de 0 bytes e nunca substitui
  (sem caminho de atualização) — o capítulo descrevia a intenção, não o comportamento. No texto: §2 as duas rotas viraram
  critério e os escopos (usuário, projeto, local, gerenciado) estão nomeados; §3 catálogo de terceiros não atualiza
  sozinho; §4 "diferente" ≠ "atrasada", cache diário, "quieto" só na comparação de versão; §5 parágrafo "o que essa linha
  **não** faz" (cinco comportamentos); §6 `disable` vs `uninstall --keep-data`; §8 e Honestidade datados. Kit: issues
  #10 (apply.sh), #11 (tlc-version.sh), #12 (rota Cursor sem pin) para a v0.5.3 — nada entra na tag que o livro fixa.
  Rodada 6 do revisor PASS WITH FIXES → reverificação **PASS** (`status: approved`, 14,7 pp est.); 297 pp. L-034
  reincidiu uma vez ("com os testes que os reproduzem": a issue tem passos, não testes) e L-031 outra (script de edição
  abortou e o commit saiu sem três linhas — agora o commit é condicionado ao exit da edição). Snapshot `publico`
  republicado em 10/09 (pina `kit--v0.5.2`) e **publicado pelo fundador em 10/09** (`git push publico publico:main`,
  `9505163..c340860`, árvore de `5507b9b`) — P-28 da rodada 6 do cap. 13 fechado — o STATE não pode
  citar o caminho local dos planos de sessão do Claude Code (pasta na home), a verificação do snapshot barra.
- **Onda 1 — cap. 14 ✅ (10/09, commit `941119c`; parecer em `.specs/plans/2026-09-10-revisao-externa-gpt-cap-14.md`)**:
  45 achados do GPT contra-verificados. **Dois eram nossos, do bump v0.5.2**: as diretivas abertas de
  `docs/tlc-adaptacao.md` e `README.md` passaram a injetar as seções novas do kit (validadores; CPF/CNPJ) nos painéis
  do cap. 14 — a revisão por diff da Onda 5 não olhou o painel renderizado (gotcha novo no `AGENTS.md`). Confirmado nas
  fontes relidas em 10/09: Confluent (20/08/2026) — a ordem depende da compatibilidade, a do capítulo é a de
  acrescentar, retirar inverte, regra "sobe primeiro quem pode mudar sem quebrar quem ainda não mudou" (a primeira
  formulação, "quem tolera vai primeiro", estava errada para acrescentar — pega pelo revisor); Claude Code — o
  `@AGENTS.md` do pai é import externo, pede aprovação na primeira sessão, recusa desliga em silêncio, `/context`
  confere, irmãos exigem `--add-dir`; Codex — descoberta só da raiz do projeto para baixo. Kit: `impact-analyzer`
  promete MCP com `tools: Read, Grep, Glob` e `.mcp.json` sem vault → issue #13; texto do template → #14 (v0.5.3).
  Casos 37/38 com âncoras relidas (notas mudaram em 08–09/09); 37 diz "proposta"; **números do 37 aprovados pelo
  fundador** (`numeros.md`, 10/09). Gerador da captura corrigido (worktree; URL normalizada): 9 → 10. Fichas
  `[Confluent, 2026]` e `[Codex docs, 2026]` (68 refs, 56 altas). Rodada 3 PASS WITH FIXES (3 altas, 6 médias, 9
  baixas) → reverificação **PASS**; 13 pp (teto 16); 298 pp. Recusado: ordem universal como bloqueio, figura nova,
  tag nova do kit antes de reinjetar, máquina de estados, *change ID*, ampliar o gate de números (a política diz
  "o revisor pega o resto"). **Deriva registrada**: `make saidas` mostrou duas capturas fora do carimbo que mudariam
  (`livro-agents-md-gotchas.txt`, `livro-rodadas.txt`) — revertidas para não arrastar caps. 3 e 10 nesta rodada;
  regenerar e revisar os painéis no congelamento do texto (Onda 6). Lições candidatas: **L-035** a frase-síntese que
  unifica duas regras certas pode estar errada em metade dos casos — testar contra cada caso antes de escrever;
  **L-036** diretiva `snip` sem `end` é sensor que cresce com a tag — o bump exige olhar o renderizado.
- **Onda 1 — cap. 15 ✅ (10/09, commit `fe89e9c`; parecer em
  `.specs/plans/2026-09-10-revisao-externa-gpt-cap-15.md`)**: 58 achados do GPT contra-verificados — 30 entram como meia
  frase, 28 recusados com motivo (máquina de estados, quatro saídas de portão, esquema por critério, rubrica, conjunto
  cego, contrato de exceção, tag nova antes de reinjetar). **Quatro eram nossos**: pela régua da §2 a casa está na
  **fase 0** (linha de base não medida; proteção de branch ausente pelo cap. 4) e o texto não dizia; "um evento, nunca
  uma data" contradizia a própria §5 (gatilho = evento **com** data de releitura); a definição de política gerenciada
  envelheceu (doc de 10/09: quatro mecanismos, servidor primeiro na precedência, "client-side control, not a security
  boundary", sessão abre com a política do cache ou sem a do servidor se a busca falha, salvo
  `forceRemoteSettingsRefresh`); a auditoria que leu "sem permissão" como zero tinha fonte no vault (mesma nota do caso
  41, 01/08) → **caso 44** com caixa e inventário. Doc de memória: regra sem `paths` carrega em toda sessão — a lição da
  §7 não é por caminho. Refutados rodando a ferramenta: a glosa dos sete documentos nomeia sete; o `grep` do avaliador
  com sinônimos devolve a mesma linha; a linha de base pelo nome de cada métrica dá zero. Fichas `[DORA metrics, 2026]`
  (cinco métricas, a quinta desde 2024; nível aplicação/serviço; três armadilhas) e `[DORA tensions, 2026]` novas;
  `[Claude Code managed, 2026]` e `[Claude Code docs, 2026]` reconferidas (H em **70**, 58 altas). Kit: issues **#15**
  (fase 4 sem critério de saída; "DORA 5 + rework" duplica a quinta métrica) e **#16** (lições como regra sem `paths`)
  → v0.5.3. Decisões do fundador (10/09): números do caso 27 sem registro (forma do artefato; precedente do 37), caso 44
  como caixa, issue #16 aberta, `end` opcional no injetor adiado (o gotcha de `AGENTS.md:43` cobre), duas fichas entram.
  Rodada 4 PASS WITH FIXES (2 altas: `fonte=` do caso 40 sem a linha da reconciliação; "abre sem a política" só vale na
  máquina sem cache) → reverificação **PASS** (`status: approved`). Cap. 15 = pp. 221–236 = **16 impressas** (spec ≤ 16;
  `make stats` 17,9 — o estimador corre ~1,9 pp alto neste capítulo: medir no PDF); **300 pp**; `make all validate` 0,
  epubcheck 0/0/0. Para o parecer dos apêndices: C.0 "DORA 5 + rework" e C "a única irrecuperável"; R-8 (cabeçalho da
  tabela partida entre pp. 222–223, `print.css`) segue na Onda 6.
- **Onda 1 — apêndice A ✅ (10/09; parecer em `.specs/plans/2026-09-10-revisao-externa-gpt-apendice-a.md`; AD-038)**:
  23 achados + 12 de clareza do GPT contra-verificados — nenhum dos cinco "bloqueantes" era afirmação falsa (a
  captura foi refeita: `kit--v0.5.2` → `db6605c`, doze arquivos), mas o mecanismo de prova tinha os três furos que a
  validação já declarava: URL impressa × caminho local clonado, `|| true` nas três operações, gate por primeiro token.
  Gerador: clona da URL do `book.yaml`, imprime `mkdir alvo && cd alvo` e o commit da tag, aborta com mensagem, só
  grava depois de conferir criados = listados = 12. Gate: compara argumentos (aspas e redirecionamentos fora,
  variáveis como texto), dois mutantes embutidos (URL × `$K`; cadeia `&&` × primeiro comando) reprovados antes de
  conferir; a versão antiga do script reprova na linha 52. Texto: "esqueleto do cerco" com catracas 3 e 4, testes e
  esteira nomeados como o que falta; A.2 vira tabela dos doze (ação · quando); `settings.json` lido no dia 1 (`deny`,
  `allow` com dezessete regras, três hooks) — B.6 idem; segundo repositório pela regra das duas rotas; três
  repositórios nomeados; HEAD destacado, `../kit` com conteúdo e "leia o `apply.sh`" (85 linhas) em prosa; perfil
  Claude Code declarado, `--cursor` = treze arquivos, "revertido (Cursor)" reconciliado com o cap. 4 §7. Recusados:
  alcance da catraca no apêndice, "dezessete" como erro, hook de build, gate por expansão de variável. Spec 090:
  ARV-01/02 endurecidos, ARV-09 novo. **Rodada 8 PASS WITH FIXES** — três altas eram nossas, do remédio: o gate
  cortava o `&&` dos dois lados (virou o mutante 2), "falha se `../kit` já existir" só vale com conteúdo (medido:
  vazio sai 0), "`--cursor` gera a árvore equivalente" (treze arquivos, sem `CLAUDE.md`/`settings.json`); cinco
  médias (coluna "Onde" na A.3, `allow` não vazio, push `--force` só, "revertido (Cursor)", sumário/STATE em 3,9 pp)
  e seis baixas — todas aplicadas; R8-13 pelo lado do apêndice ("todo trecho do kit"; o título do painel `sh:` do
  cap. 4 sem tag fica para a Onda 6). Reverificação **PASS** (10/09; dois cosméticos do revisor fechados em seguida: docstring do gate com "um
  mutante", reflow de três linhas). 6,8 pp estimadas (teto 8) = **pp. 244–250, 7 impressas** no PDF de 10/09 (`make pdf`,
  `check-forma` 0; **302 pp**, eram 300). Lateral para a passada tipográfica (Onda 6): no impresso, a primeira
  coluna das tabelas A.1 e A.2 quebra nomes de arquivo no meio (`dotn|et-format.sh`, `settings.j|son`, pp. 247–248)
  — já acontecia na A.1 antes desta rodada; é largura de coluna no `print.css`, não texto. Kit: issue **#17** aberta (10/09) para a v0.5.3 (`apply.sh:85`: linha de 208 colunas e "revertido (Cursor)"). Lição **L-035** registrada pelo `lessons.py`
  (gate por token + `|| true` no gerador) — atenção: a entrada do cap. 14 acima chama de L-035/L-036 duas candidatas
  que nunca entraram no store (`lessons.json` parava em L-034); quem as registrar receberá L-036/L-037.
- **Onda 1 — apêndice B ✅ (11/09, commits `c87c9bc` + `562a3aa`; parecer em `.specs/plans/2026-09-11-revisao-externa-gpt-apendice-b.md`; AD-039)**:
  16 achados + 8 de clareza do GPT contra-verificados. **Três eram nossos**: três contagens da 0.5.1 na B.1 (55/19/21 —
  a revisão por diff da Onda 5 só releu painéis; L-036), "força a exportação de ponta a ponta" contra o cap. 12 e o
  W3C ("may have recorded"; "SHOULD respect" — a frase é do modelo, `debug-prod.md:26` → issue do kit **#18**), e "os
  sintomas valem em qualquer stack" (os cinco pressupõem rastro, DLQ, breaker e fornecedor pago — também no A, da
  véspera). Desatualizações de produto: `MultiEdit` não consta na referência de hooks de 11/09 (exemplos `Write|Edit`
  ×4, `Edit|Write` ×1, `Write` ×2; `NotebookEdit` é ferramenta e ficava fora) → B.3 diz o que o matcher cobre; o
  `settings.json` **deste livro** e o cap. 4 (`:129`) passaram a `Edit|Write|NotebookEdit` (`c87c9bc`, captura
  regerada); issue do kit **#19**; `$CLAUDE_PROJECT_DIR` = raiz onde a sessão começou (worktree fica; `cwd` acompanha).
  B.6 com oito linhas na ordem de B.1; regras "revisar os `paths` antes da primeira sessão" (chegam preenchidos) no B e
  na A.2; DoR "confirmar quem preenche"; ADR encontrado pelo contexto canônico e cobrado pelo teste que `enforced-by`
  nomeia; redrive "naquele serviço"; Honestidade "só ficam completos", "cada laboratório (E e F)". Recusados: classe D
  para o título do modelo, "uma madrugada" como número, `draft`, tag nova antes do bump, teste da cadeia como critério.
  Fichas `[Claude Code hooks, 2026]` e `[W3C Trace Context, 2021]` reconferidas com frases literais (`curl | grep`),
  Caps. + B. **Rodada 7 PASS WITH FIXES → reverificação PASS**: duas altas eram do remédio — a ficha citava "each match
  those two tools" (literal: "either tool exactly") e um "exemplo `Edit|Write|NotebookEdit`" que não existe (0
  ocorrências; **L-034 reincidiu**: frase literal se prova por busca exata, nunca por linha cortada), e "os cinco
  sintomas são os do serviço real" era atribuição que o modelo não faz (só as verdades operacionais têm esse título)
  → "pressupõem rastro, DLQ, breaker e fornecedor pago — troque os que a sua stack não tem", no B e no A. Laterais
  conferidas: A.2 (regras e sintomas) e cap. 4 (matcher, captura `@ c87c9bc`, painel). B = 6,6 pp est. =
  **pp. 251–257, 7 impressas**; A 7,0 pp est. (pp. 244–250); **303 pp**; `check-forma` 0. Faltam na Onda 1:
  apêndices C–H.
- **Onda 1 — apêndice D ✅ (11/09, commits `218acf7` + `4e0d59d`; parecer em `.specs/plans/2026-09-11-revisao-externa-gpt-apendice-d.md`; AD-040)**:
  18 achados + 9 de clareza do GPT contra-verificados. **Nossos**: a promessa da tag ("só muda de versão quando alguém
  edita esta linha" — tag é apelido; só o `sha` fixa; a entrada `kit` só tinha `ref`) → catálogo do livro pinado em
  tag **e** `sha` (`218acf7`; cap. 13 e gotcha do bump acompanham; harness na próxima republicação); "o único que
  escreve é o `test-designer`, e escreve teste" (instrução, não catraca — o plugin registra um hook só; o prompt do
  agente promete um hook que não existe → kit **#20**); "deu certo quando o hook de sessão está no lugar" (silêncio ≠
  sucesso → `claude plugin list` habilitado + `claude plugin details` com versão e inventário 3/9/1/2); escopo padrão
  `user` não dito; MCPs (Atlassian, ClickUp) como inventário, quando sobem com o plugin; "atrasada" (cap. 13 diz
  "diferente"); mensagens do hook fixando `@whitebeard-kit` → kit **#21**; "`AGENTS.md`: ninguém pode escrever por
  você" (o `apply.sh` copia esqueleto); D.2 misturando plugin e repositório → coluna "Chega por"; zero chaves → cinco
  `[Claude Code plugins, 2026]`; spec e validação na 0.5.1 → PLG-02/03 refeitos, PLG-08 novo, rodada 9. Recusados:
  harness "público" como bloqueio (gate M7; medido 11/09: PRIVATE, anônimo 404 — teste de aceite no checklist da
  WHI-63), `draft`, tag nova antes do bump, leitor-teste com outra persona, semver no hook. **Rodada 9 PASS WITH
  FIXES → reverificação PASS**: três altas eram do remédio, todas da família L-034 — "a primeira chamada pede
  autorização" (sem fonte), "quem clonar recebe o mesmo" (a doc diz que fonte externa exige instalar) e "`claude
  plugin list` mostra o mesmo" (o `list` não compara com a origem e mostra a versão do registro, não do manifesto —
  medido: 0.2.0 × 0.5.2 no mesmo plugin) — reescritas dentro do que a doc e a ferramenta dizem. Lateral do cap. 13
  (sha) PASS. D = 4,8 pp est. = **pp. 266–270, 5 impressas** (teto 6); **304 pp**; `check-forma` 0. Faltam na Onda 1:
  apêndices C e E–H.
- **Onda 1 — apêndice C ✅ (11/09, commit `f0f3ece`; parecer em `.specs/plans/2026-09-11-revisao-externa-gpt-apendice-c.md`; AD-041)**:
  18 achados + 10 de clareza do GPT contra-verificados. **Nosso, do bump**: a linha do gerador em C.7 ("prometido — não
  há gerador na ref pinada") — a 0.5.2 marcou `[x]` a fase 2 e o cap. 2 já imprime a saída; a tabela vai a 7 × 5 e a
  prosa é recontada (L-036, como a B.1). Desalinhados com o cap. 15 e corrigidos: DORA (cinco métricas, a quinta desde
  2024, `[DORA metrics, 2026]`; o "+ rework" do kit é medida local, issue #15), "irrecuperável" → "não se refaz depois",
  "sai da prosa" → "com o ponteiro de uma linha". Garantias sem fonte que ganharam ficha: OTel ("por padrão a telemetria
  registra o evento e oculta prompt, argumentos e conteúdo" → `[Claude Code monitoring, 2026]`), `CODEOWNERS` ("faz a
  plataforma pedir a revisão … obrigar a aprovação é proteção de branch" → `[GitHub Docs code owners, 2026]`), `/context`
  (página de comandos em `[Claude Code docs, 2026]`; dez por cento é orçamento do kit). H em **72** referências (60
  altas). `[x]` do modelo é do laboratório, não do projeto → frase + comentário na #15. Meia frase em cada limite (hook
  "nega a tentativa que ele cobre"; N/A com decisor, releitura e onde escrever; "≤ 400" como orçamento; "primeiro
  merge"; "gabarito antes de rodar"; "horizonte indicativo"; linha de base de quem trabalha sozinho). Recusados: classe
  D para ponteiros com evidência (caps. 1, 4, 15), tag nova antes do bump, `draft`. **Leitor-teste rodado pela primeira
  vez** (T3 estava desmarcado desde 01/09): achou a tabela de C.7 **partida no build** por duas linhas em branco que o
  meu script de edição deixou (o pandoc soltou as cinco linhas "prometido" como texto) e cinco tropeços — todos
  tratados; o mesmo script tinha fundido os quatro itens da lista numerada num parágrafo (**L-032 reincidiu**: reflow
  por prefixo pega o bloco da lista inteira). **Rodada 12 PASS WITH FIXES → reverificação PASS WITH FIXES restrito a um
  caractere fora do C** (uma alta: a decomposição do H dizia 48 + vinte e duas = 70 → 24 e janela até 11/09; e um `\1`
  literal deixado por `re.sub` com lambda — corrigido e conferido no `build/md`, no HTML e no PDF). **Gate que falta**:
  nada mede estrutura no build (contagem de `<ol>`/`<li>`/`<table>`/`<tr>` fonte × render) nem `\1` solto — candidatos
  para a Onda 6. C = 10,0 pp est. = **pp. 258–266, 9 impressas** (teto 12); H 9,8; **306 pp**; `check-forma` 0.
  Feature 092: spec (0.5.2; CHK-04 com régua; CHK-08 novo), design, tasks Done. Faltam na Onda 1: apêndices E–H.
- **Onda 1 — apêndice E ✅ (12/09; parecer em `.specs/plans/2026-09-12-revisao-externa-gpt-apendice-e.md`; AD-043; commit `182d76a` em `origin/main`)**: 20 achados + 9 de clareza do GPT contra-verificados na tag 0.5.2, no npm e **no commit integral do serviço**; três contagens nossas envelhecidas (25 arquivos; linha 43; *Never* 5), prova de ausência em duas colunas (E.9 — as cinco ausências valem no repositório inteiro), `traceability@3.2.3` com autoria e escopo, NODE-09 estreitado, seis verbetes no G, kit #22; recusados `draft`, legenda no E, manual do npm. Passada da AD-042 na mesma sessão: `check-apendice` 0 (5,5/mil; média 17,1). Leitor-teste 4/3 (consulta/leitura), rodada 4 PASS WITH FIXES (um bloqueante meu: `guard-bash.sh` nega `--no-verify` — L-038) → reverificação **PASS**. E = pp. 272–281 (10 impressas); **306 pp**. Faltam na Onda 1: apêndices F–H.
- **Coesão dos apêndices A–E ✅ (12/09, AD-044; commit `9f0c6e7` em `origin/main`)**: a leitura do fundador no E ("frases diretas sem ligação com a seguinte nem com o contexto") virou regra de **Ligação** no guia › Apêndice, regra 6 do `check-apendice.py` (ponteiro seco) e passada nos cinco arquivos. E reescrito por inteiro; A–D com 23 parágrafos de abertura, ponte e fecho; caixa `.caso-real` do E removida com a política de evidência ganhando "Apêndice: classe D sem caixa"; glossário com `isolatedModules`. **Coesão não virou métrica** — duas testadas, a reprovada pontuava melhor; julgam a leitura corrida do leitor-teste (piso 4) e o gate B. Leitor-teste 4/5 (era 3); rodada 5 PASS nos cinco. Custo medido: **quatro fatos falsos meus** na oração que liga (três achados pelo revisor, um por mim; L-039, L-040). E = pp. 272–282 (11, teto novo); **307 pp**; `make all validate` 0.
- **harness-score × livro — análise, plano e execução (13/09; `.specs/plans/2026-09-13-harness-score.md`; AD-045: D1, D2, D4 como recomendadas, D3 = sim nesta edição; texto fechado com três revisores PASS — ver o plano § 13; D5 resolvida pela AD-046; issue upstream publicada em 13/09, paladini/harness-score#69)**: scanner determinístico (CLI 1.6.5, MIT) medido só leitura no livro (L2, 75 %), no kit (L1), no laboratório (L2) e no serviço real (L1, 12/09). Mede presença na casa REPO — o esqueleto do cerco do apêndice A —; não vê catracas 3 e 4, fail-closed, sensor que falha nem plugin; o *effective* soma contexto pessoal; a escada começa pelo contexto, a do cap. 1 pela fundação. Proposta: C.0 ganha a linha de base do cerco e a tabela do que o score não vê (CHK-10, ficha `[harness-score, 2026]`, nenhum número impresso) e o G a ponte de vocabulário nos verbetes existentes — Onda 1, C.0 antes do G (GLO-02); kit para o backlog v0.5.3 (CTX-04 do laboratório só depois do teste no `cursor-agent`, L-028; `.env` no `.gitignore`); `.gitignore` deste repositório no próximo snapshot; issues upstream e frase no Fecho são decisão do fundador.
- **Onda 1 — apêndice F ✅ texto fechado (13/09; AD-047; rodada 7 PASS WITH FIXES → reverificação; D-F1 = A: F.4 e F.5 mudam no bump da v0.5.4); kit#25–#29 (#25–#27 na v0.5.4) (13/09; `.specs/plans/2026-09-13-revisao-externa-gpt-apendice-f.md`)**: parecer do GPT de 12/09 contra-verificado na tag `kit--v0.5.3` e com o SDK .NET 10.0.103. O bloqueante procede e alcança o leitor: `AnalysisLevel=latest-Recommended` no `Directory.Build.props` (exemplo e o que o `--dotnet` copia) anula o `AnalysisMode=Minimum` do legado — medido, o legado carrega o globalconfig Recommended; conserto `AnalysisLevel=latest` testado. Defeito nosso que o GPT não viu: "gerador ausente" (F.4) envelheceu com a v0.5.2. Pareceres de G e H (13/09, 11:15) são anteriores às mudanças de AD-045/AD-046 — contra-verificar contra o texto atual; os do cap. 16 e do 80 (10/09) aguardam decisão.
- **Onda 1 — apêndice G ✅ texto fechado (13/09; AD-049; D-G1)**: `tools/check-glossario.py` no `make check` (conta por
  parágrafo, sem chave de citação; mutantes M1–M4); verbetes corrigidos contra os capítulos citados; verbete `CI`; 56
  verbetes, 23 linhas, 9 pp (292–300); leitor-teste 4/5; `book-reviewer` PASS WITH FIXES e reverificação conferida.
  Próxima passada: candidatos `sprint`, `Discuss`, `SNS`; a C.4 ainda diz "falhar o build" para ArchUnitNET; registrar o
  modo fork na ficha `[Claude Code docs, 2026]`.
- **Onda 1 — apêndice H ✅ texto fechado (13/09; AD-048; rodada 10 PASS WITH FIXES, correções conferidas)**: lista impressa só com as 72 citadas,
  confiança composta inteira, `tools/citacoes.py` com leitura de célula com escape (18 mutantes), H.4 em tabela de
  licenças com reconhecimento pelo título do painel; 13 pp (301–313). Canal do pedido de autorização (contato do site `whitebeard.dev`) confirmado pelo fundador em 13/09; snapshot republicado. Onda 6: viúva de 4 linhas na última página do H; emoji
  colorido na p. 148. Lições L-044, L-045, L-046.
- **Onda 1 — cap. 80 ✅ fechado (13/09, `0db5a5f`)**: caixa de proveniência, CTO, epígrafe sem "Hoje,", ficha `[Rehem, 2016]`.
- **Onda 1 — cap. 16 ✅ fechado (13/09; AD-049; D-16-1, D-16-2)**: "O andaime decide" *direta*, Kwa *indireta* pela régua
  (1/6/2/1; mudança além da D-16-1, reversível numa palavra), *loop engineering* com a busca declarada, Honestidade com a
  remissão ao cap. 1; 3 pp (237–239); `book-reviewer` PASS WITH FIXES e reverificação conferida. Próxima passada: a
  régua de *analogia* sem objeto na linha do contrato (N2); espaço inseparável antes de "%" no livro todo (Onda 6).
- **Kit v0.5.4 ✅ publicado (13/09; AD-050)**: `kit--v0.5.4` → `42f0b32`, CI verde; #10–#12, #15–#22, #25–#27 fechadas;
  #13, #14, #28, #29 abertas.
- **Bump do livro para o kit ✅ (14/09; AD-051)**: livro em **`kit--v0.5.6`** (`d194187`; a v0.5.5 corrige o caminho impresso
  pelo `apply.sh`, a v0.5.6 os manifestos do plugin, com `tools/check-versao.py` no CI; #30 aberta). Texto das três revisões
  (`f4bf8a0`) e da reverificação independente (`bf67237`), capturas (`707c531`), tag inteira no impresso com gate
  (`6138e2b`); rodadas em 004, 012, 013, 015 e 090–095; L-052, L-053. `make all validate` 0, **315 pp**, todos no teto.
- **Kit v0.5.7–v0.5.9 ✅ e livro em `kit--v0.5.9` (14–16/09; AD-052)**: #13, #14, #28, #29, #30 e #31 fechadas — nenhuma
  issue aberta no kit; revisão e reverificação independentes do bump com correções aplicadas (`5fcf15a`); a v0.5.9 é bump
  só de carimbo (`032747b`, `380e697`); 316 pp. **Snapshot público republicado** com o livro em `kit--v0.5.9` (verificação
  LIMPO; catálogo com `ref` e `sha`). **Próximo**: Onda 6 (inclui renomear a faixa "ordem padrão" da figura
  `ordem-entre-servicos` para "para acrescentar").
- **Caixas Honestidade lidas como leitor (16/09; AD-053)** ✅: parecer `.specs/plans/2026-09-16-revisao-caixas-honestidade.md`;
  24 → 14 caixas; honestidade antes do "você consegue" (guia, `AGENTS.md`, `book-reviewer`); uma casa por confissão;
  refrão só no cap. 1. Lotes `00275d6`, `d651995`, `5307946`, `a0cee72` + lote 4 (rodadas, correções, esta AD).
  **311 pp** (era 316; 03 segue em 18). Cap. 06 reprovado na rodada 1 e corrigido (L-058). **Pendente**: rodada de
  evidência do cap. 03 — duas medições de 2026 sobre `AGENTS.md` (arXiv 2602.11988 e 2601.20404, resultados opostos)
  via `evidence-checker`, fichas em `docs/referencias.md`, apêndice H e a linha `AGENTS.md` da tabela do Fecho.
  **Snapshot público `a3bbef2` publicado em 16/09** (árvore de `97e6f7f`, fast-forward de `f629fc3`; decisão do
  fundador: agente modificado vai ao snapshot). A primeira tentativa falhou no `harness-check`: `sync-codex --check`
  só roda ali, não no `make check`, e pegou o wrapper Codex do `book-reviewer` defasado — regenerado em `97e6f7f`.
  A pendência do cap. 03 foi fechada na **AD-054** (abaixo).
- **Rodada de evidência do cap. 03 (16/09; AD-054)** ✅: fichas `[Gloaguen et al., 2026]` e `[Lulla et al., 2026]`
  (v2, venues, `acesso 2026-09-16`; relatório `.specs/plans/2026-09-16-evidencia-agents-md/evidence-checker.md`);
  caixa do cap. 03 com as duas medições, sem censo e sem atribuir a Lulla o mecanismo; Fecho com a **11ª linha**
  "Contexto canônico (3)", *direta* (2 diretas / 6 / 2 / 1; specs 003 e 016 emendadas antes do texto); H em **75**
  (67/8/0; 5 de apoio); cap. 01 §3.3 "as mais próximas são … e as duas medições do arquivo de contexto"; **311 pp**
  (03 = 18, Fecho = 3, no teto). Rodadas: 01 e H PASS; 03 e 16 PASS WITH FIXES aplicados + reverificação (03 PASS; 16 PASS depois de "o artefato, não o conteúdo"). L-059. Commit `41d9036`.
  Commits `41d9036` + `43c256e`; **snapshot público `5bbd0a0`** (árvore de `43c256e`, fast-forward de `a3bbef2`). **Pendência opcional (2ª edição)**: 2607.27250 (explica a oposição) e 2606.20512 (arquivo ajustado melhora o acerto).
- **Revisão de voz (19/09; AD-055)** — lote 0 ✅ (regra antes do texto: `tools/prosa.py`, `tools/check-voz.py` no
  `make check` com catraca em `docs/voz-revisados.txt`, `make voz`, `--selftest` no `harness-check`, guia › Marcas de
  texto de máquina, gate D do `book-reviewer` + wrapper Codex, `AGENTS.md`, specs 000/010 com ABRE-10/REV-09, parecer
  `.specs/plans/2026-09-19-revisao-voz-marcas-de-maquina.md`). **Cap. 10** ✅ reescrito, `leitor-teste` 4/5, `book-reviewer` PASS na
  reverificação (branch `revisao-voz-ad-055`, fora da `main` até o "siga"). **Cap. 00** ✅ reescrito com a entrevista, detector 4 → 3, revisor PASS WITH FIXES
  aplicados; o fundador respondeu **17 perguntas e 3 decisões** no mesmo dia (V1–V10, V13, V14, V16, V18–V22, D1–D3),
  e a entrevista corrigiu fato (V1b), arco (V22) e autoria de uma regra (V14) — por isso ela vem **antes** da
  reescrita de cada capítulo. V6, V7 e V10 esperam o cap. 01; V8, o cap. 16; V20, o cap. 15; V9 virou régua no guia. **Próximo**: leitura e "siga" do fundador sobre o piloto (V11–V12); respostas pendentes V2b, V8–V10,
  V14, V15, V17–V22; depois, cap. 01 com V6 e V7 já registradas. **Bloqueio do fundador**: responder a entrevista; ler o piloto e dar o
  "siga" (V11–V12) antes de qualquer lote de rollout. Vem **antes** da Onda 6.
- **12/10/2026 — "siga" do fundador: `revisao-voz-ad-055` na `main` e snapshot republicado (AD-055)**. Entrevista do
  cap. 01 fechada (onze perguntas, `docs/autorizacoes/entrevista-voz.md` › Bloco G, commit `0d0c0f4`). Fast-forward
  da `main` (61 commits) depois de `make check`, `make all validate` (epubcheck 0/0/0, `check-forma` 0) e
  `make harness-check`, todos exit 0; **snapshot público `4d4ea38`** (árvore de `0d0c0f4`, fast-forward, 145
  arquivos, `book/` e a entrevista fora). **Próximo**: reescrita do cap. 01 com o Bloco G, numa branch nova, pelo
  fundador com outro modelo; a caixa do caso 18 envelheceu (o restore foi ensaiado no início de setembro).
- **14/10/2026 — `detector-de-voz` rodada 1 nos 15 capítulos sem revisão de voz (AD-055)**: 02–09, 11–16 e 80, cada
  um como está, antes de entrevista; relatórios em `.specs/features/<cap>/leitor-teste-voz.md`. Notas: **5/5 nos caps.
  16 e 02**, 4/5 nos outros treze. Achados altos por mil palavras de prosa: 14 (15,9), 08 (15,8), 15 (14,6),
  16 (14,4), 05 (13,2), 80 (12,6), 02 e 12 (12,4), 13 (11,6), 06 e 11 (10,5), 09 (10,3), 03 (9,8), 04 (9,2),
  07 (8,3). Sinal comum: fecho de parágrafo em "X, não Y" (principal em 12 dos 15) e prosa que reconta o painel
  (07, 11, 12, 13, 14); "A cena é composta" abre sete capítulos (01–06, 08) e é a pergunta de maior retorno em todos.
  Diagnóstico igual nos quinze: uma passada de sintaxe **só de corte** ainda rende, a segunda não; o resto é cena e
  juízo do fundador — cada relatório traz as 2–4 perguntas de maior retorno (≈ 45 no lote). Checagem cruzada:
  nenhuma citação de um relatório veio de outro capítulo (os agentes dividiram o scratchpad). **Fora de voz, apontado
  pelos detectores e ainda não conferido**: contagens sobre o próprio livro (02 "cinco lugares" × tabela de nove;
  06 "quatro linhas" × painel; 08 "dez itens" × onze; 09 "vinte e sete specs" × 28; 11 "três perguntas" × duas;
  15 "três palavras" × duas); 12 painel da L346 termina num "Nunca" vazio (`end:` corta); 04 L119 × L327–328 sobre o
  Cursor; 07 "sprint 2"/`<pessoa>` × painel v0.5.9; 08 RN-ENR-006 na tabela errada; 09 "meses depois" × julho;
  02 runbook virou `<host>`. **Próximo**: o fundador revê os relatórios e corrige com outro modelo, numa sessão nova;
  pela ordem do lote, perguntas (formato D8) antes de qualquer reescrita. **Pendência registrada** (pedido do
  fundador, 14/10): analisar esses achados e, se for o caso, corrigir — Paperclip **WHI-125** (`todo`).
- **15/10/2026 — WHI-125, passo 1: os achados fora de voz conferidos na fonte e corrigidos** (branch
  `revisao-voz-lote-2`, "vamos começar" do fundador em 14/10). Dos 32 itens que os quinze relatórios apontaram fora
  da voz, **27 se confirmaram e foram corrigidos**, nenhum sem abrir a fonte (kit na tag, `assets/des/`, clone do
  serviço, `.specs/`): as seis contagens sobre o próprio livro (02 sete lugares; 06 quatro regras; 08 onze itens, com
  "campos inferidos" na lista; 09 vinte e sete specs **datadas** em setembro de 2026, hoje são 28; 11 duas perguntas e
  uma conta, igual à figura e à legenda; 15 duas palavras em três sentidos); três painéis que cortavam o que a prosa
  comentava (12 `trace-finder` até o fim, com o "Nunca"; 12 runbook até "By pattern"; 02 `AGENTS.root.md` até a ordem
  padrão); prosa envelhecida pelo bump (04 Cursor nega antes de escrever; 07 dono é papel e datas são absolutas, no
  texto e na caixa lab-05); atribuição errada (12 "guardas do agente" eram lições do serviço real; 06 caixa
  Honestidade trocava o revisor pelo teste do consumidor; 08 "card real" era card do laboratório; 08 regra da
  entrada não confiável não estava nos painéis; 02 "registrar, não consertar" não está na fonte; 16 remissão à abertura
  que a abertura não faz); datas (09 "meses depois" eram um dia: STATUS 19/07, plano 20/07, repositório nascido em
  18/07); 12 ordem dos identificadores igual ao painel; 11 "uma pergunta por alarme" × procedimento; 11 achado de zero
  séries está na tabela, fora do painel, e o relatório não traz comando; 11 fixture "inventada" coincide em ordem de
  grandeza com o caso 3; 14 "duas coisas… a outra" eram três, regência de "ser dono", §4 × §8 com dois repositórios;
  09 grafia "falso-verde"; 02 cartão `docs/generated/` com crase dentro de code span. **Ferramenta**:
  `tools/sanitize-des.py` passa a nomear na árvore os arquivos que o manifesto cita (o runbook saía como `<host>` em
  `docs.tree.txt`); só a árvore foi regerada (`--only docs/`). Gates: `make check`, `make print pdf`, `check-forma`
  em zero. **Ficam para depois** (5): 07 "o único mecanismo deste capítulo que o laboratório não tem" (contagem
  sobre o capítulo, revisor); 14 "ainda 'a definir' em parte do primeiro" (caso 37, `evidence-checker`); 80 l. 14–15,
  18–19, 56–57 e 84–86 (opinião sem fonte na entrevista-bio e texto do rascunho externo — perguntas ao fundador);
  07 prosa dentro da caixa svc-07 (decisão do autor); a rampa do laboratório promete `error` em 2026-10-01 e a tag
  pinada ainda está em `warn` (pergunta para o bump do kit). "falso verde" no cap. 10 (aprovado) ficou como está.
  **Próximo**: passo 2 — perguntas D8 ao fundador a partir dos relatórios, começando por 16 e 02 (nota 5).
- **15/10/2026 — WHI-125, passo 2 iniciado: perguntas 1–7 (caps. 16 e 02) em
  `docs/autorizacoes/perguntas-lote-2.md`**, formato D8, PDF em `build/perguntas-lote-2.pdf` (`tools/perguntas-pdf.sh`).
  Antes delas, uma **decisão prévia (D13)** que vale para sete capítulos: "A cena é composta" abre 01–06 e 08 — cena
  do fundador em cada um, aviso único no cap. 00, ou misto. Cap. 16: a V8 (19/09) tem material que o capítulo não usa;
   "fizemos a pergunta de riscar os nomes… Fica" é veredito sem cena e sem registro de exercício (pergunta 1; o
   fato do git está corrigido no bullet seguinte); aposta datada que o livro cobra do leitor e não faz (2);
  cauda da frase-regra e o receio da V8 fora do fecho (3). Cap. 02: cena de abertura (4), os três números redondos do
  §4 (5), "só mais um wiki" e "uma hora" sem quem (6), a casa que ele defende (7, opcional). **Próximo**: respostas do
  fundador (verbatim em `entrevista-voz.md`, Bloco J); depois, perguntas dos outros treze capítulos no mesmo arquivo,
  na ordem da densidade (14, 08, 15, 05, 80, 12, 13, 06, 11, 09, 03, 04, 07); reescrita só depois das respostas.
- **15/10/2026 — WHI-125, passo 2: propostas de resposta enviadas ao fundador por outro canal**:
  `docs/autorizacoes/perguntas-lote-2-propostas.md` (PDF `build/perguntas-lote-2-propostas.pdf`, 7 pp) traz, para a D13 e
  as perguntas 1–7, o trecho do livro como está, o porquê e **uma proposta de resposta na voz dele, escrita pelo editor a
  partir do registrado** (entrevista de bio, entrevista de voz, vault: agente financeiro do Paperclip de 07–08/2026,
  sincronização do second brain de 01/08, revisão dos sete agentes de 01/08; git do livro, do kit e do serviço real).
  **Nada ali é fala do fundador**: só o que ele disser entra no Bloco J; o arquivo diz isso no cabeçalho e marca com
  [colchetes] o que só ele sabe. **Correção de fato (pergunta 1)**: *harness engineering* está no cap. 02 §2 desde
  09/09/2026 (`84bbdea`), com [Hashimoto, 2026], e no Fecho; a versão da manhã dizia que tinha saído no mesmo dia — o
  grep não viu a quebra de linha entre as duas palavras (lição: `-S` do git e grep por palavra, não por frase). Medido
  para a pergunta 5: contexto do serviço real 153 → 165 linhas (18/07 → hoje), template do kit 51 → 55, `AGENTS.md` do
  livro 52 → 126 (29/08 → hoje); nenhum arquivo cortado de 200 para 20. **Próximo**: respostas dele (verbatim, Bloco J);
  depois, perguntas dos outros treze capítulos; reescrita só depois.
- **24/10/2026 — WHI-125, passo 2: primeira resposta do fundador (pergunta 7, cap. 02) registrada verbatim** em
  `docs/autorizacoes/entrevista-voz.md` › **Bloco J** (a letra H já existia — D4–D5 de 20/09; os ponteiros "Bloco H" de
  15/10 foram corrigidos para J aqui, nas perguntas e nas propostas). Ele defende REPO, VAULT **e ORG**; a mais difícil é
  a ORG ("canônica… não poder ter conflito com outras da ORG… governança do que entra"); REPO e VAULT são as mais fáceis
  e entregam valor mais rápido; GERADO "para não termos dúvidas", com ferramentas determinísticas. **Derruba a proposta
  do editor (VAULT) e contradiz o cap. 02 §8** ("a menor e a mais fácil de esquecer"): a §8 cresce com o juízo dele, o
  §9 começa por REPO e VAULT, a §7 ganha a razão (dúvida zero → determinístico). Nada aplicado ao texto. **Pendente**:
  D13 e perguntas 1–6; 7b respondida no mesmo dia ("se algo aplicado a tudo, ou a um conjunto de repositórios já é um forte indício de
  ir para ORG"; ele nota que já está escrito — está, no §2 e no §3; a palavra que o §8 ganha é *aplicado*). **D14 (mesmo dia)**: ele pediu a crítica do editor sobre como
  distinguir ORG e a adotou inteira ("faço dela minhas. Concordo 100%"): alcance é sinal, não critério; a regra do §2
  vira **duas perguntas na ordem** (quem quebra se mudar → REPO/VAULT/GERADO; quem pode tirar → REPO ou ORG), o §8 cresce
  com a razão da governança (custo em autonomia, conflito binário) e perde "quase nunca muda"; legenda da figura
  `quatro-casas.png`, frase da parede (§3/§10) e "Quatro casas, uma pergunta" (§10) a decidir na reescrita; exemplos
  AWS/GitHub só com fonte. A crítica é texto do editor adotado: entra como ideia, nunca entre aspas como fala dele. Depois, perguntas dos outros treze
  capítulos; reescrita do cap. 02 só com D13 e 4–6 respondidas.
- **Next step (plano v2, AD-037)**: lombada para **306 pp** (contagem de 11/09, depois do apêndice C); seguir `.specs/plans/2026-09-09-plano-v2-ondas.md` — **Ondas 2 e 3 fechadas** (Fecho em `cc06602`);
  **Ondas 4 e 5 fechadas** (kit `kit--v0.5.2`; livro no bump); em curso: **Onda 1** (caps. 13, 14 e 15 ✅ 10/09; apêndices A ✅ 10/09, B ✅ 11/09 (`562a3aa`) D ✅ 11/09 (`4e0d59d`) e C ✅ 11/09 (`f0f3ece`); faltam os apêndices E–H) conforme as revisões do GPT chegarem em `~/…/cercando-a-ia_versaoGPT/review/capituloNN_GPT.md` — mesmo ciclo dos pareceres `2026-09-10-revisao-externa-gpt-cap-13.md` e `-cap-14.md` (contra-verificar na fonte → parecer → "siga" do fundador → aplicar → `book-reviewer` → registros) — a **Onda 6** (passada tipográfica, lombada para a contagem final, caps. 3/4/7 acima do limite) só começa com o texto congelado, portanto depois da Onda 1; Onda 1 (caps.
  13–15 e apêndices) conforme as revisões do GPT chegarem; Onda 3 (Fecho) depois da 2; Onda 4 (kit v0.5.2, issues
  #1–#9 + CI) depois do último parecer; Onda 5 (bump); Onda 6 (M6b: passada tipográfica, lombada para a contagem
  final, coluna "Caps." das fichas, `leitor-teste` da feature 010) só com o texto congelado; Onda 7 = fundador.
- **Reforma do apêndice E** ✅ 03/09 (AD-021): spec 094 v2, leitor-teste v2 (perguntas em 1–2 min; 4/5), evidence-checker,
  revisor rodada 2 **PASS** com reverificação; 10 pp reais; `status: approved`. Lateral registrada para a passada
  tipográfica (M6b): no cap. 4, a linha 14 do `protect-paths.sh` (141 colunas) sai cortada fora da moldura na p. 59 —
  `check-code-width.py:13` isenta blocos `text`.
- **Registro do verificador**: `validate_state.py` → validate_state: 0 error(s) across [000-o-codigo-ficou-barato, 001-fundacao-antes-do-agente, 002-onde-cada-coisa-vive, 00. O gate do tlc junta
  todas as linhas `**Result**:` de um `validation.md` e qualquer PASS vence — um reprovado numa rodada posterior não
  derruba o veredito lido; a rodada mais recente de cada arquivo é a que vale, e está escrita por extenso.
- **Bloqueiam a publicação (decisões do fundador)**: **M6b** a passada tipográfica (6 páginas com mais de 44 % da
  mancha vazia e 20 entre 56 % e 72 % em 07/09, 277 pp, todas por caixa ou painel que não pode quebrar — a lateral da p. 59 fechou
  em 05/09 com `overflow-wrap` — deixar esses blocos
  partirem é decisão editorial, e o `print.css` já desenha as bordas de bloco partido); **M6** anexar os registros
  de autorização (não bloqueia a abertura do harness: o material do cliente não vai); **M7** ISBN e conta KDP, o
  reinício da linha `publico` com a identidade nova (repositório novo) e a visibilidade do harness no dia — a URL do
  catálogo, a licença e o guia estão feitos (AD-024); lombada
  recalculada para 277 pp (07/09) antes da capa impressa. Capa, contracapa e
  o snapshot limpo (`publico`, `tools/snapshot-publico.sh`) estão feitos; o repositório de publicação é
  `cercando-a-ia-harness` (o snapshot público; privado até o lançamento — AD-024).
- **Gates novos desta sessão**: carimbo obrigatório no `inject.py`; `tools/bibliografia.py` (bibliografia gerada e
  contagens do H conferidas no `make inject`); isenção única e nominal no hook de nomes; `check-commit.sh` vê `-n`.
- **Lições**: L-011 a L-032 (L-030 gate sem mutante; L-031 conferir no artefato; L-032 reformatação em massa quebra metadado; L-033 regex de limpeza com count=0; L-034 contra-verificar também o remédio) (L-028, 07/09: garantia de ferramenta se prova rodando a ferramenta na versão em uso; L-029, 08/09: regex de identificador precisa de fronteira que exclua decimal e letra). Registradas em 05/09 pelo script do tlc: L-020 (gate que declara não cobrir uma forma é onde
  a lição reincide — o cut escondido nos blocos inline) e L-021 (sensor que mede o próprio processo mente em silêncio — o
  placar de rodadas do cap. 10; nenhum gate lê captura velha). Candidatas até reincidirem numa segunda feature.
- **CI**: verde em 03/09 (run 33754289531, 2 min) — a primeira vez em pelo menos 30 runs. Quatro dívidas do workflow
  fechadas no mesmo dia: token do kit (público, dispensa), `mkdir` de `tools/bin` e `.private`, `cd` do npm vazando
  para as linhas seguintes, e `poppler-utils` + `imagemagick` + `pillow` ausentes. A tag do kit vem do `book.yaml`.
- **Branch**: main (livro); main (kit, tag `kit--v0.5.3`, público)
- **Roadmap**: `docs/roadmap.md` (M5 ✅ 03/09; M6/M6b dependem do fundador)
- **02/11/2026 — WHI-125, passo 2: lote 2 (caps. 16 e 02) fechado em perguntas, na sessão do Claude Code** (verbatim
  em `entrevista-voz.md` › Bloco J, `aprovado=2026-11-02`). **D13**: misto — cena do fundador nos caps. 01 (V6), 02
  (pergunta 4) e 06 (NFC-e, confirmação pendente na entrevista do cap. 06); "A cena é composta" sai dos sete; caps.
  03, 04, 05 e 08 ficam com a cena composta sem a frase. **Cap. 02**: abertura = agente financeiro da Whitebeard,
  01/08/2026, valor em aberto lido como inadimplência quando era atraso de entrega nosso, percebido por ele lendo o
  relatório (4); fato no VAULT (ficha do cliente) e mecanismo no REPO (`recebiveis_condicionados_a_entrega` antes do
  teste de data) — conferido no vault, e foi o que aconteceu (4b); **D15**: o `AGENTS.md` deste livro vira índice +
  `.claude/rules/*.md` com `paths:`; o texto diz o fato (linhas antes/depois) e a fonte da documentação, "manter o
  contexto" só com captura do `/context`, "seguir mais rigorosamente" só como hipótese nomeada; os três números
  redondos saem (5); §6 ganha a réplica dele ("não é que ninguém lê; o agente vai precisar ler de algum lugar"), em
  primeira pessoa, **sem atribuição organizacional** (regra de 30/08 da bio: nem "a maior fintech"); §9 usa os sete
  agentes do Paperclip (um dia, três fatos defasados) e "uma hora" sai (6, 6b). **Cap. 16**: "fizemos a pergunta"
  fica como reflexão (registro `.specs/plans/2026-09-09-fundamentacao-harness-loop.md`) e ganha a prova do "Fica"
  (dois nomes, duas páginas) (1); a definição dele ("tudo que não for o modelo é harness; o próprio Claude Code é
  um") entra no Fecho › "Sem os nomes", em primeira pessoa, ao lado da operacional do cap. 02 (1b, lugar decidido
  pelo editor; conferir verbete do 96); aposta = contexto canônico cai primeiro, placa vs catraca segundo, régua =
  placar do cap. 10, quem mede = ele, **data 30/09/2027** (escolhida pelo editor a pedido dele); "por hábito" e "não
  medi" saem; no lugar, o git: [corrigido em 12/11: o livro alterna Fable e Opus desde setembro; a "troca em outubro" saiu de um `git log` truncado pelo rtk, L-077] troca de modelo em outubro (Opus 5 → Opus 5.5 12/10 → Fable 5.1 15/10), cerco
  mantido, rodada do detector 14/10 e 27 correções 15/10, sem "melhorou" (2, 2b); última frase do livro termina em
  "resultado.", cauda sai; o receio entra com a origem dele — curso gratuito para recém-formados, ex-alunos sem base
  para criticar a saída; o caso de pessoa privada só entra sem a relação com ele e sem o detalhe (regra no Bloco J); "mais burras, entre
  aspas" é fala dele; cap. 80 não menciona o curso (uma linha lá) (3). **Próximo**: (a) D15 como tarefa própria
  (passo 3): quebrar o `AGENTS.md`, contar linhas, capturar `/context`, `make saidas` (cap. 03 l. 186 injeta a
  captura dos Gotchas), `make harness-check`; (b) reescrita dos caps. 16 e 02 pela ordem do lote (`check-voz
  --invariantes` → `make check` → `leitor-teste` → `detector-de-voz` → `book-reviewer` → `make all`); (c) perguntas
  dos outros treze (14, 08, 15, 05, 80, 12, 13, 06, 11, 09, 03, 04, 07). Branch `revisao-voz-lote-2`.
- **07/11/2026 — WHI-125, passo 2: critério da alternância de modelos (2b, cap. 16) do fundador, verbatim no Bloco J**
  (`aprovado=2026-11-07`): "quanto mais a atividade depende de script e menos de interpretação, mais barato o modelo;
  medir custo por atividade concluída, não por requisição". Ele perguntou onde caberia como voz dele; recomendação
  confirmada: cap. 16, ao lado da aposta, em primeira pessoa, como opinião com dono, nunca como medição (cap. 11 não
  tem caso de custo de agente); fato de classe A no repositório — `.claude/agents/` com dois agentes em `opus`
  (revisor, detector) e dois em `sonnet` (evidence-checker, leitor-teste; este é interpretação, ressalva no texto) e
  o risco do roadmap "relançar com `sonnet`". Secundários: caps. 15 e 03, nos lotes deles. **Próximo**: inalterado
  (D15 → reescrita 16 e 02 → perguntas dos treze).
- **12/11/2026 — AD-056: e-book com menos código** (decisão do fundador: só o EPUB, redirecionamento para o GitHub).
  Painel de código ou de terminal com mais de 8 linhas e fonte pública vira link no EPUB; impresso igual. 43 viram
  link, 27 ficam (12 curtos, 15 do serviço real). Gate novo no `make check`. **Depende do fundador**: aplicar as
  regras do nginx de `docs/ebook-links.md` em whitebeard.dev. Próximo passo do lote inalterado.
- **12/11/2026 — WHI-125, passo 3 (D15): o `AGENTS.md` deste livro virou índice.** Os 21 gotchas foram para seis
  arquivos em `.claude/rules/` com `paths:` (`paineis`, `forma`, `voz`, `evidencia`, `kit-e-capturas`, `specs`), sem
  reescrita; o processo do lote de voz foi para `voz.md`; o índice tem uma tabela "ao tocar em → leia", porque Codex e
  Cursor não leem `.claude/rules/`. Conferido por script: nenhuma linha perdida, o resto do arquivo igual. **Medido
  (palavras carregadas por sessão, `AGENTS.md` + `CLAUDE.md` + rules casadas):** antes 2 809 em toda sessão (130
  linhas); depois 1 468 numa sessão que não toca `book/` nem `.specs/` (85 linhas) e 2 880 numa sessão que edita um
  capítulo (índice + quatro rules) — **editar capítulo não ficou mais barato**, ficou 71 palavras mais caro (cabeçalhos
  e tabela). O cap. 02 diz isso assim; "manter o contexto" só com a captura do `/context` antes e depois (tokens),
  que é comando interativo e fica com o fundador; "seguir mais rigorosamente" só como hipótese nomeada. A captura
  `livro-agents-md-gotchas.txt` do cap. 03 passou a ler `git show b8827ec:AGENTS.md` (a revisão de 09/09 que ela já
  mostrava; conteúdo idêntico, só a linha do comando mudou), porque o `AGENTS.md` do `HEAD` não tem mais a seção;
  `make saidas` inteiro **não** foi rodado (recarimbaria capturas de capítulos aprovados). Gates: `make check`,
  `make harness-check`, `make all validate` exit 0; epubcheck 0/0/0; 316 pp. **Próximo**: reescrita dos caps. 16 e
  02 pela ordem do lote.
- **12/11/2026 — WHI-125, passo 4: caps. 16 e 02 reescritos pela ordem do lote (AD-055).** Reescrita com o Bloco J
  (`check-voz --invariantes` só com as diferenças intencionais) → `make check` → `leitor-teste` (16: 3/5 entendi, 2/5
  replico; 02: 4/5 e 3/5) → `detector-de-voz` rodada 2 (16: 31 → 30 achados, altos 14 → 4, nota 5 → 3; 02: 103 → 75,
  altos 39 → 12, nota 5 → 3) → passada só de corte → `book-reviewer` (16 rodada 6, reprovado por um bloqueante; 02
  rodada 7, PASS WITH FIXES) → correções → reverificação. **Cap. 02 `approved` e em `docs/voz-revisados.txt`**:
  abertura com a cena do agente financeiro (01/08), duas perguntas da D14, D15 no §4 com o painel do índice e os
  números contados, réplica do "é só mais um wiki", §8 com a fala dele separada da D14, caso 45 novo (oito agentes,
  seis fatos defasados), figura `quatro-casas` com a segunda pergunta no nó ORG, §10 removido. **Cap. 16
  `in-review`**: texto PASS WITH FIXES; fica só pelo AC 9 (≈ 5 pp contra 3). **Erros achados pelo revisor e
  corrigidos**: a cronologia dos modelos (o registro do editor de 02/11 saiu de `git log` truncado pelo rtk — o livro
  alterna Fable e Opus desde setembro; Bloco J e esta STATE anotados) e o `lessons.py add` do tlc, que podou 73 lições
  (restauradas da `HEAD`; L-077 à mão). `make all validate` 0, epubcheck 0/0/0, 318 pp, `harness-check` 0,
  `validate_state` 0. **Depende do fundador**: (1) teto de páginas do cap. 16 (5 pp ou corte); (2) perguntas do
  detector, cap. 16 — que problema concreto apareceu ao alternar modelos; recém-formado (3b) entra ou não; (3)
  perguntas do detector, cap. 02 — modelo novo que não resolveu erro de contexto (§1); algo só no `CLAUDE.md` global
  que fez falta (caixa técnica); arquivo gerado editado à mão (§7). **Pendências do editor**: republicar o snapshot
  depois do merge (o cap. 02 aponta `.claude/rules/` no harness público, que ainda não as tem); cap. 03 l. 199 diz
  que o Claude Code "não lê `AGENTS.md`" e a documentação de 12/11/2026 diz que lê quando não há `CLAUDE.md` (lote do
  cap. 03); linha do curso no cap. 80 (lote do 80). **Próximo**: perguntas D8 dos outros treze.
- **13/11/2026 — WHI-125, passo 4 (continuação): respostas do fundador, rodadas novas no Fable 5.2, cap. 16
  aprovado.** Respostas dele em 12/11: aceita cinco páginas no cap. 16 (AC 9 da spec emendado); pede nova revisão,
  agora com o Fable 5.2; a imagem do recém-formado fica a critério do editor (entrou sem a relação com ele e sem o
  detalhe); as pendências do editor são para resolver; e as três passagens do cap. 02 que pediam um caso dele são para
  escrever "como se fosse eu", a partir do que o repositório registra. Essas três passagens (seções 1, 2 e 7) são
  **texto de editor sob delegação, não fala dele**: estão no Bloco J, itens 4, 6 e 7, não vão para o arquivo de
  verbatim, e ele pode trocá-las ao ler. **Rodadas, todas em sub-agente de contexto limpo que declarou
  `claude-fable-5-2`**: `detector-de-voz` rodadas 3 e 4 (nota 3 de 5 nos dois capítulos); `book-reviewer` no cap. 16,
  rodada 7, PASS WITH FIXES; no cap. 02, rodada 8, **reprovado por quatro bloqueantes**, e rodada 9, PASS WITH FIXES
  sem bloqueante. **Os quatro bloqueantes eram meus**: três fatos nas passagens em primeira pessoa, escritos a partir
  de lição e de regra em vez do git (a nota de 19/09 estava num plano, e não em duas sessões seguidas; o aviso dele
  dizia que tinha resolvido por outro canal; eram onze capítulos com a versão errada no título, e não dezesseis
  arquivos), e o teto de 18 páginas da spec, que eu não tinha medido antes de pedir a revisão. Correção: fatos
  refeitos contra `git show` e `git grep` sem filtro, comandos no Bloco J (7); quatro cortes registrados em `tasks.md`
  (4 590 palavras, 17,91 pp); L-078; a regra dos painéis agora diz "11 capítulos". **Laterais resolvidos**: caps. 03
  (l. 199) e 14 (l. 75 e passo 1 do "Você consegue") dizem o que a página do Claude Code diz em 2026 — por padrão ele
  só lê o `AGENTS.md` sozinho quando não há `CLAUDE.md`; cap. 80 ganhou a linha do curso gratuito (PASS); remissão de
  "egresso" no glossário passou a (1, 15); o guia do leitor deixou de dizer quantas páginas o fecho tem. **Cap. 16**:
  `approved` e em `docs/voz-revisados.txt`, num segundo commit, porque a frase "o Fable 5.2 em novembro" só fica
  verdadeira quando existe um commit que o diga na mensagem (condição C-1 da rodada 7); no PDF ele ocupa as páginas
  242 a 245. Gates: `make check`, `make all validate`, `make harness-check` exit 0; epubcheck sem erro nem aviso;
  `check-forma` 0 erro; 320 pp; `validate_spec` 0 nas duas features. **Depende do fundador**: ler as três passagens do
  cap. 02 e confirmar o aviso de 21/09; perguntas do detector — cap. 02: quem achou o cabeçalho errado e se a troca de
  modelo pesou; se continua usando o filtro; se já viu regra de ORG travar um time (a seção 8 só tem raciocínio); quem
  viu a versão errada no título; onde mora o caso 45. Cap. 16: que problema concreto apareceu ao alternar modelos; se
  o leitor-teste está no modelo menor de propósito; por que só duas linhas da tabela têm dono e data. A folga do cap.
  02 é de umas trinta palavras: resposta que entrar se paga com corte. **Pendências do editor**: registro no sistema
  de tarefas (o acesso à chave foi negado nesta sessão; o texto do cartão foi entregue ao fundador); snapshot público.
  **Próximo**: perguntas D8 dos outros treze, quando ele pedir.
