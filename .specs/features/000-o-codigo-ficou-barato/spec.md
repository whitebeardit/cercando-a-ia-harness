> **Emenda de 20/09/2026 (AD-055, entrevista P1–P3, `aprovado=2026-09-20`)**: a §5 traz a conversa inteira (os dois
> exemplos são do autor; a lição de dividir até subtask; o desfecho), a §3 traz a inversão levada a CTOs de clientes
> com os cinco buracos de processo, e a §7 traz o erro mais caro do livro **com o preço**. Todos são relato classe D,
> narrados fora de caixa, com ficha em `docs/inventario-casos.md`; sem nome de cliente, sem setor e sem número que
> exija aprovação além dos já registrados em `numeros.md`.

> **Emenda de 20/09/2026 (AD-055, entrevista de voz — V17/V19, `aprovado=2026-09-20`)**: a §5 passa a trazer as
> réplicas do autor às duas objeções que ele não venceu na hora (a demonstração do Fibonacci contra o pedido
> aberto; a pergunta da escala: regras, hooks e convenções). É relato classe D, sem organização, sem pessoa e sem
> relação comercial — ficha em `docs/inventario-casos.md` (`replicas-objecoes`). Narra fora de caixa porque é
> conversa, não artefato; a caixa Honestidade continua valendo para os dois casos da abertura.

