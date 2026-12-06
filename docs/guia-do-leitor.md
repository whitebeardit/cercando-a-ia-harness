# Guia do leitor — conceito, onde vive, como reproduzir

Este guia acompanha o livro capítulo a capítulo. Para cada um: **o conceito** em poucas frases (o mecanismo, não o
argumento nem os casos — isso é o livro); **onde vive** neste repositório e no kit (`whitebeardit/agentic-engineering-kit`,
tag `kit--v0.6.2`, MIT); **reproduza no seu contexto**, em passos que começam pelo que o "Você consegue" do
capítulo pede; e **o que ler** no livro para o porquê.

Convenções: `kit:` é um caminho no kit na tag fixada (`git -C ../kit show kit--v0.6.2:<caminho>`, depois do clone do
passo 2 de "Antes de começar");
`aqui:` é um caminho neste repositório; `captura:` é um arquivo de `assets/saidas/` que o livro imprime — gerado por
comando, nunca digitado. A spec de cada capítulo, em EARS, está em `.specs/features/NNN-*/spec.md` e é o exemplo mais
próximo de como especificar um trabalho antes de executá-lo.

Termos que aparecem antes de serem explicados: **EARS** é um formato de escrever critérios de aceite em frases
fixas ("WHEN … THEN o sistema SHALL …"); **ADR** é um registro de decisão de arquitetura, uma página por decisão;
**enforced-by** é o campo do ADR que diz qual teste ou regra impõe a decisão; **traceId** é o identificador que
acompanha um pedido por todos os serviços; **Codex** é outra ferramenta de agente, com o mesmo setup deste
repositório em `.codex/`.

A lista de artefatos por capítulo é gerada no repositório de construção com
`grep -o -E '(snip: kit:[^ |]+|sh: assets/saidas/[^ |]+)' book/NN-*.md | sort -u` e colada aqui a cada snapshot.

---

## Antes de começar: os três lugares

1. **Instale o plugin** (apêndice D): `claude plugin marketplace add https://github.com/whitebeardit/cercando-a-ia-harness`
   e `claude plugin install kit@cercando-a-ia`. O kit tem um catálogo próprio (`whitebeard-kit`) com os mesmos nomes
   de plugin; os dois valem e o `@` diz de qual você instala — este fixa a versão do livro, o do kit acompanha a mais
   nova.
2. **Implante o enforcement** no seu repositório (apêndice A): `git clone -q --branch kit--v0.6.2
   https://github.com/whitebeardit/agentic-engineering-kit ../kit` e `bash ../kit/apply.sh .` (com `--node-ts` ou
   `--dotnet` para o perfil da sua stack). Nada é sobrescrito; a segunda execução só diz `= mantido`.
3. **Use este repositório como gabarito**: cada mecanismo do livro tem aqui uma instância real, com o conteúdo do
   livro no lugar do conteúdo do seu projeto.

---

## Parte I — Por que cercar

### Cap. 00 — O código ficou barato
**Conceito.** Quando produzir código deixa de ser o gargalo, a pergunta muda de "o agente acertou?" para "o que em
volta dele detecta quando erra?". Confiança passa a vir de artefatos que vivem no repositório — testes que o agente
não edita, contratos que quebram o build, gates — e não de alguém ler tudo.
**Onde vive.** Em todos os capítulos seguintes; aqui, o próprio repositório é a resposta: `aqui: AGENTS.md`,
`.claude/settings.json`, `tools/`.
**Reproduza.** Na próxima tarefa com um agente, anote o que você conferiu antes de aceitar. Separe o que só você
sabe verificar do que uma máquina poderia recusar sozinha. Essa segunda lista é o seu trabalho nos próximos capítulos.
**Leia.** Cap. 00 inteiro (é curto): as duas sensações e a inversão.

