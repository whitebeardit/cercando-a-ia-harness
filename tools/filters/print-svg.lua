-- No alvo de impressão (-M print-svg=true), troca figuras .png pela irmã .svg quando ela existe:
-- o PDF recebe vetor (nítido em qualquer DPI); EPUB e site continuam com PNG.
local use_svg = false

local function set_flag(meta)
  local v = meta["print-svg"]
  if v ~= nil and v ~= false then use_svg = true end
  return nil
end

local function swap(el)
  if not use_svg then return nil end
  local svg = el.src:gsub("%.png$", ".svg")
  if svg == el.src then return nil end
  local f = io.open(svg, "r")
  if f then f:close(); el.src = svg; return el end
  return nil
end

return { { Meta = set_flag }, { Image = swap } }
