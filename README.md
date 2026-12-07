# Cercando a IA — o harness do livro

Este repositório é o ferramental com que o livro *Cercando a IA — como preparar um repositório para a
inteligência artificial desenvolver com engenharia de verdade* (Almerindo Rehem, Whitebeard, 2026) foi
construído — o *harness*: os hooks, permissões, agentes, gates e specs que cercam o trabalho — e é também o
exemplo completo de aplicação do **kit** que o livro ensina, o "segundo repositório" do capítulo 13. O texto do livro é vendido (Amazon KDP, e-book e impresso) e **não está aqui**: o que está aqui é
tudo o que o livro aponta e você pode usar, copiar e reproduzir.

Três lugares, três papéis:

| Onde | O que é | Para quê |
|---|---|---|
| O livro | o texto: o porquê de cada mecanismo, os casos reais, o "você consegue" de cada capítulo | ler |
| Este repositório (`cercando-a-ia-harness`) | hooks, permissões, agentes, skills, gates, specs, capturas — o método aplicado a um projeto real, o próprio livro | ver funcionando e copiar |
| O kit (`whitebeardit/agentic-engineering-kit`, MIT) | os modelos, hooks, agentes, skills e dois laboratórios que o livro imprime, na tag `kit--v0.6.2` | instalar no seu repositório |

## Comece em 5 minutos

**1. Instale o kit como plugin do Claude Code** — os dois comandos do apêndice D do livro. O primeiro registra o
catálogo deste repositório (o nome do catálogo é `cercando-a-ia`, e ele fixa a versão do kit que o livro imprime);
o segundo instala o plugin e a dependência `tlc` (o método de spec, do Tech Leads Club):

```bash
claude plugin marketplace add https://github.com/whitebeardit/cercando-a-ia-harness
claude plugin install kit@cercando-a-ia
```

O plugin traz o que viaja com a pessoa: 3 skills (procedimentos que o agente segue), 9 sub-agentes (agentes
especializados, a maioria sem permissão de escrita), 1 hook de sessão (um script que roda quando a sessão começa e
avisa se a dependência `tlc` está ausente ou atrasada) e 2 servidores MCP (conexões com Jira e ClickUp para a skill
de intake). Ele **não** traz o que viaja no repositório — permissões, hooks que bloqueiam, regras por caminho, `AGENTS.md`. Isso é o
instalador do kit, num diretório vazio ou no seu repositório (apêndice A):

```bash
git clone -q --branch kit--v0.6.2 https://github.com/whitebeardit/agentic-engineering-kit ../kit
bash ../kit/apply.sh .        # treze arquivos; rode duas vezes: a segunda só pode dizer "= mantido"
```

O kit publica também um catálogo próprio (`whitebeard-kit`, no README dele) com os mesmos nomes de plugin. Os dois
valem, e o `@` diz de qual você instala: o deste repositório está fixado na versão do livro; o do kit acompanha a
versão mais nova. Se algo não bater depois dos dois comandos, abra uma issue com o modelo "Pergunta".

**2. Veja uma catraca funcionar.** O hook de nomes deste repositório recebe do Claude Code um JSON com o arquivo e
o conteúdo e devolve `exit 2` quando encontra um identificador proibido — é a demonstração do capítulo 4, que você
reproduz aqui com uma conta fictícia de doze dígitos (monte o número em duas partes para o próprio hook deixar você
digitar). O caminho importa: o hook só vigia arquivos dentro de `book/`, `assets/`, `.specs/`, `docs/`, `tools/` e
`.claude/` (a função `in_scope` do script — no seu repositório, troque a lista pelos seus diretórios):

```bash
C=123456789; printf '{"tool_input":{"file_path":"./book/x.md","content":"conta %s012"}}' "$C" \
  | bash .claude/hooks/check-forbidden-names.sh; echo "exit=$?"     # BLOQUEADO … exit=2
```

Duas coisas separadas para observar. O `exit=2` vem das regras genéricas (conta de doze dígitos, ARN, host da
nuvem, IP, e-mail) e aparece com ou sem blocklist. O AVISO em stderr aparece quando não existe
`.private/blocklist.txt` (que fica fora do git): sem ela, nomes de cliente, provedor e pessoa não são verificados.
Leia o aviso — é a diferença entre estar protegido contra nomes e achar que está.