> **Emenda de 19/09/2026 — entrevista de voz (AD-055; respostas V1–V5 em `docs/autorizacoes/entrevista-voz.md`,
> `aprovado=2026-09-19`)**: (1) a frase "Decidi não fazer isso" sai — o fundador confirmou que os repositórios
> **foram** entregues à IA, várias vezes, antes do cerco (V1, V1b); a §1 passa a contar tentar → frustrar → cercar, com
> o erro de memória que originou o passo determinístico (V3) e o inventário dos serviços a desativar (V2); (2) por
> decisão dele (V4), "Código deixou de ser o recurso escasso. Confiança passou a ser." vira frase corrida; a
> punchline e o fecho ficam; (3) entra o critério ABRE-11 — a abertura declara a autoria por agentes (V5) e, uma
> vez, que as cenas de abertura de capítulo são compostas. A ferramenta de upgrade entra como relato ("a ferramenta
> oficial de upgrade do .NET"); nome de produto e descrição do que ele faz só com ficha em `docs/referencias.md`.

> **Emenda de 19/09/2026 (AD-055, revisão de voz; plano em `.specs/plans/2026-09-19-revisao-voz-marcas-de-maquina.md`)**:
> entra o critério ABRE-10 — marcas de texto de máquina. É revisão de superfície: tese, evidência, caixas
> `.caso-real`, diretivas e o material verbatim do fundador não mudam; os tetos do `check-voz.py` são alvos
> iniciais até o fundador aprovar este piloto.

# Capítulo 00 — O código ficou barato Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Abertura do livro (antes da Parte I)

## Problem Statement

O leitor que chega ao livro já viu a IA produzir código mais rápido do que ele consegue ler — e teve a segunda
sensação: revisar tudo não escala, confiar às cegas não é engenharia. A abertura conta onde essa tensão foi vivida de
verdade (um parque de ~200 microsserviços legados com breaking changes e prazo curto; depois, infraestrutura e
automação na AWS), nomeia a mudança de responsabilidade — de depender da IA acertar para depender da engenharia
detectar o erro — e promete o que o livro entrega: transformar o uso de agentes de uma experiência baseada em
confiança num processo de engenharia baseado em evidências.

## Goals

- [ ] O leitor nomeia a mudança de responsabilidade e troca "será que o agente fez certo?" por "que evidências o sistema produziu de que isso está certo?".
- [ ] O leitor sabe para quem o livro é, o que ele não é, e como lê-lo — sem depender de contagem de capítulos.
- [ ] O leitor sai com a frase-regra: "O agente produz código. O engenheiro constrói as condições para confiar no resultado."

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| O método em si (fundação, casas da informação, gates…) | caps. 01+ |
| A bio do autor | cap. 80 (`080-sobre-o-autor`, fora deste plano) |
| Detalhes técnicos dos casos além do relato autorizado | regra de segurança (entrevista, sessão 2) |
| Ilustração de abertura | blocker ativo: termos de uso das ilustrações |
| Números além dos aprovados | `entrevista-bio.md`: "nenhuma outra cifra autorizada" |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Título | "O código ficou barato", definitivo | decisão do fundador (sessão 3, 30/08) | y |
| Lista SES/SNS/SQS/Lambda no caso 2 | fica | decisão do fundador (sessão 3, 30/08) | y |
| Atribuição organizacional dos casos | nenhuma — nem nome, nem "a maior fintech do Brasil", nem "times"/"chapters" | regra de segurança (sessão 2) | y |
| Artefato injetado | nenhum — capítulo só de prosa + caixas; LIVRO-02 satisfeito por vacuidade | decisão do fundador: nenhum código daquele repositório | y |
| Epígrafe | construto novo `::: {.epigrafe}` + `[— …]{.assinatura}`, só CSS | AD-016.b | y |
| Citação do Uncle Bob | `[Martin, 2026]` com ficha do `evidence-checker`; fallback: paráfrase sem aspas/chave + nota na Honestidade | AD-016.f; L-006 | y |
| Ordem dos casos por ano | caso 1 = 2024, caso 2 = 2025 | confirmação (3) da sessão 2 ("se for o inverso, o fundador corrige") | y |
| Voz | primeira pessoa do singular | guia de estilo: permitida só na abertura e no cap. 80 | y |

**Open questions:** none - all resolved or logged above.

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | ABRE-06 (números: só os aprovados; nenhuma cifra no caso 2) |
| Failure / partial-failure states | ABRE-03 (a produtividade só vira resultado quando a engenharia detecta o erro) |
| Idempotency / retry | N/A |
| Auth boundaries & rate limits | ABRE-07 (guarda de não-atribuição: o que o texto está proibido de revelar) |
| Concurrency / ordering | ABRE-02 (a progressão em 6 passos tem ordem fixa) |
| Data lifecycle / expiry | N/A |
| Observability | ABRE-05 (caso 2: operação observável como parte da prova) |
| External-dependency failure | ABRE-04 (fallback se a fonte primária do post não fechar) |
| State-transition integrity | ABRE-02 |
| Personal data | ABRE-07 (cadeia de identificação bio ↔ abertura) |

---

## User Stories

### P1: A porta do livro ⭐ MVP

**User Story**: As a engenheiro que já viu a IA produzir mais rápido do que consegue revisar, I want uma abertura que nomeie o problema com casos vividos e me diga o que o livro promete e para quem so that eu decida ler com a expectativa certa — evidência, não hype.

**Why P1**: é a porta: sem ela o leitor não sabe se o livro é para ele nem o que cobrar dos capítulos.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL abrir com a epígrafe (a tese, citada e assinada — Almerindo Rehem) e, na primeira seção, o caso da escala em primeira pessoa, tendo como base as frases aprovadas da sessão 3  <!-- ubiquitous -->
2. The chapter SHALL percorrer a progressão em 6 passos (evento → problema → mudança de responsabilidade → método → consequência → novo papel) nesta ordem, fechando no novo papel com a frase-regra  <!-- ubiquitous -->
3. WHEN o texto apresenta a mudança de responsabilidade THEN the chapter SHALL usar a ideia central aprovada ("deixamos de depender da capacidade dela de acertar…") e SHALL posicionar a punchline "O código ficou barato. O erro, não." depois da primeira seção, nunca como título  <!-- event-driven -->
4. WHEN o texto cita o post de Robert C. Martin THEN the chapter SHALL usar citação em prosa (aspas só no trecho com confiança alta) com `[Martin, 2026]` existente em `docs/referencias.md`; IF a ficha não fechar com confiança alta ou média THEN the chapter SHALL parafrasear sem aspas e sem chave, com nota na caixa Honestidade  <!-- event-driven + unwanted-behavior -->
5. The chapter SHALL narrar o caso 2 (automação de e-mails e infraestrutura na AWS: SES, SNS, SQS, Lambda; operação observável) como prova de generalização, com a pergunta de transição, sem nenhum número  <!-- ubiquitous -->
6. IF um número aparece no texto THEN the chapter SHALL usá-lo somente se for dos aprovados em `docs/autorizacoes/numeros.md:19`, dentro da caixa `bio-escala` com `aprovado=2026-08-30`; **emenda de 19/09 (AD-055, V21)**: admitem-se também, em prosa na §1, as duas durações que o fundador deu e aprovou em 19/09 ("dois anos", "dois meses", "uns quatro dias" — V21b), registradas em `docs/autorizacoes/numeros.md`  <!-- unwanted-behavior -->
7. The chapter SHALL manter zero atribuição organizacional nos dois casos: sem o nome (blocklist), sem "a maior fintech do Brasil", e o texto inteiro sem "chapters" e sem "fintech" (grep de guarda no `build/md/00-*.md` = zero ocorrências). **Emenda de 20/09/2026 (AD-055, decisão D4 do fundador: "Times tá permitido. Pois qualquer cliente meu possui times, não identifica")**: "time" e "times" saem da guarda, porque a palavra é comum a qualquer cliente e não identifica; "chapters" e "fintech" ficam, porque são o par que encadeia com o cap. 80  <!-- ubiquitous -->
8. The chapter SHALL apresentar para quem é (S2-P1), a promessa (S2-P2) e o que o livro não é (S2-P4), declarar na caixa Honestidade que os casos são relato (classe D) e que nenhum código daquele repositório entra, e fechar em prosa com a frase curta — sem aspas, sem assinatura, sem contar capítulos  <!-- ubiquitous -->
9. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0, ≤ 11 páginas no PDF, epígrafe renderizada conferida à mão (itálico; assinatura à direita)  <!-- event-driven -->
10. WHEN `python3 tools/check-voz.py` mede o capítulo THEN the chapter SHALL ficar dentro dos tetos de marcas de texto de máquina (guia › Marcas de texto de máquina), com `--invariantes` sem diferença não justificada e com o material verbatim do fundador (sessão 3 da `entrevista-bio`; respostas da `entrevista-voz`) intacto — a abertura in medias res, a punchline e "Código deixou de ser o recurso escasso…" são redação dele (sessão 3), e a frase curta do fecho é síntese editorial que ele adotou (`entrevista-bio.md:448-462`); só ele as muda  <!-- event-driven; emenda de 19/09, AD-055 -->
11. The chapter SHALL declarar, no "como ler" da §7 e em primeira pessoa, que a história e a experiência são do autor e que a redação e a revisão foram feitas por agentes distintos a partir dos relatos dele, dentro do cerco que o livro descreve (V5), com remissão ao apêndice H; e SHALL dizer uma vez que cenas de abertura de capítulo são compostas e que caso real vem em caixa, com fonte  <!-- ubiquitous; emenda de 19/09, AD-055 -->

**Independent Test**: um leitor que só leu a abertura consegue dizer, em três frases, (a) qual é a mudança de
responsabilidade, (b) o que o livro promete e o que não é, e (c) qual pergunta ele deve passar a fazer ao próprio
sistema — sem citar nenhuma empresa.

---

## Edge Cases

- IF o texto precisar de um dado de pesquisa na §2 THEN the chapter SHALL usar só chaves com ficha (`[METR, 2025]`, `[DORA, 2025]`) — máx. 4 citações por seção
- IF a página estourar 11 pp THEN cortar primeiro o "como ler" da §7, nunca o material verbatim do fundador
- WHEN o fecho usa a frase curta THEN ela entra em prosa corrida (decisão da hierarquia: nunca como citação assinada)

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| ABRE-01 | P1: epígrafe + abertura in medias res | Verified | Verified |
| ABRE-02 | P1: progressão em 6 passos, na ordem | Verified | Verified |
| ABRE-03 | P1: ideia central verbatim + punchline posicionada | Verified | Verified |
| ABRE-04 | P1: Uncle Bob com ficha ou fallback | Verified | Verified |
| ABRE-05 | P1: caso 2 como prova de generalização, sem números | Verified | Verified |
| ABRE-06 | P1: números só os aprovados, na caixa certa | Verified | Verified |
| ABRE-07 | P1: guarda de não-atribuição e de identificação | Verified | Verified |
| ABRE-08 | P1: público, promessa, o que não é, honestidade, fecho | Verified | Verified |
| ABRE-09 | P1: gates verdes e forma (epígrafe renderizada) | Verified | Verified |
| ABRE-10 | P1: marcas de texto de máquina dentro dos tetos; verbatim do fundador intacto (AD-055) | Verified | Verified |
| ABRE-11 | P1: autoria por agentes declarada na abertura (V5); cenas compostas declaradas uma vez (AD-055) | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 11 total, 9 mapped to tasks, 2 unmapped (ABRE-10 e ABRE-11: revisão Medium, sem tasks.md novo — AD-055)

---

## Success Criteria

- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar.
- [ ] `make chapter N=00` e `make all` exit 0; epubcheck 0 erros; ≤ 11 páginas no PDF; 00 antes da Parte I no sumário gerado.
- [ ] Grep de guarda zero ocorrências; nenhum número fora de `numeros.md:19`; material verbatim da sessão 3 honrado.
