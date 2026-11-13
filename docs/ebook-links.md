# Links do e-book para o código (AD-056, 12/11/2026)

Decisão do fundador: no e-book, painel de código ou de terminal longo vira um link para o arquivo no GitHub; o
impresso não muda. O endereço que o leitor vê é `whitebeard.dev/book`, e o servidor do site redireciona.

## O que vira link

- Painel de código (`snip`) ou de terminal (`sh`) com **mais de 8 linhas** e **fonte pública**.
- Fica no e-book: painel curto (a linha costuma ser a lição), painel do serviço real (`des:` e `assets/saidas/des-*`,
  sem repositório público) e diretiva com `| ebook: inline`.
- Documento renderizado (`render: doc`) nunca vira link: o documento é o assunto do livro.

Contagem no build de 12/11/2026 (kit `kit--v0.5.9`): 43 painéis viram link, 12 ficam por serem curtos, 15 ficam por
serem do serviço real.

## Formato dos links

| O que | Link no e-book | Destino no GitHub |
|---|---|---|
| Kit, na tag fixada | `whitebeard.dev/book/kit/<tag>/<caminho>#L<a>-L<b>` | `github.com/whitebeardit/agentic-engineering-kit/blob/<tag>/<caminho>#L<a>-L<b>` |
| Harness (capturas deste livro) | `whitebeard.dev/book/harness/<caminho>` | `github.com/whitebeardit/cercando-a-ia-harness/blob/main/<caminho>` |
| Raiz | `whitebeard.dev/book` | landing page do livro (não redireciona; aponta para os dois repositórios) |

Arquivo `.md` leva `?plain=1` antes da âncora: sem isso o GitHub renderiza o Markdown e ignora `#L`. O navegador
mantém a âncora (`#L…`) através do redirecionamento; a query (`?plain=1`) o `rewrite` do nginx repassa sozinho.

## Regras do nginx (whitebeard.dev)

O site responde por nginx e `/book` dá 404 em 12/11/2026. A configuração do servidor não está neste repositório;
quem a aplica é o fundador.

```nginx
location ^~ /book/kit/ {
    rewrite ^/book/kit/([^/]+)/(.*)$ https://github.com/whitebeardit/agentic-engineering-kit/blob/$1/$2 redirect;
}
location ^~ /book/harness/ {
    rewrite ^/book/harness/(.*)$ https://github.com/whitebeardit/cercando-a-ia-harness/blob/main/$1 redirect;
}
```

`302` de propósito enquanto os nomes dos repositórios podem mudar; vira `301` no lançamento.

`/book` e `/book/` são a landing page do livro (decisão do fundador, 12/11/2026), servida pelo site como qualquer
página. Só `/book/kit/…` e `/book/harness/…` redirecionam: a página não pode ocupar esses dois prefixos.

## Limites

- **O harness é privado até o lançamento** (AD-024): até lá, os 21 links do harness dão 404 para quem não tem acesso.
  Os do kit já funcionam (repositório público).
- **O harness linka `main`**, não uma tag: uma captura regerada depois da publicação muda o que o leitor vê. Os
  links do kit são fixos pela tag.
- **Gate**: `tools/check-ebook-links.py` (no `make check`) reprova link do harness para arquivo que não está na
  branch `publico`. Os links do kit nascem do `git show` da tag, então o `inject.py` já falha se o arquivo não existir.
- **Âncora de linha**: vem da posição do `start:` no arquivo da tag. Um bump do kit recalcula sozinho.
