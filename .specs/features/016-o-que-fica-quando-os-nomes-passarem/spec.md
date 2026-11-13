# Fecho — O que fica quando os nomes passarem Specification

> Emenda de 13/09/2026 (revisão externa do GPT contra-verificada; parecer em
> `.specs/plans/2026-09-13-revisao-externa-gpt-cap-16.md`): a tabela passa a trazer a régua das quatro classes antes das
> linhas; D-16-1 = a linha do capítulo 1 vira "O andaime decide" e fica *direta* (em benchmark), e a de testes como
> sensores vira *indireta*; na rodada do revisor, a régua aplicada linha a linha pôs também a tarefa atômica (Kwa) em *indireta* — contagem 1 direta, 6 indiretas, 2 analogias, 1 hipótese; D-16-2 = *loop engineering* sem
> afirmar circulação, com a busca declarada. O teto de 3 pp continua.

> Emenda de 16/09/2026 (AD-054, rodada de evidência do cap. 03; plano em
> `.specs/plans/2026-09-16-evidencia-agents-md/`): D-16-3 = a tabela ganha a **11ª linha**, "Contexto canônico (3)",
> *direta* — duas medições de 2026 do próprio artefato (o arquivo, não o conteúdo prescrito), que discordam entre si (`[Gloaguen et al., 2026]`: sem ganho
> de sucesso e mais custo em benchmark; `[Lulla et al., 2026]`: menos tempo e tokens em 124 PRs reais); contagem
> 2 diretas, 6 indiretas, 2 analogias, 1 hipótese; a exceção à regra "nenhuma chave nova" é restrita a essa linha.
> Plano B, se o PDF passar de 3 pp depois de compactar: sem a linha, a medição fica no cap. 03 e no cap. 01 §3.3.

> Emenda de 12/11/2026 (reescrita de voz do lote 2, AD-055; respostas do fundador no Bloco J de
> `docs/autorizacoes/entrevista-voz.md`, 02–07/11/2026; rodada 6 do revisor): (1) a frase final termina em "resultado."
> — a cauda "quando os nomes passarem, são as condições que ficam" foi vetada pelo fundador (pergunta 3), e a
> *Assumption* que a previa caduca; (2) AC 1 sem a remissão ao cap. 0 §7 (corrigida em 15/10 por apontar o que a
> abertura não faz); a remissão ao cap. 0 fica em "Sem os nomes", sobre 2024 e 2025; (3) AC 8 aponta o primeiro
> parágrafo de "O loop que mantém a tabela honesta"; (4) AC novo: as seções "Minha aposta" e "O que me preocupa" e a
> definição pessoal de harness em "Sem os nomes" vêm em primeira pessoa, classe D, cada fala com fonte no Bloco J ou
> na V8, e a frase verbatim da "Regra prática" listada em `docs/autorizacoes/verbatim-fundador.txt`; (5) **teto de
> páginas: decisão pendente do fundador** — o capítulo ocupa cerca de 5 pp (pp. 240–244 de 318) contra 3; o conteúdo
> novo foi pedido por ele, e o plano B (tirar a linha do contexto canônico) não chega a 3 pp.

> Emenda de 12/11/2026, segunda (decisão do fundador no mesmo dia, verbatim no Bloco J: "Aceito 5."): o teto de
> páginas do AC 9 passa de 3 para **5**. As emendas anteriores que dizem "o teto de 3 pp continua" e o plano B da
> linha do contexto canônico caducam. A seção "O que me preocupa" ganha a imagem do recém-formado, sem a pessoa
> (3b, decidida pelo editor por delegação); a frase dos modelos passa a apontar a mensagem dos commits.

> Emenda de 12/11/2026, terceira (rodada 7 do revisor): (1) o AC 8 passa a apontar a **seção** "O loop que mantém a
> tabela honesta" — a frase de que nenhuma medição mede o cerco completo ganhou parágrafo próprio, para não colar
> nas duas linhas com dono e data; (2) a *Assumption* de voz ("primeira do plural") vale para o que não é fala do
> fundador: a emenda (4) da primeira emenda de 12/11 e o guia de estilo › Voz dizem onde entra a primeira do
> singular.

**Intake**: `context.md` (DoR completo) · **Tamanho**: Medium · Fecho do livro (depois do cap. 15, antes de "Sobre o autor")

## Problem Statement