**3. Rode o que roda sem o texto:** `make harness-check` — capturas (o comando impresso é o comando executado),
hooks e scripts com sintaxe, catálogo e permissões válidos, paridade Claude/Codex.

## Como este repositório usa o kit

| Veio do instalador do kit (a forma) | É deste repositório (o conteúdo) |
|---|---|
| `AGENTS.md` com as sete seções do capítulo 3; `CLAUDE.md` que o importa | o que cada seção diz: comandos com custo, definição de pronto, gotchas, *Never* |
| `.claude/settings.json`: permissões `allow`/`deny` e o bloco `hooks` | `deny` de leitura da pasta privada e de push forçado; três hooks de domínio |
| a forma dos hooks (JSON no stdin → `exit 2`) | `check-forbidden-names.sh` (nomes, contas, hosts, e-mails), `check-commit.sh` (recusa `--no-verify` e `-n`), `build-chapter.sh` (reconstrói o capítulo tocado) |
| a ideia de agente sem ferramenta de escrita, autor ≠ revisor | `book-reviewer` (QA gate A–F), `leitor-teste` (persona de leitor mínimo), `evidence-checker` (só leitura) |
| a ideia de porteiro com Definition of Ready | a skill `chapter-intake`; `case-sanitizer` para os trechos do serviço real |
| `enabledPlugins` e `extraKnownMarketplaces` no `settings.json` | `kit@cercando-a-ia` e `tlc@cercando-a-ia`, com o catálogo em `.claude-plugin/marketplace.json` |
| o método de spec (tlc-spec-driven) | `.specs/`: a spec de cada capítulo, as decisões (`STATE.md`) e as lições (`LESSONS.md`) |
| — | `tools/`: os gates que o texto atravessa antes de fechar (evidência, nomes, largura, capturas, remissões, citações, forma) |

O que o instalador deixou e o que foi escrito aqui é o assunto da seção 7 do capítulo 13. `.codex/` e `.agents/`
são o mesmo setup para o Codex: hooks são wrappers dos de `.claude/hooks/`, os agentes TOML são gerados por
`tools/sync-codex.py`, as skills são cópias conferidas.

## Aprender e reproduzir

O [guia do leitor](docs/guia-do-leitor.md) percorre o livro capítulo a capítulo: o conceito em poucas frases,
onde ele vive neste repositório e no kit, como reproduzir no seu contexto e o que ler no livro para o porquê.
As capturas que o livro imprime estão em `assets/saidas/`; a spec de cada capítulo, em `.specs/features/`.

## O que não está aqui, e por quê

- **O texto** (`book/`), as figuras e a capa: o livro. Por isso `make check` e `make all` não rodam aqui — eles
  constroem o livro e ficam no repositório de construção, privado. `make` avisa se você tentar.
- **O material do cliente** (`assets/des/` e as capturas `des-*`): trechos sanitizados do serviço real que o livro
  usa como fio condutor — ficam com o texto.
- **Os registros de revisão** (`context.md`, `design.md`, `tasks.md`, `validation.md`, `leitor-teste.md` de cada
  capítulo): citam a prosa do livro e detalhes do cliente. O que os capítulos 8 e 10 imprimem deles está em
  `assets/saidas/`.
- **Registros nominais**: as autorizações de cliente e a entrevista de biografia. `docs/autorizacoes/` guarda só o
  README e a allowlist de identificadores autorizados. `.private/` (caminhos locais, mapa de sanitização, blocklist
  de nomes) é ignorado pelo git.
- **O histórico**: este repositório é uma linha de snapshots gerados por `tools/snapshot-publico.sh`, cada um sem o
  histórico de construção, que versionou no começo caminhos locais e documentos com nomes reais.

## Errata, dúvidas e contribuição

Erros no livro entram em [`docs/errata.md`](docs/errata.md) por issue (há um modelo). Dúvidas sobre um capítulo ou
um mecanismo também são issues. Pull requests não são mesclados aqui: a mudança entra no repositório de construção
e volta no próximo snapshot.

## Licença

O ferramental deste repositório é MIT (`LICENSE`): `tools/`, hooks, agentes, skills, specs, documentos de processo,
capturas e o catálogo de plugins. O texto, as figuras e a capa do livro são reservados e não
estão aqui. Atribuições e licenças de terceiros: `NOTICE.md`.
