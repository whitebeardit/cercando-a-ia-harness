-- E-book com menos código (AD-056, 12/11/2026, decisão do fundador). Só no EPUB: painel de código ou de
-- terminal com mais de LIMITE linhas e com fonte pública vira o título do painel e um link para o arquivo,
-- na versão que o livro usa. O impresso, o HTML e o DOCX não passam por aqui.
-- Fica no e-book: painel curto (a linha costuma ser a lição), painel sem fonte pública (serviço real) e
-- diretiva com `ebook: inline`. Os atributos `linhas` e `link` vêm do tools/inject.py.
local LIMITE = 8

function Div(el)
  local tipo = el.classes:includes("codigo") and "codigo" or (el.classes:includes("terminal") and "terminal")
  if not tipo then return nil end
  local link, n = el.attributes["link"], tonumber(el.attributes["linhas"] or "0")
  if not link or n <= LIMITE then return nil end
  local titulo = el.content[1]
  local oque = tipo == "codigo" and "O trecho" or "A saída"
  -- O endereço inteiro não cabe na linha do Kindle: o link leva ao arquivo, e o texto visível é curto.
  local texto = oque .. " tem " .. n .. " linhas e está no GitHub, na versão que este livro usa. "
  local novo = { titulo, pandoc.Para({ pandoc.Str(texto),
                 pandoc.Link({ pandoc.Str("Abrir em whitebeard.dev/book") }, link), pandoc.Str(".") }) }
  return pandoc.Div(novo, pandoc.Attr("", { "link-codigo" }))
end