O livro não tem conclusão: o cap. 15 termina em três linhas depois do checklist, e o leitor que chegou até ali
fecha o livro sem a resposta à pergunta que o próprio livro levanta na abertura — as ferramentas trocam de nome a
cada estação; o que fica? O fecho responde com uma tabela de onze linhas — dez até 16/09/2026, AD-054 — (prática do livro → fundamento anterior aos
nomes → o que foi medido → relação) e com a resposta à pergunta que um brief de pesquisa fez ao livro em 09/09/2026:
sem os termos *harness engineering* e *loop engineering*, o argumento fica de pé? Fica — porque nunca se apoiou
neles. E diz o que mantém a tabela honesta: a cada modelo novo, uma linha é reavaliada (cap. 15 §7).

## Goals

- [ ] O leitor diz, para cada mecanismo que adotou, qual é o fundamento anterior ao nome e o que foi medido — e com que relação (direta, indireta, analogia, hipótese nossa).
- [ ] O leitor sabe o que manter quando a ferramenta ou o termo mudar: os fundamentos, não os nomes.
- [ ] O leitor sai com a frase final do livro, que retoma a frase-regra do cap. 0.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| Método novo ou caso novo | é fecho, não capítulo de método (o "cap. 16 second brain" foi vetado em 31/08 por outro motivo) |
| "Harness engineering" como disciplina; "loop engineering" | o primeiro é nome de 2026 para parte do que o livro faz (uma frase, com fonte); o segundo não tem fonte primária |
| Os números industriais do brief (2–3×; Vercel 80 %; LangChain top 30 → 5) | sem métrica, n = 5, snapshot autorreportado — não passam na H.1 |
| Citação nova | toda chave da tabela já existe em `docs/referencias.md`, conferida na Onda 2; exceção decidida pelo fundador em 13/09/2026 (AD-045): `[Böckeler harness, 2026]`, na prosa de "Sem os nomes", fora da tabela; segunda exceção (16/09/2026, AD-054): `[Gloaguen et al., 2026]` e `[Lulla et al., 2026]`, só na linha "Contexto canônico (3)" |
| Painel injetado, figura | não há artefato; o fecho é prosa e uma tabela |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Posição e parte | arquivo `book/16-…`, `part: "Fecho"`, `number: 16` | o build ordena por nome; não há página de parte (conferido no PDF) | y — plano aprovado 09/09 |
| Voz | primeira do plural; nenhuma seção numerada; primeira do singular nas falas do fundador (emenda de 12/11/2026, item 4) | como a Abertura; é fecho, não método | y |
| A tabela | 4 colunas × 11 linhas (10 até 16/09; a 11ª é o contexto canônico, AD-054); a coluna *Relação* usa só direta / indireta / analogia / hipótese nossa | ≤ 4 colunas no EPUB; a classificação é a do brief, mantida | y |
| Frase final | retoma a frase-regra do cap. 0 e acrescenta "quando os nomes passarem, são as condições que ficam" | a redação final é do fundador; a spec fixa que existe e que retoma | y — reversível na revisão |
| Contagens de capítulos em outros arquivos | atualizadas onde contam o livro inteiro (`book/90:16`, `book/92:137`, `book/96:16`, `book/97:76`); `book/15:306` não muda | regra *Never*: contar no arquivo antes de escrever | y |

**Open questions:** none - all resolved or logged above.

---

## User Stories

### P1: O que fica ⭐ MVP

