# Roadmap do livro — marcos, decisões e como retomar

Fonte única do "o que vem depois". O estado **do momento** fica no `.specs/STATE.md` (Handoff); este arquivo guarda o
caminho até a publicação. Plano aprovado pelo fundador em 29/08/2026.

## Como retomar o trabalho numa sessão nova

1. Leia `AGENTS.md` (comandos, definição de pronto, Never) e `.specs/STATE.md` › **Handoff** (feature, próximo passo, bloqueios).
2. Confira o marco atual abaixo e o que está marcado como **fundador** — nada disso pode ser inventado ou pulado.
3. Para um capítulo novo: `chapter-intake` (skill) → `specify feature NNN-slug` (tlc) → `validate_spec.py` → gate do autor →
   tasks → escrita só com `snip`/`arquivo` → `make check` → `book-reviewer` em sub-agente (contexto limpo) → `validation.md`
   PASS → gate do autor → `make all` → commit (mensagem passa no `check_commit.py`) → tag do marco.
4. Registro externo: nota do vault `30-Areas/Whitebeard/agentes-ia/livro-cercando-a-ia.md` (histórico, write-through) e
   Paperclip company Whitebeard — **WHI-61** (1ª entrega, done), **WHI-63** (decisões do fundador, todo). Um marco concluído =
   nova issue `done` com o build anexado como Artefato (não editar a WHI-61).

## Decisões do fundador (registradas; não rediscutir sem ele)

