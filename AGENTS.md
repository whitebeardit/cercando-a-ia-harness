# cercando-a-ia — o livro "Cercando a IA" (Whitebeard)

Contexto canônico deste repositório, lido por qualquer agente e pelo tlc-spec-driven. O repo é construído com o método que
o livro ensina: cada capítulo é uma feature em `.specs/`, tem Definition of Ready, gates em script e revisor independente.

## Comandos
- Checks (rápido, ≈ 5 s): `make check` — inject `--check`, evidência, palavras proibidas, nomes/identificadores, largura de código, links
- Um capítulo em HTML (≈ 3 s): `make chapter N=02`
- Tudo (EPUB + HTML + DOCX + PDF de impressão, ≈ 90 s): `make all` · só e-book: `make epub` · validar: `make validate` (epubcheck + pdffonts)
- Trechos do serviço real (sanitizados): `make des-sync` — regera `assets/des/` a partir de `book.yaml › des.ref` via `tools/sanitize-des.py`
- Estatísticas (páginas estimadas por capítulo): `make stats`
- Marcas de texto de máquina, todos os arquivos (não falha): `make voz` · achados de um capítulo: `python3 tools/check-voz.py --achados book/NN-*.md`
- Gate de forma no artefato renderizado (roda dentro do `make pdf`): `python3 tools/check-forma.py`
- O que roda sem o texto (harness público): `make harness-check` — capturas, sintaxe, catálogo e permissões, paridade Codex, hook de nomes

## Definição de pronto de um capítulo
`validate_spec.py` da feature exit 0 · `make check` exit 0 · `.specs/features/<cap>/validation.md` com PASS do `book-reviewer`
(front matter `reviewer` ≠ `author`) · `make all` exit 0 · epubcheck 0 erros. Sem isso o capítulo fica `status: draft`.

