# cercando-a-ia — o livro "Cercando a IA" (Whitebeard)

Contexto canônico deste repositório, lido por qualquer agente e pelo tlc-spec-driven. O repo é construído com o método que
o livro ensina: cada capítulo é uma feature em `.specs/`, tem Definition of Ready, gates em script e revisor independente.

## Comandos
- Checks (rápido, ≈ 5 s): `make check` — inject `--check`, evidência, palavras proibidas, nomes/identificadores, largura de código, links
- Um capítulo em HTML (≈ 3 s): `make chapter N=02`
- Tudo (EPUB + HTML + DOCX + PDF de impressão, ≈ 90 s): `make all` · só e-book: `make epub` · validar: `make validate` (epubcheck + pdffonts)
- Trechos do serviço real (sanitizados): `make des-sync` — regera `assets/des/` a partir de `book.yaml › des.ref` via `tools/sanitize-des.py`
- Estatísticas (páginas estimadas por capítulo): `make stats`
- Roteiro de narração de um capítulo (audiolivro): `make audio N=04` — reprova se painel ou tabela ficar sem fala; regras em `docs/audio-roteiro.md`
- Marcas de texto de máquina, todos os arquivos (não falha): `make voz` · achados de um capítulo: `python3 tools/check-voz.py --achados book/NN-*.md`
- Gate de forma no artefato renderizado (roda dentro do `make pdf`): `python3 tools/check-forma.py`
- Ferramentas: `pandoc` está em `~/.local/bin` (sem sudo); `epubcheck.jar` em `tools/bin/`; Chrome do sistema é usado pelo `print-pdf.mjs`.
- O que roda sem o texto (harness público): `make harness-check` — capturas, sintaxe, catálogo e permissões, paridade Codex, hook de nomes

## Definição de pronto de um capítulo
`validate_spec.py` da feature exit 0 · `make check` exit 0 · `.specs/features/<cap>/validation.md` com PASS do `book-reviewer`
(front matter `reviewer` ≠ `author`) · `make all` exit 0 · epubcheck 0 erros. Sem isso o capítulo fica `status: draft`.

## Regras por área
O Claude Code carrega cada arquivo abaixo sozinho quando a sessão toca os caminhos do `paths:` dele. Outra ferramenta
(Codex, Cursor) não lê `.claude/rules/`: antes de mexer nesses caminhos, leia o arquivo indicado.

| Ao tocar em | Leia | O que tem |
|---|---|---|
| `book/`, `tools/inject.py`, `assets/saidas/`, `assets/des/` | `.claude/rules/paineis.md` | código só por diretiva, `render: doc`, um painel um registro, título com origem e sem ref, e-book (AD-056) |
| `book/`, `assets/figuras/`, `styles/`, filtros, `print-pdf` | `.claude/rules/forma.md` | Kindle, figuras, hifenização, `make pdf` depois de prosa, cercas de caixa |
| `book/`, guia, `voz-revisados.txt`, `check-voz.py` | `.claude/rules/voz.md` | revisão de voz (AD-055) e a ordem do lote |
| `book/`, `docs/referencias.md` | `.claude/rules/evidencia.md` | referência que envelhece; garantia de plataforma só lida nela |
| `book.yaml`, `.claude-plugin/`, `capture-tree.sh`, snapshot | `.claude/rules/kit-e-capturas.md` | ponteiros de `.private/`, fechar um bump do kit |
| `.specs/` | `.claude/rules/specs.md` | `FAIL` em qualquer lugar do `validation.md` |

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
Lote de revisão de voz (AD-055): ordem própria, que começa pelo `detector-de-voz` antes das perguntas ao autor — em `.claude/rules/voz.md`.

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
- Montar por partes, num comando de shell, um texto que o hook de comandos barra (o nome da flag acima, por exemplo).
  Isso é contornar o hook. Texto que cita a flag se escreve com a ferramenta de edição de arquivo, onde o hook de
  comandos não se aplica; se ainda assim algo barrar, pare e pergunte (AD-058, 22/11/2026).

## Como retomar (sessão nova)

1. `.specs/STATE.md` › Handoff diz a feature, o próximo passo e os bloqueios do momento.
2. `docs/roadmap.md` diz o marco atual (M1–M8), as decisões do fundador e o que depende dele.
3. Registro externo: vault `agentes-ia/livro-cercando-a-ia.md` (histórico) e Paperclip WHI-61 (entrega) / WHI-63 (pendências).
