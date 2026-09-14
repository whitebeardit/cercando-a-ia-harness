# Avisos de atribuição e licenças

- **Texto do livro** © 2026 Almerindo Rehem / Whitebeard. Todos os direitos reservados. O texto (`book/`), as figuras
  e a capa não são publicados: o livro é vendido, e o que vai a público junto com a 1ª edição é o harness que o constrói
  (decisões de 05/09/2026, AD-023 e AD-024). Citar um trecho com a fonte é diferente de reproduzi-lo, e reproduzir pede
  autorização do autor, pedida pelo contato do site https://whitebeard.dev, com o trecho e onde ele vai aparecer.
- **Harness** (este repositório sem o texto): MIT, `LICENSE` na raiz — cobre `tools/`, hooks, agentes, skills, as specs
  em `.specs/`, os documentos de processo em `docs/`, as capturas em `assets/saidas/` e o catálogo de plugins. Usar,
  copiar, modificar e distribuir, mantendo em todas as cópias o aviso de copyright e o aviso de permissão do `LICENSE`.
  As specs seguem o método tlc-spec-driven (atribuição abaixo); o conteúdo delas é da Whitebeard.
- **tlc-spec-driven** (método de spec usado neste repositório e ensinado no livro): © Tech Leads Club / Felipe Rodrigues,
  Creative Commons Attribution 4.0 (CC-BY-4.0) — https://github.com/tech-leads-club/agent-skills; licença em
  https://creativecommons.org/licenses/by/4.0/ (crédito, link da licença e indicação de mudanças). Nada da skill é
  copiado para este repo: ela é instalada como dependência do plugin `kit` a partir do repositório original.
- **Whitebeard Agentic Engineering Kit** (laboratório e código injetado nos capítulos e apêndices): MIT —
  https://github.com/whitebeardit/agentic-engineering-kit.
- **Trechos do serviço real** (`assets/des/`): reproduzidos com acordo do cliente, sanitizados; ver `docs/autorizacoes/`.
  Só leitura: autorização não é licença.
- **Fontes**: Source Serif 4, JetBrains Mono e Audiowide — SIL Open Font License 1.1 (permite embutir em PDF/EPUB);
  cópias das licenças em `assets/fonts/`.
- **Claude Code** (Anthropic): o agente com que o livro foi escrito e revisado, sob os termos comerciais da Anthropic;
  nada dele vai dentro do livro.
- **Ferramentas de construção** (nenhuma vai dentro do livro): Pandoc 3.11 (GPL-2.0-or-later), Paged.js 0.4.3 (MIT), Puppeteer
  Core 24.43.1 (Apache-2.0) com o Google Chrome do sistema em modo headless, Mermaid CLI 11.16.0 (MIT), Potrace 2.1.8
  (GPL-2.0), EPUBCheck 5.3.0 (BSD-3-Clause). Versões e licenças conferidas em 13/09/2026: `tools/node_modules/*/package.json`, `pandoc --version` com o
  `COPYRIGHT` do pandoc na tag 3.11 ("version 2 or later") e `java -jar tools/bin/epubcheck.jar --version` com o `pom.xml`
  do EPUBCheck ("BSD 3-Clause License").
