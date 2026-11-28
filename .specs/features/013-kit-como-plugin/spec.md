> **Nota de 10/09/2026 (revisão externa contra-verificada, plano `2026-09-10-revisao-externa-gpt-cap-13.md`)**: as
> referências a `kit--v0.5.0`/`v0.5.1` neste documento são históricas; o capítulo está em `kit--v0.5.2`. A rodada de
> 10/09 corrigiu o que o texto dizia sobre o instalador (quatro defeitos provados por experimento na tag; issues kit#10–#12
> para a v0.5.3), os escopos de instalação, a atualização não automática do catálogo de terceiros, o sensor de versão
> e a política desligar × remover com a ferramenta atual.

# Capítulo 13 — O kit como plugin Specification

> Emenda de 14/09/2026 (bump para a `kit--v0.5.6`): o `apply.sh` confere os destinos antes de escrever, recusa link
> simbólico, avisa divergência e ganhou `--check`/`--diff`; o hook de versão ordena, diz quando não verificou e cita o
> catálogo. PLUG-04, PLUG-05 e o AC-8 descrevem a tag nova.
>
> Emenda de 14/09/2026 (bump para a `kit--v0.5.7`/`v0.5.8`): o hook de versão só chama 404 de "caminho mudou"; sem rede,
> sem resposta a tempo, limite de requisições ou erro do servidor, diz que não verificou e, se houver, de quando é a
> resposta guardada (kit #30). A §4 e o item 6 do "Você consegue" dizem isso.


**Intake**: `context.md` (DoR completo) · **Tamanho**: Large · Abre a Parte V — Escalar

## Problem Statement

O leitor montou o setup de agentes num repositório: contexto canônico, hooks que bloqueiam, regras por caminho,
skills, agentes. Agora existe um segundo repositório, e a resposta óbvia é copiar. A cópia não custa tempo — custa
**versão**: seis meses depois ninguém sabe qual repositório tem o hook velho, e a correção feita num deles não
alcança os outros. O capítulo troca a cópia por duas rotas de entrega com donos e gates diferentes: o que viaja com
a pessoa (plugin, instalado de uma ref de git, que **avisa**) e o que viaja no repositório (enforcement versionado,
revisado em PR, que **bloqueia**).

## Goals

- [ ] O leitor classifica cada artefato do seu setup numa das duas rotas, pela pergunta "quem quebra se faltar?".
- [ ] O leitor publica um marketplace com fonte e ref explícitas, sabendo o preço de pinar e o de rastrear.
- [ ] O leitor prova a instalação pelo bloqueio acontecendo, não pela lista de arquivos que apareceram.

## Out of Scope

| Feature | Reason |
| ------- | ------ |
| Casas da informação e a regra de decisão | cap. 02 — o cap. 13 começa depois da regra |
| Modelo de eventos de hook, exit 2, precedência, managed settings, sandbox | cap. 04 |
| A tabela de paridade Claude × Cursor | publicada inteira no cap. 04 |
| `AGENTS.root.md`, ondas, multi-repo, `tlc-adaptacao.md` | cap. 14 — o 13 para no **segundo** repositório |
| Quando (não) escalar, as 7 fases | cap. 15 |
| O que cada agente e skill do kit faz | apêndice D — aqui eles são carga, não conteúdo |

---

## Assumptions & Open Questions

| Assumption / decision | Chosen default | Rationale | Confirmed? |
| --------------------- | -------------- | --------- | ---------- |
| Eixo do capítulo | caso 10, inédito no livro | é o único dos quatro nunca publicado | y |
| Caso 9 | entra **em prosa**, sem caixa | já está encaixotado no cap. 02; re-encaixotar é repetição | y |
| Casos 17 e 18 | só por linhas de fonte **inéditas** | os caps. 01 e 02 já usaram outras linhas do mesmo arquivo | y |
| Caso novo `livro-03` | registrado no inventário nesta feature | este repo é o 2º repo **e** o marketplace; é a prova reprodutível | y |
| Lições do livro no kit | **consertadas antes** de escrever (kit v0.5.0) | decisão do fundador em 31/08: contar a história resolvida | y |
| `kit_ref` | `kit--v0.5.0`; não-regressão provada por `make stats` antes/depois | o kit v0.5 só acrescenta arquivo | y |
| Instalação por clone | o capítulo **nega** explicitamente: o repo carrega a lista, a instalação é um comando | `[Claude Code plugins, 2026]`, coluna "o que NÃO diz" | y |
| Vocabulário de pino | `ref` = branch/tag; `sha` = commit; marketplace aceita `ref`, não `sha` | mesma ficha | y |
| Figura | só o diagrama `duas-rotas` | decisão do fundador em 31/08 | y |

**Open questions:** none - all resolved or logged above.

### Implicit-requirement dimensions (Large: cada dimensão vira requisito ou N/A)

| Dimension | Resolution |
| --------- | ---------- |
| Input validation & bounds | PLUG-05 (o script valida flag, diretório e link simbólico nos destinos, e só isso — o gate é o PR) |
| Failure / partial-failure states | PLUG-06 (rollback: desligar, nunca remover — remover apaga os tokens) |
| Idempotency / retry | PLUG-05 (segunda execução só imprime `= mantido`, com aviso quando o arquivo difere do kit; `--check` compara) |
| Auth boundaries & rate limits | PLUG-03 (o marketplace só é honrado após o diálogo de confiança da pasta) |
| Concurrency / ordering | N/A |
| Data lifecycle / expiry | PLUG-03 (pinar × rastrear; tag pode ser movida; sem lockfile) |
| Observability | PLUG-04 (o hook do plugin avisa: ausente, duplicado, atrasado, caminho mudou, não verificado) |
| External-dependency failure | PLUG-04 (sem rede, timeout ou HTTP que não seja 404 — limite, 5xx: "não verificado", com a data da última resposta, se houver; só 404 é "caminho mudou", desde a `kit--v0.5.7`) |
| State-transition integrity | PLUG-06 (o pacote leva código, não estado) |
| Personal data | N/A |

---

## User Stories

### P1: Distribuir o setup sem clonar o setup ⭐ MVP

**User Story**: As a tech lead com um segundo repositório na frente, I want distribuir o setup de agentes como pacote versionado em vez de copiar arquivos so that a correção feita uma vez alcance todos os repositórios e ninguém precise adivinhar qual deles está velho.

**Acceptance Criteria** (each line is one EARS pattern):
1. The chapter SHALL apresentar as duas rotas de entrega (o que viaja com a pessoa × o que viaja no repositório) com a pergunta de decisão "quem quebra se faltar — o desenvolvedor ou o repositório?", uma figura e um artefato real por rota  <!-- ubiquitous -->
2. WHEN o capítulo trata do manifesto THEN the chapter SHALL mostrar as duas escolhas de coordenada (pinar uma ref × rastrear um branch) com o preço de cada uma, usando `ref` e `sha` com o significado da documentação  <!-- event-driven -->
3. IF o texto afirmar o que o repositório entrega a quem clona THEN the chapter SHALL dizer que ele carrega a lista e a intenção, e que a instalação continua sendo um comando de cada pessoa  <!-- unwanted-behavior -->
4. The chapter SHALL mostrar que um hook que viaja no plugin só pode avisar — nunca instalar nem bloquear — e nomear os avisos, incluindo o caso em que o upstream muda de caminho e o de não ter verificado (emenda de 20/11/2026: o critério dizia "os cinco avisos"; em `kit--v0.5.9` o script distingue seis estados, ausente, duplicado, atrasado, versão não comparável, caminho mudado e não verificado, e o capítulo deixou de contá-los)  <!-- ubiquitous -->
5. The chapter SHALL mostrar a política de implantação sem sobrescrever (`+ criado` / `= mantido`), com a segunda execução como teste, e SHALL registrar que a instalação só está feita quando o bloqueio acontece  <!-- ubiquitous -->
6. The chapter SHALL nomear três preços do pacote: ele leva código e não estado; a primeira aplicação num alvo com história diverge; e desinstalar não é o inverso de instalar  <!-- ubiquitous -->
7. WHEN o capítulo narra o caso 18 THEN the chapter SHALL parafrasear a versão da instância, sem citar a string exata  <!-- event-driven -->
8. The chapter SHALL declarar numa caixa Honestidade, no fim da §7 e antes do "Você consegue", as lacunas que mudam o que o leitor faz ao instalar (emenda de 20/11/2026: eram duas; a caixa ganhou a terceira, o PR decidido só em 19/11/2026): o script não atualiza o que envelheceu e o aviso não separa o antigo do adaptado; a paridade parcial do Cursor (o motor fora do mecanismo de dependência). O canal de mão única e o drift na própria ref são bastidor da produção e ficam em `.specs/` (AD-053, 16/09/2026)  <!-- ubiquitous -->
9. WHEN `make check` e `make all validate` rodam THEN the chapter SHALL passar com exit 0, ≤ 16 páginas, e sem repetir trecho já publicado dos caps. 02 e 04  <!-- event-driven -->
10. The chapter SHALL trazer, na seção 3, o momento de instalar (AD-042, 12/09/2026): os dois comandos, a prova positiva por `plugin list`/`plugin details`, a escolha entre os dois catálogos e as duas linhas de segurança (MCPs sobem com o plugin; ler os cinco hooks antes) — e, na seção 2, a divisão de permissões dos nove sub-agentes; a repetição dos dois comandos com o apêndice D.1 é deliberada (o apêndice é referência; o capítulo, o momento).

**Independent Test**: o leitor pega dois repositórios seus, escreve a rota de cada artefato do setup, publica um
marketplace com ref explícita, roda o script duas vezes (a segunda só com `= mantido`) e prova a instalação tentando
uma escrita que deve ser bloqueada.

---

## Edge Cases

- IF o manifesto declarar dependência com faixa de versão THEN a resolução exige tags no formato `{plugin-name}--v{version}` no repositório da dependência
- IF a mesma dependência puder ser pinada ou rastreada THEN a decisão vai escrita ao lado da entrada, não na cabeça de quem escolheu
- WHEN um plugin precisa sair THEN desligar (`enabled: false`), nunca remover — remover apaga as credenciais

---

## Requirement Traceability

| Requirement ID | Story | Phase | Status |
| -------------- | ----- | ----- | ------ |
| PLUG-01 | P1: as duas rotas, com figura e artefato por rota | Verified | Verified |
| PLUG-02 | P1: pinar × rastrear, com o vocabulário da fonte | Verified | Verified |
| PLUG-03 | P1: o que o repo entrega a quem clona (a lista, não a instalação) | Verified | Verified |
| PLUG-04 | P1: o hook do plugin avisa, nunca instala; os avisos | Verified | Verified |
| PLUG-05 | P1: implantar sem sobrescrever; a instalação se prova pelo bloqueio | Verified | Verified |
| PLUG-06 | P1: os três preços do pacote | Verified | Verified |
| PLUG-07 | P1: caso 18 parafraseado | Verified | Verified |
| PLUG-08 | P1: as lacunas que mudam a instalação, no fim da §7 (AD-053) | Done | Verified |
| PLUG-09 | P1: gates verdes, forma e não-repetição | Verified | Verified |
| PLUG-10 | P1: o momento de instalar na seção 3 e as permissões dos agentes na seção 2 (AD-042) | Verified | Verified |

**ID format:** `[CATEGORY]-[NUMBER]` · **Status values:** Pending → In Design → In Tasks → Implementing → Verified
**Coverage:** 10 total, 10 mapped to tasks, 0 unmapped

---

## Success Criteria

- [ ] `validation.md` do `book-reviewer` com PASS e `reviewer` ≠ `author`; `leitor-teste.md` com placar.
- [ ] `make chapter N=13` e `make all` exit 0; epubcheck 0 erros; ≤ 16 páginas no PDF.
- [ ] Nenhuma diretiva repete trecho publicado; nenhuma afirmação sobre plugins fora do que a ficha sustenta.
