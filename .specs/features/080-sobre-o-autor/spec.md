# Capítulo 80 — Sobre o autor Specification

**Intake**: `context.md` (DoR completo) · **Tamanho**: Medium · Fecha o livro (numeração antes dos apêndices)

> Emenda de 13/09/2026 (revisão externa do GPT contra-verificada; parecer em
> `.specs/plans/2026-09-13-revisao-externa-gpt-cap-80.md`; decisões D-80-1 = CTO, D-80-2 = epígrafe sem o "Hoje,",
> D-80-3 = caixa de proveniência): estar na entrevista prova fidelidade ao relato, não verificação. A caixa passa a
> separar o que tem fonte pública do que é só relato autorizado.

## Problem Statement

O leitor que chegou até aqui sabe o que o livro defende, mas não sabe de onde vem a autoridade do texto. O capítulo
responde isso com fatos de proveniência declarada e sem inflar: a trajetória do engenheiro, por que a empresa existe, de onde vem o
nome, o lugar da IA nessa história — e a camada humana que o autor autorizou. É o único capítulo, com a abertura,
escrito em primeira pessoa do singular; e é o lugar onde a bio pode citar o que a abertura é proibida de citar.

## Goals

- [ ] O leitor diz, em uma frase, de onde vem a experiência que sustenta o livro.
- [ ] O leitor entende o que a Whitebeard faz e por que ela existe, nas palavras aprovadas do fundador.
- [ ] Nenhum fato entra sem estar na entrevista (relato autorizado), e a caixa diz quais têm também fonte pública (corroborados); nada que a P7 proíbe aparece; nenhum dêitico que envelhece ("hoje").

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| O método | é o livro inteiro |
| Os casos da abertura | cap. 00 (e lá eles não têm atribuição) |
| Tema do doutorado, docência, publicações | decisão P4: só título e ano |
| Papel no NF-e original | lacuna declarada na entrevista (P3) |
| Idade e data de fundação da empresa | decisões de redação do intake (envelhece; não confirmada) |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Voz | primeira pessoa do singular | guia de estilo: permitida na abertura e aqui | y |
| Nome da fintech | nunca; sempre "a maior fintech do Brasil" | P7, blocklist do hook | y |
| "times"/"chapters" | **permitidos aqui** (proibidos no cap. 00) | a cadeia de identificação corre no sentido abertura→bio; a bio é a ponta pública | y |
| Assinatura | CEO da Whitebeard; InvoiSys citável como dado público | P5 | y |
| Epígrafe | a frase do autor (P8), sem assinatura (o capítulo já diz de quem é) | material aprovado; guia atualizado | y |
| Números da trajetória | 17 UFs e 20+ times, com `aprovado=` e linha em `numeros.md` | política de evidência | y |
| Idade (49) | fora | livro impresso envelhece com idade; senioridade fica em "desde 1997" | n — reversível se o fundador quiser |

**Open questions:** none - all resolved or logged above. A idade tem decisão default registrada na tabela (fica fora, por envelhecer em livro impresso); é escolha do editor, reversível a pedido do fundador, e não bloqueia a escrita.

---

## User Stories

### P1: De onde vem a autoridade ⭐ MVP