### Cap. 01 — IA é amplificador: fundação antes do agente
**Conceito.** O agente amplifica o que o repositório já é. Quatro perguntas dizem se há fundação: a branch principal
está protegida e só recebe merge por pull request? a suíte fica vermelha quando uma regra é violada? a esteira
bloqueia o merge ou só avisa? as mudanças são pequenas?
**Onde vive.** `kit: docs/fases-checklist.md` (fase 0). Neste repositório: `.githooks/pre-commit`,
`.github/workflows/` (no repositório de construção — o CI constrói o livro) e `.claude/hooks/check-commit.sh`.
**Reproduza.** (1) Mostre a proteção da branch (no GitHub: configurações do repositório, item *Branches*) e o
último merge por PR. (2) Rode a suíte e anote o tempo; inverta
uma asserção de regra de negócio e rode de novo. (3) Abra um PR com a asserção invertida: a esteira impediu?
(4) `git log --shortstat` dos últimos trinta dias: qual o tamanho mediano de uma mudança? Registre as quatro
respostas com data e o que o agente pode fazer enquanto a primeira que falha não é corrigida.
**Leia.** Cap. 01, seções sobre as quatro perguntas e o caso do serviço real.

## Parte II — Garantias que um repositório consegue dar

### Cap. 02 — Onde cada coisa vive
**Conceito.** Toda informação tem uma casa: o repositório (o que muda com o código e vale sempre), o vault (o que
cruza serviços e é lido, não copiado), o gerado (o que nasce de um comando e ninguém edita) e a organização (o que
o desenvolvedor não pode desligar). Uma regra de decisão diz qual: quem quebra se isso mudar?
**Onde vive.** `kit: templates/AGENTS.root.md` (o contexto do diretório-pai), `kit: rules/contracts.md` (regra
por caminho); `captura: enrichment-lab-tree.txt` (a árvore do laboratório),
`captura: lab-generated.txt` (o documento gerado conferido por comando). Aqui: `AGENTS.md › Onde estão as
regras`, `.private/` (gitignorado: o que é da máquina), `build/` (gerado, ignorado).
**Reproduza.** Para cada arquivo de contexto que você tem, responda: quem quebra se mudar? vale sempre ou só em
alguns caminhos? dá para gerar? quem lê e quando? Um `AGENTS.md` de até 150 linhas que **aponta** para o resto;
toda regra de negócio num arquivo do serviço dono; nada gerado editado à mão.
**Leia.** Cap. 02, a tabela das quatro casas e a regra de decisão.

### Cap. 03 — AGENTS.md: o que o agente não adivinha
**Conceito.** O agente começa toda sessão sem memória. O contexto canônico existe para dizer o que ele não adivinha:
comandos com o custo medido, definição de pronto, armadilhas ("X parece Y, mas Z"), endereços das regras, processo,
matriz de testes e o *Never*. Prosa que o código contradiz perde para o código.
**Onde vive.** `kit: templates/AGENTS.md`, `kit: templates/CLAUDE.md`, `kit: samples/enrichment-lab/AGENTS.md`;
`captura: livro-agents-md-gotchas.txt`. Aqui: `AGENTS.md` (as sete seções, sobre este livro) e `CLAUDE.md` (uma
linha que o importa mais o que é só do Claude Code).
**Reproduza.** Escreva as sete seções: uma linha do que é; comandos com tempo medido hoje; a frase de "acabou" com
os artefatos que provam; os cinco últimos incidentes em uma linha cada; só endereços para as regras; processo e
tabela de testes; e o *Never* — cada linha dele é candidata a virar hook no capítulo 4. Curto o bastante para ser
lido inteiro no começo de toda sessão.
**Leia.** Cap. 03, o esqueleto das sete seções e a regra "código vence prosa".

