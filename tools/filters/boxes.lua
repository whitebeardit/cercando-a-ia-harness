-- Caixas do livro: insere o rótulo como texto (Kindle ignora ::before) e mantém a classe para CSS.
local labels = { ["caso-real"] = "Caso real", tech = "Para quem é técnico", analogia = "Analogia", honesto = "Honestidade", codigo = nil, terminal = nil, arquivo = nil }
-- O rótulo só entra quando o texto já não começa por ele: 65 das 79 caixas abrem com
-- "**Caso real — ...**", e o rótulo inserido virava um segundo cabeçalho, repetido.
local function ja_rotulada(el, label)
  local primeiro = el.content[1]
  if not primeiro then return false end
  local txt = pandoc.utils.stringify(primeiro)
  return txt:sub(1, #label) == label
end
function Div(el)
  for cls, label in pairs(labels) do
    if el.classes:includes(cls) and label then
      if not ja_rotulada(el, label) then
        table.insert(el.content, 1, pandoc.Para({ pandoc.Strong({ pandoc.Str(label) }) }))
      end
      return el
    end
  end
  return el
end

-- Checklists: o pandoc transforma "- [ ]" em <input type=checkbox> (inexistente no Kindle, colado no impresso).
-- Vira glifo em <span class="cb">, com espaço garantido pelo CSS.
function Str(el)
  if el.text == "\u{2610}" then return pandoc.Span({ pandoc.Str("☐") }, { class = "cb" }) end
  if el.text == "\u{2612}" then return pandoc.Span({ pandoc.Str("☑") }, { class = "cb" }) end
  return el
end

-- Tabelas dentro de painéis .documento: sem larguras fixas de coluna (o pandoc herda 25 %/25 %/… da linha
-- separadora uniforme do arquivo-fonte; o Paged.js recalcula o fragmento de continuação e as colunas desalinham).
local function free_widths(tbl)
  local specs = {}
  for i, spec in ipairs(tbl.colspecs) do specs[i] = { spec[1], pandoc.ColWidthDefault } end
  tbl.colspecs = specs
  return tbl
end
local prev_div = Div
function Div(el)
  if el.classes:includes("documento") then el = el:walk({ Table = free_widths }) end
  return prev_div(el)
end
