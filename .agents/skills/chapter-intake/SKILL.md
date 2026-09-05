---
name: chapter-intake
description: Porteiro de capítulo do livro — aplica o Definition of Ready de capítulo (tese, público, casos com classe/fonte/sanitização/autorização, artefatos do serviço real e do kit, "o leitor consegue…", lacunas, figuras, escopo, tamanho) e entrega o briefing para o Specify do tlc-spec-driven. NÃO escreve spec nem texto. Use ao iniciar qualquer capítulo ("começar o capítulo 02", "intake do cap").
---
# chapter-intake

1. Leia `docs/definition-of-ready-capitulo.md`, o sumário do plano do livro (`docs/sumario.md` quando existir; senão o plano aprovado) e `docs/mapa-des-livro.md`.
2. Monte a tabela DoR do capítulo pedido: campo → presente/ausente. Para casos reais, consulte o inventário (`docs/inventario-casos.md`) e a política de evidência; marque classe, fonte, sanitização e autorização de cada um.
3. Artefatos do serviço real: liste os paths e o status no mapa; se `a sanitizar`, diga que `make des-sync` precisa rodar antes da escrita (skill `case-sanitizer`).
4. Faltou algo → **PARE** e devolva a lista de lacunas ao autor. Não preencha por ele.
5. Briefing para o Specify (em chat): tese · público/pré-requisito · casos (nº, classe, fonte, sanitização, autorização) · artefatos (des/kit @ ref) · "o leitor consegue…" · lacunas honestas · figuras · fora de escopo · dependências · tamanho alvo · dimensionamento tlc (capítulo novo = Large).
6. Termine com: **"Pronto para `specify feature NN-slug` (tlc-spec-driven). Não escrevi spec."**