**User Story**: As a leitor que terminou o livro, I want saber quem escreveu e o que essa pessoa realmente fez so that eu calibre quanto peso dar ao método — sem depender de currículo inflado nem de nomes que o livro não pode citar.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL abrir com a frase do autor (P8) como epígrafe, sem o "Hoje," (D-80-2, 13/09/2026) e apresentar a trajetória — 1997, a integração de serviços públicos em Aracaju em 2001 (sem nomear o projeto: decisão do autor, 06/09/2026), NFC-e com a liderança dividida e as 17 UFs, a fintech sem nome, o doutorado — em prosa de primeira pessoa  <!-- ubiquitous -->
2. The chapter SHALL explicar por que a Whitebeard existe usando o padrão relatado na entrevista (consultoria que entrega relatório e não resultado; ele acabando por assumir a execução em governo, startup e big tech) e a definição aprovada da empresa  <!-- ubiquitous -->
3. The chapter SHALL contar a origem do nome com o fecho aprovado ("Experiência suficiente para respeitar os fundamentos. Curiosidade suficiente para continuar redefinindo conceitos.") e ligar ao slogan  <!-- ubiquitous -->
4. WHEN o capítulo trata de IA THEN the chapter SHALL registrar que o método precede o livro como prática, que este livro é a primeira formalização reprodutível dela, e que ele é vivo — não dogma  <!-- event-driven -->
5. IF um número da trajetória aparece THEN the chapter SHALL registrá-lo **também** na caixa `bio-trajetoria` com `aprovado=2026-08-30` (a prosa pode repetir o número, como no cap. 00), correspondendo à linha do cap. 80 em `docs/autorizacoes/numeros.md`  <!-- unwanted-behavior -->
6. The chapter SHALL trazer a linha pessoal aprovada (Tororó em tempo passado; capoeira e surfe; monociclo e tênis; pai) sem afirmar onde o autor mora hoje  <!-- ubiquitous -->
7. The chapter SHALL declarar, **na caixa de caso real**, a proveniência e os limites da bio: fonte = relato do próprio autor (classe D), o que um leitor não consegue verificar por fora e o empregador não nomeado por decisão do autor. **Sem caixa Honestidade** — decisão do fundador em 31/08 ("não faz sentido algum neste capítulo"): numa bio, declarar que o relato é do autor é redundante, e o `leitor-teste` já havia registrado o mesmo efeito (A-14: "na segunda soou defensivo, não honesto"). A caixa SHALL separar o que é corroborado por fonte pública do que é só relato autorizado e dizer como procurou (13/09/2026).  <!-- ubiquitous -->
8. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0 e ≤ 4 páginas  <!-- event-driven -->

**Independent Test**: um leitor que só leu este capítulo consegue dizer de onde vem a experiência do autor e o que a Whitebeard faz, sem citar nenhuma empresa que o livro não nomeia.

---

## Edge Cases

- IF a bio precisar de um número novo THEN ele só entra com linha em `numeros.md` — nunca "cerca de", nunca arredondado a olho
- IF o texto tender a currículo (lista de cargos) THEN a seção volta à forma narrativa: o que o trabalho exigiu, não o título que teve
- WHEN a geografia aparecer THEN Salvador (origem) e Aracaju/Sergipe (SEFAZ, empresa) não se fundem

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| AUTOR-01 | P1: epígrafe + trajetória em 1ª pessoa | Verified | Verified |
| AUTOR-02 | P1: por que a Whitebeard existe + definição aprovada | Verified | Verified |
| AUTOR-03 | P1: origem do nome + slogan | Verified | Verified |
| AUTOR-04 | P1: IA, método vivo, livro como primeira formalização | Verified | Verified |
| AUTOR-05 | P1: números na caixa, com `aprovado=` | Verified | Verified |
| AUTOR-06 | P1: linha pessoal aprovada, sem morada atual | Verified | Verified |
| AUTOR-07 | P1: proveniência e limites na caixa de caso real (sem caixa Honestidade — decisão do fundador, 31/08) | Verified | Verified |
| AUTOR-08 | P1: gates verdes e ≤ 4 pp | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 8 total, 8 mapped to tasks, 0 unmapped

---

## Success Criteria

- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`.
- [ ] `make all` exit 0; epubcheck 0 erros; ≤ 4 páginas; 80 depois do 12 e antes dos apêndices.
- [ ] Nenhum fato fora da entrevista; nome proibido ausente; números com `aprovado=`.

## Nota de 27/11/2026 — o "hoje" do texto do nome (lote de voz, AD-055)

O objetivo 3 pede "nenhum dêitico que envelhece ('hoje')". No lote de voz o texto da seção "O nome" voltou à forma
escrita pelo autor em 30/08 (entrevista-bio, P1), que traz "inteligência artificial como conhecemos hoje". O revisor
apontou a contradição (R1) e o autor decidiu em 27/11/2026: "Fica." (`entrevista-voz.md`, Bloco J, item 99). A
exceção vale só para essa frase da seção 3, verbatim de 30/08. Leitura do editor, não palavra do autor: ali "hoje" é
o tempo de quem lê, e não uma data do livro. Outro "hoje" que aparecer no capítulo volta a ser decidido por ele. A
epígrafe segue sem o "Hoje," (D-80-2).