**User Story**: As a leitor que terminou o livro, I want saber o que de cada mecanismo é engenharia anterior aos nomes e o que foi medido so that eu decida o que manter quando a ferramenta trocar de nome — sem depender do termo da estação.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL abrir dizendo que o livro foi escrito no ano em que o que ele descreve ganhou nome (sem falar pela indústria), que os nomes passam (remissão ao cap. 0 §7) e que o fecho lista o que fica  <!-- ubiquitous -->
2. The chapter SHALL trazer uma tabela de **onze linhas e quatro colunas** — prática (com o capítulo), fundamento anterior aos nomes, o que foi medido, relação — cobrindo: quatro casas, contexto canônico (emenda de 16/09, AD-054), placa vs catraca, porteiro/DoR, tarefa atômica com gate, testes como sensores e mutante, Verifier ≠ autor, revisor com evidência, contrato que quebra o build, o andaime decide (emenda de 13/09), tirar um componente a cada modelo novo  <!-- ubiquitous -->
3. WHEN uma célula da tabela cita uma fonte THEN the chapter SHALL usar apenas chaves `[Chave, ano]` que já existem em `docs/referencias.md` — nenhuma chave nova nesta feature, salvo as duas da linha "Contexto canônico (3)", `[Gloaguen et al., 2026]` e `[Lulla et al., 2026]`, criadas na rodada de evidência do cap. 03 (AD-054)  <!-- event-driven -->
4. The chapter SHALL escrever a coluna *Relação* só com as quatro palavras do brief (direta / indireta / analogia / hipótese nossa) com a régua das quatro classes escrita antes da tabela e aplicada linha a linha, e explicar, em prosa, quais linhas são diretas e por quê (16/09, AD-054: 2 diretas — o andaime, em benchmark, e o arquivo de contexto, o artefato e não o conteúdo que o cap. 3 prescreve —, 6 indiretas, 2 analogias, 1 hipótese)  <!-- ubiquitous -->
5. The chapter SHALL responder à regra final do brief — sem os termos *harness engineering* e *loop engineering* o argumento fica de pé — listando os fundamentos que ficam (defesas em camadas, verificação independente, contrato como gate, especificação verificável, sensor externo como condição de parada, menor privilégio, fonte única, ironias da automação, *mutation testing*) e dizendo, com a fonte, que o nome é de fevereiro de 2026 e é convergência, não origem; e, desde 13/09/2026 (AD-045), que a formulação mais detalhada encontrada naquele ano descreve o harness com vocabulário de controle anterior aos nomes (guias e sensores, antecipação e realimentação), com `[Böckeler harness, 2026]`  <!-- ubiquitous -->
6. The chapter SHALL fechar com o loop do cap. 15 §7 como o que mantém a tabela honesta (a cada modelo novo, reavaliar a linha: medir, e tirar o componente só se o modelo o dispensar; manter também é resultado) e com a frase final do livro, que retoma a frase-regra do cap. 0  <!-- ubiquitous -->
7. IF o fecho afirmar uma quantidade sobre o livro (capítulos, linhas, fontes) THEN the chapter SHALL tê-la contado no arquivo antes de escrever, com o `grep` registrado na nota do autor  <!-- unwanted -->
8. The chapter SHALL dizer, em prosa no parágrafo "Uma tabela como essa envelhece…", que nenhuma medição mede o cerco completo e que as diretas medem andaime em benchmark e o arquivo de contexto — remissão ao cap. 1 §3.4 e ao cap. 3 — sem caixa Honestidade: a caixa de uma linha repetia a do cap. 1 (AD-053; AD-054, 16/09/2026)  <!-- ubiquitous -->
9. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0, ≤ 5 páginas impressas no PDF (teto de 3 até 12/11/2026; emenda do fundador), ≤ 4 citações em prosa por bloco (a tabela é estrutural), e o Fecho entre o cap. 15 e "Sobre o autor" no PDF e no sumário do EPUB  <!-- event-driven -->
10. WHEN o fecho entra THEN `docs/sumario.md`, `docs/guia-do-leitor.md`, `book/15:364` ("depois daqui são apêndices"), `book/00:187` ("cinco movimentos") e as contagens de capítulos (`book/90:16`, `book/92:137`, `book/96:16`, `book/97:76`) SHALL ser atualizados, e a coluna "Caps." das fichas citadas SHALL ganhar `16`  <!-- event-driven -->

**Independent Test**: um leitor que terminou o livro aponta, na tabela, o mecanismo que já usa, lê o fundamento e a medição, e diz em uma frase o que manteria se a ferramenta trocasse de nome amanhã.

---

## Edge Cases

- IF uma linha da tabela não tiver medição THEN a célula diz "sem medição" e a relação é "hipótese nossa" — nunca uma fonte encaixada
- IF o texto tender a resumo do livro (recontar os capítulos) THEN volta à forma da tabela: um mecanismo, um fundamento, uma medição
- WHEN o nome *harness engineering* aparecer THEN vem com a fonte e com "parte disso", nunca como nome do método do livro

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| FECHO-01 | P1: abertura — os nomes passam | Specified | Pending |
| FECHO-02 | P1: tabela 11 × 4 (AD-054: linha do contexto canônico) | Done | Verified |
| FECHO-03 | P1: só chaves existentes, salvo as duas da linha do contexto canônico (AD-054) | Done | Verified |
| FECHO-04 | P1: coluna Relação, a régua e as duas diretas (AD-054) | Done | Verified |
| FECHO-05 | P1: sem os nomes, o argumento fica de pé | Specified | Pending |
| FECHO-06 | P1: o loop e a frase final | Specified | Pending |
| FECHO-07 | P1: quantidades contadas no arquivo | Specified | Pending |
| FECHO-08 | P1: limite da tabela em prosa, sem caixa; as diretas são duas (AD-053, AD-054) | Done | Verified |
| FECHO-09 | P1: gates e forma | Specified | Pending |
| FECHO-10 | P1: o que muda fora do capítulo | Specified | Pending |

**Coverage:** 10 total, 0 mapped to tasks, 0 unmapped