### Cap. 04 — Hooks, permissões e rules: placa vs catraca
**Conceito.** Um "nunca" escrito é uma placa: o agente lê e pode ignorar. Catraca é o que impede a ação: um hook que
devolve `exit 2` antes de a ferramenta agir; uma permissão `deny` que nem pergunta; configuração da organização que
o desenvolvedor não remove; e o PR, que vale sem agente nenhum. Cada camada é mais difícil de desligar que a
anterior.
**Onde vive.** `kit: hooks/protect-paths.sh` (caminhos que o agente não escreve), `kit: hooks/guard-bash.sh`
(comandos que não executa), `kit: templates/.claude/settings.json` (permissões e o bloco `hooks`),
`kit: rules/legacy.md` (regra por caminho), `kit: docs/cursor-paridade.md` (o que cada ferramenta impõe);
`captura: lab-hooks-matriz.txt` (a matriz de testes dos hooks, rodada). Aqui:
`.claude/settings.json` (o `deny` e os três hooks registrados), `.claude/hooks/check-forbidden-names.sh`,
`.claude/hooks/check-commit.sh`; `captura: livro-hook-bloqueio.txt` (o hook bloqueando de verdade),
`captura: livro-settings.txt`.
**Reproduza.** (1) Classifique cada linha do seu *Never*: placa, hook, `deny`, gerenciada ou PR. (2) Copie o arquivo
completo de `kit: hooks/protect-paths.sh` ou `guard-bash.sh` (nunca o trecho impresso), troque a lista e registre no
bloco `hooks` do `settings.json` — o bloco inteiro está em `kit: templates/.claude/settings.json`. (3) Prove: JSON no
stdin, `exit 2` na saída — com um caminho que a lista do hook casa (por exemplo `file_path` igual a `.env` para o
`protect-paths.sh`; o hook de nomes deste repositório só vigia `book/`, `assets/`, `.specs/`, `docs/`, `tools/` e
`.claude/`); para o hook de comando, o JSON traz `command` no lugar de `file_path`. (4) Escreva o
`deny` do que não deve nem ser perguntado (segredos, push forçado): a ordem é deny, ask, allow. (5) Confira a
quarta catraca lendo as regras da branch principal na plataforma (configurações do repositório no GitHub, itens
*Branches* e *Rules*): pull request obrigatório, o check da esteira marcado como obrigatório, push forçado bloqueado.
O pre-commit (o `.githooks/pre-commit` deste repositório é um exemplo; ative com `git config core.hooksPath
.githooks`) e o workflow de CI só viram catraca com essa regra ligada — sem ela, os dois apenas avisam. Sem `.private/blocklist.txt`, o hook de nomes
deste repositório avisa que só as regras genéricas valem — crie a sua lista antes de confiar nele.
**Leia.** Cap. 04, a tabela das camadas e as duas propriedades do `deny`.

### Cap. 05 — Regra de negócio com ID rastreável
**Conceito.** Uma regra de negócio existe quando o mesmo ID aparece em quatro lugares: no documento (o enunciado, em
EARS, com a confiança declarada), no código (onde vive), no teste (um por cláusula) e na exceção (o ID quando é
violada). Sem os quatro, a regra é folclore.
**Onde vive.** `kit: skills/regras-de-negocio/SKILL.md` (como escrever uma), `kit: samples/enrichment-lab/docs/
regras/enriquecimento.md` (o documento), `src/domain/cliente/specifications/evento-elegivel-para-merge.ts`
(o código), `src/domain/cliente/cliente.entity.ts` (onde a regra é aplicada),
`src/__tests__/unit/RN_ENR_004.merge-por-unidade.unit.test.ts` (o teste com o ID no nome),
`src/domain/errors/domain-rule-violation.ts` (a exceção), `src/__tests__/unit/arquitetura.unit.test.ts` e
`.dependency-cruiser.cjs` (o domínio puro, imposto). `captura: des-merge-tests.txt` (fica com o texto).
**Reproduza.** Escolha a regra que mais dói. Dê um ID. Escreva o enunciado em EARS num arquivo `docs/regras/`.
Ponha o ID no nome da classe ou função que a implementa, no nome do teste e na mensagem da exceção.
`grep -rn <ID>` tem de achar os quatro. Peça ao agente uma mudança nessa regra e veja o teste acusar.
**Leia.** Cap. 05, os quatro lugares e o exemplo do laboratório.

### Cap. 06 — Contratos: o que o runtime valida e o que o CI diff-a
**Conceito.** Contrato é código: vive no repositório dono, é validado em runtime nos dois sentidos (o que não está
no contrato não entra nem sai), é comparado no CI a cada mudança e só muda por versão. Decisão de arquitetura sem
enforcement é opinião.
**Onde vive.** `kit: rules/contracts.md` (regra por caminho que acorda quando o agente toca um contrato),
`kit: samples/enrichment-lab/src/contracts/asyncapi.yaml`, `src/domain/cliente/events/cliente-atualizado.v1.ts`,
`docs/adr/0003-dominio-puro.md` (ADR com `enforced-by`); `captura: lab-contrato-400.txt` (o contrato recusando um
campo a mais), `captura: lab-contrato-500.txt` (os dois casos do teste de resposta). Aqui: o revisor de contrato vem do plugin (`contract-reviewer`).
**Reproduza.** (1) Localize o contrato de cada coisa que outro sistema consome; se não existe como arquivo, escreva.
(2) Ligue a validação de runtime de request e response, ou um schema na borda. (3) Um diff de contrato no CI que
falha em quebra. (4) Instale a rule por caminho do kit. (5) Liste consumidores antes de mudar, com o revisor de
contrato. (6) Dê `enforced-by` aos ADRs que importam.
**Leia.** Cap. 06, os dois sentidos da validação e o diff no CI.

