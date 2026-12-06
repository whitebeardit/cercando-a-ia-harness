# Política de evidência

Toda afirmação factual do livro tem uma classe. A caixa `.caso-real` carrega os atributos; `tools/check-evidence.py` verifica.

| Classe | O que é | Exige |
|---|---|---|
| **A** | conhecimento estável de engenharia ("retry sem idempotência duplica efeitos") | nada |
| **B** | dependente de versão/produto (comportamento de ferramenta, formato do KDP, API do tlc) | fonte + data; revalidar antes da edição |
| **C** | estatística, benchmark, tendência (DORA, GitClear, METR) | fonte + data; sem fonte não entra |
| **D** | caso Whitebeard ou de cliente | fonte interna (`vault:…`, repo@ref, issue), **sanitização conferida**, autorização registrada |

## Sanitização (obrigatória em classe D)
Nunca: nome de cliente (fora de `docs/autorizacoes/`), nome de pessoa, provedor, conta AWS, hostname, IP, ARN, nome real de
fila/tabela/bucket, ID de deal/issue de cliente, valores contratuais. Trechos do serviço real só via `make des-sync`
(`tools/sanitize-des.py` aplica o mapa privado e falha se sobrar padrão proibido).

## Números
Exigem `aprovado=<data>` e linha em `docs/autorizacoes/numeros.md`: valores monetários (`US$`, `R$`), percentuais, métricas e
volumes que caracterizem um cliente (invocações, séries, contagens de sistemas, prazos contratuais). **Não exigem**: contagens
operacionais da própria Whitebeard já registradas no vault (três canais, cinco minutos, 34 casos). Sem aprovação: versão neutra
("dezenas de milhares", "a maior parte") ou não entra. O `check-evidence.py` pega os dois primeiros grupos; o revisor pega o resto.

## Autorização
`autorizacao=anon` (padrão — cliente não nomeado, descrição genérica), `verbal` (acordo verbal registrado; trechos
sanitizados permitidos; decisão do fundador de 05/12/2026 em `docs/autorizacoes/`), `escrita` (documento em `docs/autorizacoes/<cliente>.md`),
`propria` (experiência profissional do próprio autor, sem cliente Whitebeard: relato registrado e aprovado em
`docs/autorizacoes/entrevista-bio.md`; regra — nenhuma atribuição organizacional no texto, exceto a
linha de carreira da bio (cap. 80), onde o empregador aparece só como perífrase, conforme a sessão 2 da entrevista).

## Antes de aprovar um número, pergunte se ele trabalha
Aprovação não é motivo para usar. Um número só entra se mudar o que o leitor conclui — o mecanismo e a duração
costumam sustentar o caso sozinhos. Valor de contrato de cliente não entra: expõe informação comercial sem
acrescentar argumento (decisão de 31/08/2026, casos 32 e 33).

## Apêndice: classe D sem caixa (12/09/2026, AD-044)
Apêndice é consulta e não narra caso — o guia de estilo proíbe a caixa `.caso-real` ali. O material de cliente que um
apêndice usa entra por painel sanitizado, com "(sanitizado)" no título, e o registro que a classe D exige vive fora do
texto: fonte e classe na ficha do `docs/inventario-casos.md`, sanitização no painel e na ficha, autorização em
`docs/autorizacoes/`. `cases: []` no front matter, como nos oito apêndices.

## Formato da caixa
```
::: {.caso-real caso=9 classe=D fonte="vault:agentes-ia/roteamento-trilhos.md:11-13" sanitizado=sim autorizacao=anon aprovado=—}
**Caso real — uma regra, um arquivo.** …
:::
```

## Citações científicas (classes B e C no corpo do texto)
Toda referência a pesquisa entra como `[Chave, ano]` e precisa existir em `docs/referencias.md`, verificada na fonte por
`evidence-checker` com data e nível de confiança. Número com confiança "média" ou "baixa" não vai no corpo — só em caixa
*Para quem é técnico*, com a ressalva. `tools/check-citations.py` falha em citação desconhecida. Apêndice H reproduz a lista.
