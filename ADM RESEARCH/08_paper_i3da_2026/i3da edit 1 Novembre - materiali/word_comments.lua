-- Filtro pandoc per tex2word.py.
-- Ogni Div CMT* (un \nota{} o un \revisore{}{} del .tex) diventa un commento
-- Word ancorato al blocco che lo precede: paragrafo, titolo, elenco, figura o
-- tabella. L'autore del commento dice il tipo, così Word li colora diversi.
-- Il testo \dacompletare{} (rosso nel PDF) prende lo stile "Da completare".

local AUTHORS = {
  CMTnota = 'Nota',
  CMTrevisore = 'Revisore',
  CMTcritico = 'Critico',
  CMTmedio = 'Medio',
  CMTminore = 'Minore',
}
local DATE = '2026-11-01T12:00:00Z'
local LABELS = { ['Spiegazione.'] = true, ['Funzionamento.'] = true, ['Difesa.'] = true }
local next_id = 0

-- la matematica nei commenti diventa testo semplice (t = 0.39, x̄ ...)
local function math_to_text(m)
  local s = pandoc.write(pandoc.Pandoc({ pandoc.Plain({ m }) }), 'plain')
  return pandoc.Str((s:gsub('%s+$', '')))
end

local function comment_text(div)
  local out = pandoc.Inlines({})
  for bi, blk in ipairs(div.content) do
    if bi > 1 then
      out:insert(pandoc.LineBreak())
      out:insert(pandoc.LineBreak())
    end
    local inl = pandoc.utils.blocks_to_inlines({ blk }):walk({ Math = math_to_text })
    for _, x in ipairs(inl) do
      -- Spiegazione / Funzionamento / Difesa su righe separate
      if x.t == 'Strong' and LABELS[pandoc.utils.stringify(x)] and #out > 0 then
        while #out > 0 and (out[#out].t == 'Space' or out[#out].t == 'SoftBreak') do
          out:remove(#out)
        end
        out:insert(pandoc.LineBreak())
        out:insert(pandoc.LineBreak())
      end
      out:insert(x)
    end
  end
  return out
end

local function wrap(inlines, s, e)
  inlines:insert(1, s)
  inlines:insert(e)
  return inlines
end

-- inserisce i segni di inizio e fine commento nel blocco; nil se non si può
local function anchor(b, s, e)
  local t = b.t
  if t == 'Para' or t == 'Plain' or t == 'Header' then
    b.content = wrap(b.content, s, e)
    return b
  elseif t == 'Div' and #b.content > 0 then
    local last = anchor(b.content[#b.content], s, e)
    if not last then return nil end
    local c = b.content
    c[#c] = last
    b.content = c
    return b
  elseif t == 'BulletList' or t == 'OrderedList' then
    local items = b.content
    local first, lastitem = items[1], items[#items]
    first[1].content = (function(x) x:insert(1, s); return x end)(first[1].content)
    lastitem[#lastitem].content = (function(x) x:insert(e); return x end)(lastitem[#lastitem].content)
    items[1], items[#items] = first, lastitem
    b.content = items
    return b
  elseif t == 'Figure' or t == 'Table' then
    local cap = b.caption
    local long = cap.long
    if #long == 0 then return nil end
    long[1].content = wrap(long[1].content, s, e)
    cap.long = long
    b.caption = cap
    return b
  end
  return nil
end

function Span(el)
  if el.attributes.style and el.attributes.style:match('color:%s*red') then
    return pandoc.Span(el.content, { ['custom-style'] = 'Da completare' })
  end
end

function Pandoc(doc)
  local title = pandoc.utils.stringify(doc.meta.papertitle or '')
  local blocks = pandoc.Blocks({
    pandoc.Div({ pandoc.Para({ pandoc.Str(title) }) }, { ['custom-style'] = 'Title' }),
    pandoc.Div({
      pandoc.Para({ pandoc.Str('Lorenzo Marra') }),
      pandoc.Para({ pandoc.Emph({ pandoc.Str('Conservatorio di Musica "Arrigo Pedrollo" di Vicenza') }) }),
    }, { ['custom-style'] = 'Author' }),
  })
  doc.meta.papertitle = nil
  doc.meta.paperkind = nil

  for _, b in ipairs(doc.blocks) do
    local author = b.t == 'Div' and AUTHORS[b.classes[1]]
    if author then
      local id = tostring(next_id)
      next_id = next_id + 1
      local s = pandoc.Span(comment_text(b), pandoc.Attr('', { 'comment-start' },
        { id = id, author = author, date = DATE }))
      local e = pandoc.Span({}, pandoc.Attr('', { 'comment-end' }, { id = id }))
      local k = #blocks
      while k > 0 do
        local done = anchor(blocks[k], s, e)
        if done then
          blocks[k] = done
          break
        end
        k = k - 1
      end
      if k == 0 then error('commento senza ancora: ' .. pandoc.utils.stringify(b):sub(1, 60)) end
    else
      blocks:insert(b)
    end
  end
  doc.blocks = blocks
  return doc
end
