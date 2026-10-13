@AGENTS.md

# Só para o Claude Code
- Plugins esperados: `kit@cercando-a-ia` e `tlc@cercando-a-ia` (este repo é o marketplace: `claude plugin marketplace add <path ou git URL> && claude plugin install kit@cercando-a-ia`).
- Sub-agentes deste repo: `book-reviewer` (QA gate A–F, contexto limpo — nunca é quem escreveu), `evidence-checker` (só leitura), `leitor-teste` (persona de leitor mínimo; roda antes da rodada 1 do revisor; só achados), `detector-de-voz` (editor que procura texto de máquina; roda depois de qualquer reescrita de prosa e antes do revisor; só achados). Skills: `/chapter-intake`, `/case-sanitizer`.
- Hooks de enforcement vêm de `.claude/settings.json` deste repo (nomes, commit, build do capítulo).
- Plan mode para qualquer capítulo novo; `/clear` entre capítulos; `/context` < 10 %.