| Decisão | Valor |
|---|---|
| Publicação | Amazon KDP — e-book (EPUB) **e** impresso (PDF 7×10", P&B, sem sangria) |
| Repositório | três: `whitebeardit/cercando-a-ia-livro` (construção, com o texto; **privado para sempre**), `whitebeardit/cercando-a-ia-harness` (o ferramental e o exemplo de aplicação; MIT; abre no lançamento — sem `book/`, figuras, capa, material do cliente, registros de revisão, docs nominais e CI) e `whitebeardit/agentic-engineering-kit` (o kit, público). O catálogo do livro chama-se `cercando-a-ia` (AD-023 e AD-024, 05/09) |
| Casos | anonimizados por padrão; nome só com autorização escrita em `docs/autorizacoes/` |
| Eixo | **o processo, stack-agnóstico** — stacks são perfis em apêndice (Node/TS do serviço real; .NET do kit) |
| Fio condutor | o serviço real de enriquecimento de dados (construído com IA), **sanitizado** via `assets/des/`, + laboratório público (kit) |
| Autorização do cliente | acordo **verbal** (29/08/2026); formalizar por escrito **antes de M6** |
| Bio do autor | não existe registrada em lugar nenhum → **entrevista** (DoR bloqueante dos caps. 00 e 80) |
| Números | só com `aprovado=` em `docs/autorizacoes/numeros.md` |
| Cap. 16 (second brain) | **não será escrito (31/08/2026)** — os casos 14, 21 e 33 já foram publicados (dois deles duas vezes) e a evidência de *uso* do second brain é fraca; o material novo e não catalogado vira seção de 3–5 pp no cap. 15 |
| Ilustrações | **liberadas (31/08/2026)** — capítulos podem ter ilustração conceitual de abertura; valem as regras do guia (uma abertura por capítulo, máx. três figuras, P&B, zero texto na imagem, vetorizada por `tools/trace-figure.mjs`, proveniência em `assets/figuras/README.md`) |

## Marcos

| Marco | Entrega | Critério de saída | Depende do fundador |
|---|---|---|---|
| **M1 — Piloto** ✅ 29/08/2026 | repo, spec do produto, pipeline KDP, cap. 02 aprovado, tag `v0.1.0-piloto` | `validation.md` PASS (revisor ≠ autor), epubcheck 0, PDF 7×10" com fontes embutidas | — |
| **M2 — Partes I e III** ✅ 29/08/2026 (tag `v0.2.0-m2`) | caps. 01, 03, 08, 09, 10 (fundação; AGENTS.md; DoR; do plano ao Verifier; revisor e evidência). Artefatos do serviço real: `CLAUDE.md`, plano de handoff, `docs/fixes` | cada capítulo com PASS; ≤ 18 pp; sanitização por **token único** dos artefatos dos caps. 06/09/11/12 feita antes de citá-los | — |
| **M3 — Parte II** ✅ 30/08/2026 (tag `v0.3.0-m3`; pedido formal de autorização ainda com o fundador) | caps. 04–07 (hooks/permissões/rules; regra de negócio com ID; contratos; testes como sensores). Artefatos: contract-first, `testing.md`, guards/merge | idem | pedido formal de autorização ao cliente (escopo por artefato); aprovação dos números (casos 3 e 32) |
| **M4a — Um laboratório só (AD-014)** ✅ 30/08/2026 (tag `v0.4.0-m4a`; kit `kit--v0.3.4`) | kit v0.3: `samples/enrichment-lab` (Node/TS, sintético, espelha o serviço real; adaptadores em memória; feature 001 verificada pelo Verifier com 3/3 mutantes; 44 testes), perfis `node-ts`/`dotnet`, `code-reviewer`; livro: `kit.ref` novo, saídas reais via `npm`, figura `regra-com-id`, caps. 02–10 rebaseados e revalidados (`leitor-teste` + `book-reviewer` rodada 3 em todos), AD-014 | `npm run gate` exit 0 no lab; `validation.md` PASS da feature 001; e-book .NET íntegro; `make all validate` (139 pp, epubcheck 0); páginas reais: 01 13 · 02 17 (desvio aceito) · 03 16 · 04 14 · 05 16 · 06 13 · 07 14 · 08 11 · 09 14 · 10 10 | — |
| **M4b — kit v0.4 + Parte IV** ✅ 30/08/2026 (tag `v0.5.0-m4b`; kit `kit--v0.4.0`) | kit: sub-agentes só-leitura `trace-finder`, `telemetry-cost-auditor`, `alert-auditor`, template `debug-prod.md` e fixtures com execução real de cada um; livro: cap. 11 (telemetria com dono e custo), cap. 12 (busca canônica por id, com demonstração real no laboratório via `tools/lab-trace-finder.cjs`), apêndice E (perfil Node/TS do serviço real), cinco referências novas verificadas, cifras exatas dos casos 3, 5, 7, 24 e 8 autorizadas em `docs/autorizacoes/numeros.md`; ferramental: limiar de painel longo por linha impressa (L-009) e glifo P&B em todo painel | `make all validate` (169 pp, epubcheck 0 erros/0 avisos); `book-reviewer` PASS nos três (11 e 12 em duas rodadas, E em uma + verificação); páginas reais: 11 13 · 12 13 · E 10 (livro inteiro: 01 12 · 02 17 · 03 16 · 04 13 · 05 15 · 06 13 · 07 13 · 08 11 · 09 13 · 10 9) | — |
| **M5 — Parte V + abertura + autor** ✅ 03/09 | caps. **13 ✅ (31/08, 12 pp)**, **14 ✅** e **15 ✅ (02/09)**; apêndices **A–D e F–H ✅ (03/09** — A 3,8 · B 5,5 · C 8,5 · D 3,0 · F 5,9 · G 7,9 · H 7,4 pp; bibliografia impressa e contada por script; carimbo de versão obrigatório em todo trecho do kit**)**; **cap. 00 ✅ (30/08, 6,4 pp)** e **cap. 80 ✅ (31/08, 3,3 pp)** | idem; entrevista transcrita e aprovada | entrevista de bio ✅ (3 sessões, aprovado=30/08) |
| **M5b — reforma do apêndice E** | 03/09: E reescrito no molde do F (cinco mecanismos, serviço real × laboratório, 10 pp reais, 12 painéis, nenhuma faixa repetida); spec 094 v2 NODE-01..11; leitor-teste v2 com as três perguntas em 1–2 min; AD-021 | `validation.md` rodada 2; `make check` e `make all validate` exit 0 | — |
| **M6d — e-mail nos commits** | kit ✅ 03/09: 36 commits reescritos (`git filter-repo --mailmap`) para o *noreply* do GitHub, nove tags recriadas com **árvores idênticas** (o livro fixa pelo nome; nenhum painel muda), `user.email` definido **só no repositório do kit**; histórico antigo guardado em `backup/pre-rewrite`, local, com hook que impede o push | decisão do fundador: só o repositório público. O `main` do livro nunca será público. **A linha de snapshots (`cercando-a-ia-publico`, 2 commits, privada) ainda carrega o Gmail** — no lançamento, reiniciá-la com a identidade escolhida antes de tornar pública | ✅ (kit) · pendente só no lançamento (snapshots) |
| **M6 — Revisão externa** | 2 revisores técnicos + copidesque pt-BR; nova rodada A–F em todos os capítulos | autorização escrita do cliente arquivada em `docs/autorizacoes/`; todas as observações fechadas ou registradas | **autorização escrita** (bloqueante) |
| **M6b — passada tipográfica** | fila do `check-forma` (build de 03/09, 262 pp): 7 páginas com mais de 44 % da mancha vazia (21, 71, 72, 85, 86, 198, 242) e 15 entre 56 % e 72 % — todas por caixa ou painel que não pode quebrar | decisão do fundador: deixar caixa e painel partirem (o `print.css` já desenha as bordas de bloco partido) ou encurtar o texto anterior caso a caso; depois a severidade do gate sobe de aviso para erro | **decisão tipográfica** (bloco partido × página com buraco) |
| **M6c — arquivo de licença do kit** ✅ 03/09 | `LICENSE` (MIT) no kit, tag `kit--v0.5.1`, repositório **público**; o livro fixa a v0.5.1 e os títulos de painel usam `{ref}` | varredura do histórico inteiro do kit antes de abrir: zero blocklist, zero segredo, zero host real; 8 arquivos entre as tags, nenhum template/hook/agente | — |
| **M7 — KDP** | conta e dados fiscais; ISBN gratuito (impresso); **capa do e-book ✅ 01/09** (`assets/capa/ebook.jpg`, no EPUB, epubcheck limpo) — falta a **capa impressa**, que é peça única de 4447 × 3075 px a 300 DPI (verso + lombada de 0,5743" para 255 pp + frente + sangria; recalcular a lombada no fim); Online Previewer; Print Previewer; **proof copy**; preço e categorias; lançamento; kit e repo públicos na mesma data | proof aprovada; **repo recriado de snapshot limpo ✅ 02/09** — branch `publico`, 1 commit, gerado e autoverificado por `tools/snapshot-publico.sh` (blocklist 0 na árvore e na mensagem, 0 caminho de máquina, 0 nome real de repositório, `make check` verde dentro dele). A varredura por commit mostrou que não eram 2 commits com um caminho: eram 12 arquivos com termos da blocklist ao longo do histórico e 1 mensagem de commit com o nome da fintech — reescrever não era seguro. **O repositório de publicação já existe**: `whitebeardit/cercando-a-ia-publico`, **privado até o lançamento**, com a linha de snapshots limpos (`git push publico publico:main`, sempre fast-forward; `.githooks/pre-push` recusa `main`, `livro/m4a` e tags para ele, inclusive com `--force`). No lançamento: decidir a identidade de e-mail dos commits (M6d), reiniciar a linha com ela se for outra, e tornar público. **URL do catálogo no livro** (05/09): o apêndice D.1 imprime `claude plugin marketplace add <url-ou-caminho-do-repositório>` e o cap. 13 remete para lá; o livro dá a URL do kit (cap. 04, apêndices A e H), mas não a do catálogo, porque o repositório de publicação é privado até o lançamento. E o painel da §7 do cap. 13 (`livro-plugins.txt`, de `.claude/settings.json:15`) imprime `whitebeardit/cercando-a-ia`, o repositório de trabalho, que nunca será público. Feito em 05/09 (AD-024): D.1 e `settings.json` apontam `cercando-a-ia-harness`, capturas regeradas, D e a §7 do cap. 13 reconferidos. **Harness público, texto privado (AD-023, 05/09)**: o livro é vendido; o snapshot deixou de levar `book/`, figuras, capa, `assets/des/`, capturas `des-*`, docs nominais/de casos e o CI. Os oito snapshots anteriores a 05/09 carregam o texto: **reiniciar a linha** (branch sem pai + repositório de publicação recriado, porque `--force` é proibido) antes de abrir. **AD-024 (05/09)**: README e guia do leitor, LICENSE MIT, errata e issues, `.specs/` sem a prosa, hook que avisa sem blocklist, `harness-check`; resta o reinício da linha com a identidade nova (repositório novo) e a visibilidade no dia | conta KDP, capa, preço, visibilidade do harness no dia |
| **M8 — Pós-lançamento** | errata em `docs/errata.md`, alimentada por issues do harness (modelos `errata.yml` e `pergunta.yml`); apêndice Cursor (paridade documentada) | — | — |

## Lacunas honestas (sem caso real — viram caixa Honestidade, nunca invenção)

mutation testing · DORA baseline · custo de agentes · managed settings/sandbox · evaluator/GC · multi-repo real (oasdiff/Pact em CI).

## Riscos vivos

| Risco | Mitigação |
|---|---|
| Artefatos do cliente sem autorização formal | verbal registrado; trechos só sanitizados; formalização é gate de M6; repo privado até lá |
| Vazar identificador do serviço | `sanitize-des.py` (mapa + regex de hosts) + `check-forbidden-names` recursivo em `assets/des/` e `book/` + pre-commit + CI + gate D do revisor |
| Histórico do git com caminho do cliente e nomes reais | ✅ branch `publico` (snapshot, 02/09); o remoto público recebe só ele. `main` e as tags continuam no repositório privado |
| Revisor cai por limite de gasto da conta | relançar com modelo menor (`sonnet`); registrar a rodada no `validation.md` |
| Tamanho | alvo 230–280 pp; ≤ 18 pp por capítulo; `make stats` |
