---
name: case-sanitizer
description: Gera trechos sanitizados do serviço real para o livro (assets/des/) e revisa a sanitização de qualquer caso real — nomes de cliente, provedor, pessoas, contas AWS, hosts, ARNs, filas/tabelas, valores. Use antes de citar qualquer artefato do serviço real ou ao adicionar uma caixa .caso-real. Nunca cita o clone do serviço diretamente no texto.
paths:
  - "assets/des/**"
  - "book/**"
---
# case-sanitizer

1. Trechos do serviço real entram **só** por `make des-sync` (`tools/sanitize-des.py` lê `book.yaml › des`, aplica `.private/des-map.json` e regexes de identificadores, grava `assets/des/<path>` com cabeçalho de origem e falha se sobrar termo proibido). Se o artefato não está em `docs/mapa-des-livro.md`, adicione a linha primeiro.
2. Depois de gerar, leia o arquivo em `assets/des/` como um estranho leria: sobra algo que identifique o cliente (nome de produto, sigla, domínio, nome de fila com prefixo, pessoa)? Substitua por genérico no mapa e regere. `bash .claude/hooks/check-forbidden-names.sh --files assets/des/*` deve passar.
3. Para caixas `.caso-real`: confira classe, fonte, `sanitizado=sim`, `autorizacao=` e `aprovado=` (número). Reescreva o trecho em termos genéricos preservando o mecanismo ("uma fila de mensagens mortas", "o provedor de dados"), nunca o nome.
4. Registre no mapa o status `sanitizado (AAAA-MM-DD)`.