### Cap. 07 — Testes como sensores; legado: congelar antes de mexer
**Conceito.** Teste é sensor: mede uma coisa com nome, e o nome é a regra ou o comportamento vigiado. Suíte verde
que não sente nada é enfeite. No legado sem sensor, o primeiro passo é congelar o comportamento atual com um
characterization test cujo baseline só um humano aprova — e o hook impede o agente de reescrevê-lo.
**Onde vive.** `kit: samples/enrichment-lab/jest/sequencer-reverso.cjs` (a suíte ao contrário),
`eslint.config.mjs` (nomes de teste impostos), `legacy/calcula-apto.js` e `src/__tests__/unit/legacy/
calcula-apto.characterization.unit.test.ts` com o `__snapshots__/*.snap` (o baseline), `AGENTS.md` do laboratório;
`captura: lab-characterization-primeira.txt` (a primeira execução falhando sem baseline),
`captura: lab-characterization-verde.txt` (a suíte com o baseline aprovado). O hook que protege o baseline é
`kit: hooks/protect-paths.sh`.
**Reproduza.** (1) Nomeie cada teste pelo que vigia e faça o executor recusar nome sem regra. (2) Um teste de
integração com a aplicação real, o validador de contrato ativo e o transporte falso. (3) Cobertura como piso, não
como meta. (4) No legado: characterization test com semente fixa, primeira execução falhando, baseline aprovado por
uma pessoa fora do gate. (5) Severidade em rampa, um degrau por vez, com dono e data.
**Leia.** Cap. 07, "teste é sensor" e o roteiro do characterization test.

## Parte III — Do card ao PR

### Cap. 08 — Definition of Ready e o porteiro
**Conceito.** Um card de uma linha entregue ao agente é o erro mais comum. O porteiro aplica um Definition of
Ready, **devolve o card com a lista do que falta** em vez de preencher pelo dono, e só então dimensiona e passa o
briefing para a spec.
**Onde vive.** `kit: docs/definition-of-ready.md` (os oito campos), `kit: skills/card-intake/SKILL.md` (o porteiro
ligado ao Jira ou ClickUp), `kit: samples/enrichment-lab/.specs/features/001-merge-por-unidade/spec.md`. Aqui:
`docs/definition-of-ready-capitulo.md` (o DoR de capítulo), `.claude/skills/chapter-intake/SKILL.md` (o porteiro
deste livro); `captura: livro-intake-cap02.txt` (o começo de um intake real).
**Reproduza.** (1) Escreva o DoR do seu time: até dez campos, cada um com "sem isso…". (2) Escolha o porteiro: uma
pessoa com a checklist, ou a skill do kit. (3) Dimensione o último card que entrou. (4) Produza o briefing do card
que passou. (5) Teste o porteiro com um card de uma linha: se ele preencheu em vez de devolver, está quebrado.
**Leia.** Cap. 08, o DoR e a frase que fecha o porteiro.

### Cap. 09 — Do plano ao Verifier
**Conceito.** Entre "o quê" e "como" há um gate humano; entre "como" e "pronto" há um verificador que nunca é o
autor; e o que ele descobre vira lição em arquivo gerado, não memória.
**Onde vive.** O método é o `tlc-spec-driven` (instalado como dependência do plugin): spec → design → tasks →
validação. `kit: samples/enrichment-lab/.specs/features/001-merge-por-unidade/tasks.md`, `validation.md` e
`verification.md` (o relatório do Verifier); `captura: tlc-validador-mutante.txt` (o validador da spec contra um mutante). Aqui:
`.specs/features/NNN-*/spec.md` de cada capítulo, `.specs/STATE.md` (decisões AD-NNN) e `.specs/LESSONS.md`
(lições, mantidas por script).
**Reproduza.** Para o próximo card: spec com critérios de aceite em EARS; validador de spec e de tarefas; tarefas
atômicas com commit por tarefa; validação por quem não implementou, critério por critério, com arquivo e linha;
lição registrada pelo script quando um gate acender.
**Leia.** Cap. 09, o gate humano e o formato do Verifier.

