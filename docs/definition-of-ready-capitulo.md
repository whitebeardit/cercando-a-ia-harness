# Definition of Ready — capítulo

Um capítulo só entra no Specify quando a skill `chapter-intake` confirma os itens abaixo. Faltou → PARE e devolva a lista.

| Campo | Exemplo (cap. 02) | Sem isso… |
|---|---|---|
| **Tese em uma frase** | "Toda informação tem uma casa (REPO/VAULT/GERADO/ORG) e uma regra de decisão em uma frase" | o capítulo vira lista de dicas |
| **Público e pré-requisito** | engenheiro que já usa um agente de código; leu o cap. 00 | tom errado |
| **Casos reais disponíveis** | nº do inventário, classe (A–D), fonte (`vault:…` ou repo@ref), sanitização, autorização (anon/verbal/escrita) | claim sem fonte → FAIL no gate C |
| **Artefatos do serviço real** | `CLAUDE.md`, `Agents.md`, árvore de `docs/` @ `des.ref`, status em `docs/mapa-des-livro.md` | trecho não sanitizado |
| **Artefato do kit** | `templates/AGENTS.md`, `samples/enrichment-lab/` @ `kit.ref` (o único laboratório do texto — AD-014; `orders-sample` só no apêndice F) | código digitado à mão |
| **"O leitor consegue…"** | classificar qualquer fato e colocá-lo no arquivo certo | capítulo sem resultado verificável |
| **Lacunas honestas** | o que ainda não tem caso real → caixa Honestidade | exemplo inventado |
| **Figuras** | estáticas (`assets/figuras/*.mmd` → SVG/PNG) | mermaid no Kindle |
| **Fora de escopo** | o que fica para outro capítulo | capítulo de 40 páginas |
| **Dependências** | capítulos que precisam vir antes/depois | ordem quebrada |
| **Alvo** | ≤ 18 páginas (≈ 6.000 palavras) | tamanho do livro estoura |

A skill termina com: **"Pronto para `specify feature NN-slug` (tlc-spec-driven). Não escrevi spec."**
