-- EPUB: tabelas com 5+ colunas viram lista (uma entrada por linha, "coluna: valor") — Kindle quebra tabelas largas.
local function cell_text(c) return pandoc.utils.stringify(c) end
function Table(t)
  if not FORMAT:match("epub") then return t end
  local ncols = #t.colspecs; if ncols < 5 then return t end
  local heads = {}
  if t.head and t.head.rows[1] then for i, c in ipairs(t.head.rows[1].cells) do heads[i] = cell_text(c) end end
  local items = {}
  for _, body in ipairs(t.bodies) do for _, row in ipairs(body.body) do
    local parts = {}
    for i, c in ipairs(row.cells) do local v = cell_text(c); if v ~= "" then table.insert(parts, (heads[i] and heads[i] ~= "" and (heads[i] .. ": ") or "") .. v) end end
    table.insert(items, { pandoc.Plain({ pandoc.Str(table.concat(parts, " · ")) }) })
  end end
  return pandoc.BulletList(items)
end
