# Guia do leitor e README do harness Specification

**Intake**: AD-024 (05/09/2026) · **Tamanho**: Medium · Fora do livro: vive no repositório público (`docs/guia-do-leitor.md`, `README.md`)

## Problem Statement

O texto do livro é vendido e fica privado; o harness (o repositório sem o texto) vai a público. Quem chega ao harness pelo
apêndice D precisa, sem o texto à mão, entender o que o repositório é, instalar o kit por um caminho só e reproduzir um
mecanismo no repositório dele — e o harness de produção do livro não foi escrito para isso: o README falava para quem
constrói o livro e não havia mapa entre conceito, artefato e passo.

## Goals

- [ ] O leitor entende em uma frase o que este repositório é e o que não é.
- [ ] O leitor instala o kit em cinco minutos seguindo o README, por um caminho só, e vê uma catraca funcionar.
- [ ] O leitor encontra, para cada capítulo, o conceito em poucas frases, onde ele vive aqui e no kit, e passos para reproduzir.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| Reproduzir o argumento ou os casos do livro | é o livro; o guia explica o mecanismo, não o porquê |
| Empacotar `.claude/` do livro como plugin | contradiz o cap. 13 §2 (plugin distribui forma; o conteúdo é local) |
| Publicar os registros de revisão (`validation.md`, `context.md`…) | citam a prosa e o cliente (AD-024) |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Caminho de instalação | catálogo do livro (`cercando-a-ia`), pinado na versão impressa | um caminho só nos três lugares (README do kit, README do harness, D.1) | y |
| Fonte da tabela capítulo → artefato | diretivas `snip`/`sh` de `book/*.md`, geradas no repositório de construção | nunca à mão; regenerável | y |
| Gate contra reproduzir o texto | nenhuma frase literal de `book/` com 60+ caracteres no guia; leitura de teste sem o livro | o guia explica, não substitui | y |

**Open questions:** none.

---

## User Stories

### P1: Chegar ao harness sem o texto e sair com algo instalado e entendido ⭐ MVP

**User Story**: As a leitor que comprou o livro e abriu o repositório, I want entender o que está aqui, instalar o kit e
reproduzir um mecanismo no meu repositório so that eu use o que o livro ensina sem caçar nada.

**Acceptance Criteria** (each line is one EARS pattern):
1. The README SHALL dizer, na primeira seção, o que o repositório é, o que não é (o texto é vendido) e os três lugares (livro, harness, kit)  <!-- ubiquitous -->
2. WHEN o leitor segue "Comece em 5 minutos" THEN the README SHALL dar os dois comandos reais do apêndice D, o clone do kit na tag com o instalador, e uma prova executável (hook devolvendo exit 2, `make harness-check`)  <!-- event-driven -->
3. The README SHALL mostrar o que veio do instalador do kit e o que é local neste repositório (a seção 7 do cap. 13), com caminhos  <!-- ubiquitous -->
4. The guide SHALL ter, para cada capítulo 00–15 e apêndice A–H, o conceito em até três frases, onde vive (harness e kit, com caminhos na tag), passos para reproduzir e o que ler no livro  <!-- ubiquitous -->
5. The guide SHALL não conter frase literal do texto do livro com 60 ou mais caracteres (conferido por script)  <!-- ubiquitous -->
6. IF o leitor roda `make check` sem `book/` THEN the Makefile SHALL parar com uma frase que explica e aponta `make harness-check` e o guia  <!-- unwanted-behavior -->
7. IF o leitor copia o hook de nomes sem `.private/blocklist.txt` THEN the hook SHALL avisar em stderr que só as regras genéricas estão ativas  <!-- unwanted-behavior -->
8. WHEN o snapshot público é gerado THEN the script SHALL verificar o hook nas duas formas (sem e com blocklist), a ausência dos registros de revisão e do texto, e a identidade dos commits  <!-- event-driven -->

**Independent Test**: um leitor de teste sem o livro lê README e guia, instala (ou simula) em cinco minutos, reproduz o
mecanismo do cap. 04 no repositório dele e devolve achados; a leitura fecha com "consigo" nos três.

---

## Edge Cases

- IF o leitor registra os dois catálogos (`cercando-a-ia` e `whitebeard-kit`) THEN the README and D.1 SHALL ter dito antes que se registra um só
- IF a tag do kit muda de versão THEN the guide SHALL continuar apontando a tag que o livro fixa (é o livro que fixa, não o guia)

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| GUIA-01 | P1: o que é / não é, três lugares | Done | Verified |
| GUIA-02 | P1: comece em 5 minutos, com prova executável | Done | Verified |
| GUIA-03 | P1: veio do instalador × é local | Done | Verified |
| GUIA-04 | P1: conceito → onde vive → reproduza → o que ler, por capítulo | Done | Verified |
| GUIA-05 | P1: nenhuma frase literal do texto | Done | Verified |
| GUIA-06 | P1: guarda do Makefile sem `book/` | Done | Verified |
| GUIA-07 | P1: hook avisa sem blocklist | Done | Verified |
| GUIA-08 | P1: snapshot verifica na situação do leitor | Done | Verified |

**Coverage:** 8 total, 8 mapped, 0 unmapped

---

## Success Criteria

- [ ] `leitor-teste.md` desta feature com "consigo" nas três perguntas (entendi, instalei, reproduzi) e achados fechados.
- [ ] `make harness-check` exit 0 no snapshot; `make check` no snapshot para com a frase da guarda.
- [ ] `tools/snapshot-publico.sh` LIMPO, com a identidade da linha pública.