### Cap. 10 — Revisor independente e evidência
**Conceito.** Quem escreveu não confere. O revisor — agente ou pessoa — devolve achados com arquivo, linha,
severidade e como provar; e toda afirmação factual tem uma classe de evidência: sem fonte, é zero.
**Onde vive.** `kit: agents/code-reviewer.md`, `kit: agents/contract-reviewer.md` (sem ferramenta de escrita).
Aqui: `.claude/agents/book-reviewer.md` (gate A–F, "evidência ou zero"), `.claude/agents/evidence-checker.md`,
`docs/politica-de-evidencia.md` (classes A–D); `captura: livro-rodadas.txt` (quantas rodadas cada capítulo
precisou), `captura: livro-validation-cap08.txt` (o resumo real de uma revisão).
**Reproduza.** (1) O checklist do repositório em ordem de severidade, a partir dos últimos incidentes. (2) O revisor
como agente sem escrita, alimentado pelo diff. (3) Exija o formato: arquivo, linha, severidade, problema, como
provar. (4) Escreva "precisa de humano em". (5) Classifique a descrição do PR em A/B/C/D e devolva o que não tem
fonte.
**Leia.** Cap. 10, o formato do achado e as classes de evidência.

## Parte IV — Sensores em produção

### Cap. 11 — Ruído → sinal: telemetria com dono e custo
**Conceito.** Telemetria custa dinheiro e atenção. Cada sinal precisa responder quem consome, quem é dono e quanto
custa; o que não responde é ruído, que se corta dizendo o que deixa de ser visto. Alarme só existe quando alguém
confirmou que recebe.
**Onde vive.** `kit: agents/telemetry-cost-auditor.md`, `kit: agents/alert-auditor.md` (só leem e medem),
`kit: docs/observability-fixtures/runs/*.md` (execuções de exemplo).
**Reproduza.** (1) Inventarie o que o sistema emite, com intervalo, destino e unidade cobrada. (2) Escreva a regra
de emissão. (3) Exija consumidor e dono por família de métrica. (4) Prove que o alarme chega a alguém. (5) Prefira o
alarme nativo. (6) Meça antes de cortar e declare a cegueira.
**Leia.** Cap. 11, a regra de emissão e a lista de cortes.

### Cap. 12 — Sub-agentes de logs e traceId
**Conceito.** Achar um pedido em produção é um procedimento, não talento: logs primeiro, a flag de amostragem antes
de culpar retenção, traces depois, linha do tempo pelos nomes de evento — e o procedimento tem uma implementação
só, com testes, que a interface, o assistente e a linha de comando chamam.
**Onde vive.** `kit: agents/trace-finder.md`, `kit: templates/debug-prod.md` (o roteiro com coordenadas e
"sintoma → primeiro movimento"), `kit: docs/observability-fixtures/runs/trace-finder.md`. Aqui:
`tools/lab-trace-finder.cjs` (o script que produz a captura), `captura: lab-trace-finder.txt`.
**Reproduza.** (1) Comece pelos logs e leia a flag de amostragem. (2) Reconstrua a linha do tempo pelos nomes de
evento. (3) Force um trace com a flag ligada, uma requisição por vez. (4) Recuse o que não é identificador.
(5) Uma implementação só da busca, com testes. (6) Preencha o `debug-prod.md` do seu serviço.
**Leia.** Cap. 12, a ordem logs → flag → traces e o roteiro de produção.

## Parte V — Escalar