## Gotchas
- Kindle não renderiza mermaid nem cor semântica: figuras estáticas em `assets/figuras/` (SVG impresso, PNG Kindle); tabelas com ≥ 5 colunas viram lista no EPUB (`wide-tables.lua`).
- Figuras: diagrama nasce de `.mmd` (tema neutro, P&B, `mmdc --scale 3`); ilustração gerada por IA só entra vetorizada (`node tools/trace-figure.mjs`), sem texto dentro da imagem e com proveniência em `assets/figuras/README.md`. PNG ≥ 1650 px (300 DPI em 5,5"); o PDF troca `.png` → `.svg` (`print-svg.lua`). Gate: `tools/check-figures.py`.
- Código NUNCA é digitado à mão: só por diretiva `<!-- snip: kit:… -->` (lido em `kit.ref`) ou `<!-- snip: des:… -->` (só de `assets/des/`, já sanitizado). Linhas ≤ 88 colunas.
- Documento Markdown injetado (AGENTS.md, spec, tasks, validation, skills, agentes): use `| render: doc` — vira painel `.documento` renderizado (títulos viram rótulos, front matter vira bloco yaml, tabelas reais). Deixe cru (sem `render`) só o trecho em que a sintaxe é a lição — a linha `@AGENTS.md`, um cabeçalho `paths:` isolado — e renderize o corpo num segundo painel; o painel renderizado já mostra front matter como bloco YAML (07/09/2026: nenhum documento Markdown inteiro sai cru — antes, o esqueleto do `AGENTS.md` e duas rules saíam crus).
- **Um painel, um registro** (21/09/2026, AD-055, segunda leitura do fundador na §3 do cap. 10): front matter e prosa do arquivo não dividem recorte. Front matter sai sozinho, porque `render: doc` já o entrega como bloco de código, e esse bloco é o sinal de "isto é o arquivo"; instrução, lista e formato vêm cada um no seu `start:`/`end:`. Antes do primeiro painel, o conceito do arquivo (o que é, quantas linhas, de que partes é feito); antes de cada painel, o que é aquele trecho, nunca que ele existe ("o arquivo começa assim" reprova); depois do painel, prosa que **não** o repete, senão o leitor perde a fronteira. O que não couber ganha ponteiro para o anexo. Regra e razão no guia › Documentos injetados; gate B do `book-reviewer`.
- Diretiva `snip`: os campos são separados por `|`, então a regex de `start:`/`end:` **não pode conter `|`** — para ancorar numa linha de tabela use `^..CANC-04` em vez de `^\| CANC-04`. Blocos > 25 linhas quebram entre páginas (`.longo`); mantenha trechos ≤ 25 linhas. Um painel curto que deixa meia página em branco pode receber `| longo: yes` para poder quebrar.
- Trechos do serviço real entram apenas via `make des-sync` → `assets/des/`; o clone do serviço nunca é lido direto pelo texto.
- `book.yaml › kit.path` e `des.path` são **ponteiros** para arquivos de uma linha em `.private/` (gitignorado), ou a
  variável `KIT_PATH`. Caminho absoluto da máquina nunca entra no git: o primeiro commit deste repositório versionou o
  caminho do clone de um cliente, e por isso o repositório público nasce de snapshot limpo (ver `README.md`).
- Hifenização pt-BR no Chrome headless não é garantida: `print.css` usa `text-align: left`; revisar viúvas/órfãs no PDF.
- `make print` só regenera o HTML paginável; para inspecionar páginas rode `make pdf` (ou `make print pdf`) — checar forma num PDF velho dá falso "sem defeito". **Rode `make pdf` depois de toda edição de prosa**, não só ao fechar o capítulo: em 21/09/2026 o impresso passou dois commits com 578 páginas em itálico porque ninguém o gerou (L-070).
- **Cerca de caixa não sobrevive a reenrolamento de parágrafo.** Um laço que reembrulha parágrafos parte `::: {.epigrafe}` (o bloco tem linha em branco dentro) e multiplica a abertura: aconteceu em 09/09 colando cercas no texto e em 21/09 deixando quatro aberturas para um fechamento, o que fez o pandoc engolir o livro inteiro dentro da div. `tools/check-cercas.py` agora conta por pilha e reprova os dois casos; ao reembrulhar prosa, **pule qualquer bloco que contenha `:::`**.
- `validate_state.py` do tlc lê a palavra `FAIL` em **qualquer** lugar do `validation.md` como veredito e acusa `unfilled`:
  num registro histórico de rodada anterior, escreva o resultado por extenso ("reprovado, acima do limite").
- **Nunca escreva a ref do kit no `title:` de um painel**: o `inject.py` a carimba sozinho a partir de `book.yaml`, e
  título escrito à mão vira mentira de procedência no próximo bump (aconteceu: 16 arquivos diziam `kit--v0.4.0`
  enquanto injetavam de v0.5.0). A função `titulo()` põe a tag em code span para o `--` não virar travessão na
  impressão — sem isso, quem copia o título pede ao git uma tag que não existe.
- **Todo título de painel começa pela origem**: `kit` ou `laboratório` (material do kit, MIT), `este livro` (captura
  ou arquivo deste repositório, MIT) ou `serviço real` (trecho sanitizado, só leitura). É o que o apêndice H (H.4)
  ensina o leitor a ler para saber a licença; o `inject.py` reprova título sem um desses prefixos (13/09/2026, AD-048).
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
- `pandoc` está em `~/.local/bin` (sem sudo); `epubcheck.jar` em `tools/bin/`; Chrome do sistema é usado pelo `print-pdf.mjs`.
- Saídas reais do laboratório (`assets/saidas/lab-*.txt`, `enrichment-lab-tree.txt`) nascem de `make saidas`, que roda o laboratório Node/TS de verdade (`git archive` do kit em `kit.ref` + `npm ci` + `jest --ci`): exige Node ≥ 22 e rede na primeira vez; sem Node o script pula e mantém as saídas commitadas. Nunca edite `assets/saidas/` à mão.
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
- **Referência dinâmica envelhece para a frente**: o `evidence-checker` confirma a frase citada, mas a fonte pode ter publicado depois — a atualização da METR (fev/2026) e a auto memory na própria página do Claude Code já citada passaram pela conferência de agosto e só apareceram numa revisão externa em 06/09/2026. Antes de fechar uma edição, procure o que cada fonte de classe B/C publicou depois da data citada.
- **Garantia "da plataforma" só entra lida na plataforma, com data**: em 30/08 o cap. 1 atribuiu o bloqueio do merge à proteção de branch sem conferir; em 06/09 a API mostrou a `main` do serviço real sem proteção nenhuma (só a regra de organização contra apagar branch). Proteção de branch, política gerenciada e ruleset não estão em arquivo do repositório — a evidência é a saída da API, sanitizada e datada.

## Onde estão as regras
- Política de evidência (classes A/B/C/D, sanitização, números): `docs/politica-de-evidencia.md`
- Guia de estilo (voz, caixas, palavras proibidas, forma Kindle/impresso): `docs/guia-de-estilo.md`
- Definition of Ready de capítulo: `docs/definition-of-ready-capitulo.md` (aplicada pela skill `chapter-intake`)
- Mapa do serviço real → capítulos e status de sanitização: `docs/mapa-des-livro.md`
- Autorizações de clientes e números aprovados: `docs/autorizacoes/` (única pasta onde nomes reais podem aparecer)
- Specs, tasks, validação e lições: `.specs/` (tlc-spec-driven © Tech Leads Club, CC-BY-4.0)

## Processo (por capítulo)
`chapter-intake` (DoR; para se faltar algo) → `specify feature NN-slug` → gate do autor → tasks → escrita só com diretivas
→ `make check` → `leitor-teste` em sub-agente (persona de leitor mínimo; devolve achados de clareza e replicabilidade em `leitor-teste.md`, nunca texto) → `detector-de-voz` em sub-agente (texto de máquina; achados em `leitor-teste-voz.md`, nunca texto) → correções do autor → `book-reviewer` em sub-agente (contexto limpo) → `validation.md` → gate do autor → `make all` → commit.
Dimensionamento tlc: capítulo novo = Large (Design com o mapa de casos); revisão de capítulo existente = Medium.

**Lote de revisão de voz (AD-055)** tem ordem própria, e ela começa pela leitura: `detector-de-voz` no capítulo
**como está** → **perguntas ao autor escritas a partir do relatório dele** (formato da D8: trecho como está hoje →
por que ainda pede algo → a pergunta) → respostas verbatim em `docs/autorizacoes/entrevista-voz.md` → reescrita →
`make check` → `leitor-teste` → `detector-de-voz` de novo → correções → `book-reviewer` → `validation.md` →
`make all` → commit. O detector vem **antes da pergunta**, não só antes da reescrita: no cap. 01 (27/09/2026) duas
das três perguntas de maior retorno que ele apontou não estavam nas seis que eu tinha escrito sem ele (L-074).

## Testes (o tlc lê isto para montar a Test Coverage Matrix)
| Camada | Tipo | Expectativa | Local | Comando |
|---|---|---|---|---|
| Evidência (caixas `.caso-real`) | script | classe, fonte, sanitização; número só com `aprovado=` | `book/*.md` | `python3 tools/check-evidence.py` |
| Voz e forma | script | zero palavras proibidas; sem ```mermaid no texto | `book/*.md` | `python3 tools/check-forbidden-words.py` |
| Voz de apêndice | script | remissões ≤ 6/mil e ≤ 1 por parágrafo; frase ≤ 40 palavras, média ≤ 20; ≤ 1 par de travessões; sem escrituração da produção (guia › Apêndice) | `book/9*.md` (A–D; E–H na Onda 1) | `python3 tools/check-apendice.py` |
| Voz de capítulo | script | marcas de texto de máquina: travessão ≤ 6/mil e ≤ 1 par por frase; `—`+`:`+`;` ≤ 25/mil; antítese corretiva e anúncio numerado ≤ 1/mil; ≤ 5 fechos curtos; ", e" em ≤ 25 % das frases; dois-pontos de revelação em ≤ 10 %; revelação em aposto (", que é") ≤ 3/mil; ≤ 1 rótulo em negrito abrindo parágrafo; negrito decorativo no meio da frase ≤ 1/mil; metadiscurso ("repare no que", "vale notar", "em outras palavras") ≤ 0,5/mil; ≤ 3 pares de frases curtas; frases acima de 40 palavras ≤ 8 %; piso de variação de frase (dp ÷ média: erro abaixo de 0,40, aviso abaixo de 0,45); moldes repetidos (guia › Marcas de texto de máquina). Catraca: só barra quem está em `docs/voz-revisados.txt` | `book/*.md` (caixas `.caso-real` fora) | `python3 tools/check-voz.py` · mutantes: `--selftest` no `make harness-check` |
| Identificadores | script + hook | zero nomes da blocklist, contas AWS, ARNs, hosts, e-mails | `book/`, `assets/des/` | `bash .claude/hooks/check-forbidden-names.sh --files …` |
| Código injetado | script | toda diretiva resolvida; ≤ 88 colunas | `build/md/` | `python3 tools/inject.py --check`, `tools/check-code-width.py` |
| Links | script | links relativos existem | `build/md/` | `node tools/link-check.mjs` |
| Figuras | script | existe, PNG ≥ 1650 px, irmã `.svg`, proveniência no README | `assets/figuras/` | `python3 tools/check-figures.py` |
| Citações | script | toda `[Chave, ano]` do texto existe em `docs/referencias.md` (verificada, com confiança) | `book/*.md` | `python3 tools/check-citations.py` |
| Forma renderizada | script | caixa não repete o rótulo; painel/caixa não fica vazio; página sem buraco de paginação; sem emoji colorido | `build/print/`, `build/*.pdf` | `python3 tools/check-forma.py` (roda no `make pdf`) |
| Forma final | ferramenta | epubcheck 0 erros; fontes embutidas no PDF | `build/` | `make validate` |
| Leitura | sub-agente | leitor mínimo plausível tropeça? consegue replicar? (achados, não gate) | `.specs/features/<cap>/leitor-teste.md` | `leitor-teste` |
| Voz de máquina | sub-agente | editor que aplica as práticas de detecção de texto de LLM: achados por linha e família, nota 1–5, o que só o autor fornece (achados, não gate; script em zero não o dispensa) | `.specs/features/<cap>/leitor-teste-voz.md` | `detector-de-voz` |
| Revisão | sub-agente | QA gate A–F, autor ≠ revisor | `.specs/features/<cap>/validation.md` | `book-reviewer` |

## Never
- Nome de cliente, provedor, pessoa, conta AWS, host, ARN ou fila/tabela real fora de `docs/autorizacoes/` (hook bloqueia).
- Número (US$, R$, %) num caso real sem `aprovado=` registrado em `docs/autorizacoes/numeros.md`.
- Inventar bio, fato, resultado ou trecho de código. O que não existe vai numa caixa Honestidade — se disser o que o
  leitor não vai ver rodando ou o que a evidência não prova; o que nós ainda não fizemos é bastidor e vai para `docs/`
  (guia › critério da caixa, 16/09/2026).
- **Escrever quantidade sobre o próprio livro sem contá-la no arquivo** — "metade do critério" (eram três
  orações), "sempre a mesma família" (metade ficava fora), "em duas fases" (eram quatro), "a terceira linha"
  (era a quarta), "quatro documentos" (eram sete), "sete demonstradas" (eram seis). Três rodadas seguidas de
  revisão caíram nisso, sempre na frase escrita para corrigir a anterior. Conte com `grep`/script antes de
  escrever; `tools/check-remissoes.py` cobre três formas — verbete `**termo** … (N)`, tabela com mecanismo
  `| termo | … | … (N) |` e tabela com capítulo puro `| arquivo | … | N |` — mas **não** a prosa corrida, que
  é onde os últimos dois bloqueantes moravam.
- Editar `build/` ou `assets/des/` à mão. `git push --force`. `--no-verify`.

## Como retomar (sessão nova)

1. `.specs/STATE.md` › Handoff diz a feature, o próximo passo e os bloqueios do momento.
2. `docs/roadmap.md` diz o marco atual (M1–M8), as decisões do fundador e o que depende dele.
3. Registro externo: vault `agentes-ia/livro-cercando-a-ia.md` (histórico) e Paperclip WHI-61 (entrega) / WHI-63 (pendências).
