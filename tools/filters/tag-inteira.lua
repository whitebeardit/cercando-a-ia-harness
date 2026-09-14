-- No alvo de impressão, a tag do kit (`kit--v0.5.6`) não pode quebrar no hífen: o Chrome partia a linha entre
-- "kit-" e "-v0.5.6", e quem copia o título ou o comando pede ao git uma tag que não existe (11 quebras em nove
-- páginas no bump da v0.5.6, 14/09/2026). Marca a tag com a classe `tag` (print.css: nowrap), no code span e no
-- bloco de terminal sem linguagem. O tools/check-forma.py reprova tag partida no PDF.
local TAG = "[%w][%w%-]*%-%-v%d[%d%.]*"

local function limpa(t)            -- ponto final de frase não é parte da tag
  local s = t:gsub("%.+$", "")
  return s, t:sub(#s + 1)
end

local function Code(el)
  if el.classes:includes("tag") or not el.text:find(TAG) then return nil end
  local out, pos = {}, 1
  for ini, tag, fim in el.text:gmatch("()(" .. TAG .. ")()") do
    local t, resto = limpa(tag)
    if ini > pos then out[#out + 1] = pandoc.Code(el.text:sub(pos, ini - 1)) end
    out[#out + 1] = pandoc.Code(t, pandoc.Attr("", {"tag"}))
    pos = fim - #resto
  end
  if pos <= #el.text then out[#out + 1] = pandoc.Code(el.text:sub(pos)) end
  return out
end

local function CodeBlock(el)
  if #el.classes > 0 or not el.text:find(TAG) then return nil end
  local html = el.text:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub(">", "&gt;")
  html = html:gsub(TAG, function(tag)
    local t, resto = limpa(tag)
    return '<span class="tag">' .. t .. "</span>" .. resto
  end)
  return pandoc.RawBlock("html", "<pre><code>" .. html .. "</code></pre>")
end

return { { Code = Code, CodeBlock = CodeBlock } }