### Cap. 13 — O kit como plugin
**Conceito.** Setup que se repete no segundo repositório vira pacote, não cópia. O plugin distribui a forma e
avisa; o repositório impõe o conteúdo e bloqueia. Os dois só valem numa ref de git que alguém escolheu pinar ou
rastrear — e escreveu por quê.
**Onde vive.** `kit: .claude-plugin/plugin.json` (a dependência declarada), `kit: hooks/hooks.json` e
`kit: hooks/tlc-version.sh` (o hook que avisa e nunca instala), `kit: apply.sh` (implanta sem sobrescrever),
`kit: templates/.claude/settings.json`. Aqui: `.claude-plugin/marketplace.json` (o catálogo: `kit` pinado em tag e commit,
`tlc` rastreando `main`), `.claude/settings.json` (`extraKnownMarketplaces` e `enabledPlugins`);
`captura: livro-marketplace-kit.txt`, `livro-marketplace-tlc.txt`, `livro-plugins.txt`.
**Reproduza.** (1) Inventarie o que existe igual em dois repositórios e dê a cada arquivo uma rota: pessoa ou
repositório. (2) Publique um catálogo com fonte e `ref` explícitas. (3) Escreva a razão ao lado de cada entrada.
(4) Declare no `settings.json` o catálogo e os plugins esperados. (5) Implante com o instalador e prove pela segunda
execução. (6) Uma catraca na dependência que rastreia. (7) O procedimento de desligar, não o de remover.
**Leia.** Cap. 13, as duas rotas de entrega e a seção 7 (este repositório como segundo repositório).

### Cap. 14 — Governança por ondas e multi-repo
**Conceito.** Quando um card cruza serviços, o critério vive no repositório dono do contrato, e a ordem em que os
repositórios se movem é decidida antes do primeiro PR, não durante.
**Onde vive.** `kit: agents/impact-analyzer.md`, `kit: templates/AGENTS.root.md` (o contexto do diretório-pai),
`kit: docs/tlc-adaptacao.md`, `kit: README.md` (a seção de manutenção do kit); `captura: livro-agents-root.txt` (uma medição no disco do autor — não é reproduzível
e diz isso).
**Reproduza.** (1) A ordem entre os seus serviços numa linha, num `AGENTS.md` do diretório-pai. (2) O dono do
contrato nomeado antes da spec. (3) Levantamento de impacto antes do desenho. (4) Critério de passagem de onda como
lista. (5) Bloqueios com lado, dono e data. (6) A data em que as lições sobem para o kit.
**Leia.** Cap. 14, o dono do contrato e as ondas.

### Cap. 15 — Quando (não) escalar: 7 fases e loops
**Conceito.** Nada avança sem critério de saída, e um critério que não pode autorizar a parada não é critério, é
calendário. Cada fase tem entrada, saída, sensor e a opção "não avançar" com dono.
**Onde vive.** `kit: docs/fases-checklist.md` (as sete fases, inteiras no apêndice C), `kit: docs/licoes-do-metodo.md`;
`captura: livro-fase-5.txt` (o que o kit entrega e o que só promete).
**Reproduza.** (1) Descubra em que fase está e escreva o critério de saída. (2) O de entrada junto. (3) "Não
avançar" na lista de resultados, com dono. (4) Prove que o sensor recebe antes de dar a fase por concluída. (5) Um
gatilho para cada coisa que decidiu não escalar. (6) A data em que o seu contexto vai encolher.
**Leia.** Cap. 15, a coluna das fases e os loops.

## Fecho — O que fica quando os nomes passarem
**Conceito.** Os nomes das práticas trocam como os das ferramentas; o que fica é engenharia anterior a eles. Uma
tabela de onze linhas diz, por mecanismo, o fundamento mais velho que o termo, o que foi medido e que relação há
entre os dois — direta, indireta, analogia ou hipótese nossa.
**Onde vive.** A tabela do fecho; as fichas em `docs/referencias.md` (Apêndice H).
**Reproduza.** Aponte na tabela o mecanismo que você já usa; leia o fundamento e a medição; escreva em uma frase o
que manteria se a ferramenta trocasse de nome amanhã. Depois, o loop do cap. 15: a cada modelo novo, tire um
componente e meça.
**Leia.** O fecho inteiro.

## Apêndices

- **A — A árvore de referência.** Os treze arquivos que `apply.sh` deixa num diretório vazio, com o que cada um faz e a
  ordem de preenchimento. `captura: livro-arvore-referencia.txt` (o clone e o instalador rodando de verdade).
- **B — Os modelos.** Onde cada modelo do kit foi impresso e os trechos que ficaram de fora: `kit: docs/adr/
  0000-template.md`, o bloco `hooks` de `kit: templates/.claude/settings.json`, `kit: templates/debug-prod.md`.
- **C — Checklists por fase.** `kit: docs/fases-checklist.md`, inteiro.
- **D — O kit como plugin.** Os dois comandos de instalação, o que vem dentro do plugin e o que não vem; a entrada
  pinada do catálogo em `captura: livro-marketplace-kit.txt`.
- **E — Perfil Node/TypeScript.** O laboratório `kit: samples/enrichment-lab/` mecanismo a mecanismo; comece com
  `apply.sh <repo> --claude --node-ts`. Os trechos do serviço real ficam com o texto.
- **F — Perfil .NET.** `kit: samples/orders-sample/`; comece com `apply.sh <repo> --dotnet`.
- **G — Glossário.** O vocabulário do livro; os termos dos artefatos apontam para o mecanismo.
- **H — Fontes.** As referências verificadas estão em `aqui: docs/referencias.md`, com o que cada uma diz e não diz;
  a bibliografia gerada em `docs/bibliografia.md`; as licenças em `NOTICE.md`; a errata em `docs/errata.md`.

---

## O que este repositório roda sem o texto, e o que não roda

`make harness-check` roda o que vale sem `book/`: `tools/check-capturas.py` (o comando impresso numa captura é o
executado), sintaxe de hooks e scripts, `settings.json` e catálogo válidos, paridade Claude/Codex, e o hook de
nomes na árvore inteira. `make check` e `make all` constroem o livro e precisam do texto: aqui, `make` explica e
para. Os gates que leem `book/` (`check-evidence`, `check-forbidden-words`, `check-code-width`, `check-remissoes`,
`check-citations`, `check-figures`, `check-forma`) estão em `tools/` para você ler e adaptar: os três primeiros
são portáveis como estão.

## O que copiar para o seu repositório, e o que adaptar

- **Copie e adapte a lista**: `.claude/settings.json` (o bloco `permissions` e a forma dos hooks),
  `.claude/hooks/check-forbidden-names.sh` (crie `.private/blocklist.txt` antes de confiar nele; ajuste `in_scope`
  para os seus diretórios), `.claude/hooks/check-commit.sh` (a recusa de `--no-verify` e `-n` é universal; o filtro
  de caminhos é seu), `.githooks/pre-commit`, `.claude-plugin/marketplace.json` (modelo de catálogo),
  `tools/check-forbidden-words.py` (troque a lista), `tools/check-code-width.py` (troque o máximo),
  `tools/check-capturas.py` (vale para qualquer README com blocos de terminal), `tools/kitpath.py` (caminho de
  máquina num arquivo gitignorado, nunca no git).
- **Copie a forma, escreva o conteúdo**: `AGENTS.md` e `CLAUDE.md`; `.claude/agents/book-reviewer.md` (autor ≠
  revisor, evidência ou zero, saída com severidade) e `leitor-teste.md` (persona mínima antes do revisor);
  `.claude/skills/chapter-intake/SKILL.md` (porteiro que para); `docs/politica-de-evidencia.md`;
  `docs/definition-of-ready-capitulo.md`; `.specs/STATE.md` (decision log) e `.specs/LESSONS.md`;
  `tools/snapshot-publico.sh` (o script que publica é o script que se verifica).
- **Ignore**: o que constrói o livro — `tools/inject.py`, `capture-tree.sh`, `bibliografia.py`, `sanitize-des.py`,
  os gates de figura, remissão, citação e forma, capa e PDF, `filters/`, `Makefile` (menos `harness-check`),
  `book.yaml`, `styles/`, `assets/fonts/`, `.claude/hooks/build-chapter.sh`, a skill `case-sanitizer`.

## O que é privado, e por quê

O texto, as figuras e a capa são o livro. Os trechos do serviço real (`assets/des/`, capturas `des-*`) são de um
cliente e ficam com o texto. Os registros de revisão de cada capítulo (`context.md`, `design.md`, `tasks.md`,
`validation.md`, `leitor-teste.md`) citam a prosa e detalhes do cliente; o que os capítulos 8 e 10 imprimem deles
está em `assets/saidas/`. As autorizações nominais e a entrevista de biografia são documentos privados. A blocklist
de nomes, o mapa de sanitização e os caminhos de máquina ficam em `.private/`, fora do git, e o hook de nomes avisa
quando ela não existe.
