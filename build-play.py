"""Build the games hub.

Run after changing a game or anything in hub/:  python build-play.py

- Play.html  : the hub with every game embedded, so it works on its own (double-click it, no server).
- index.html : the same hub loading each game from its own file (for a web server or the published artifact).

To add a game, add a line to GAMES below (and optionally hub/art/<id>.svg and a STATS entry in
hub/template.html). Every game listed here automatically gets the shared bar (the "◂ Games" button and
the dark/light mode switch) written into its own file, so it works when opened on its own too.
"""
import io, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
HUB_URL = 'https://claude.ai/artifact/QvGntiXeMGw2R5XCUULwRt'  # where "◂ Games" goes when a game is opened on its own online
# id, name, file, description, colour (dark mode), colour (light mode), localStorage save key
GAMES = [
    ('hashfarm', 'Hashfarm Terminal', 'hashfarm/index.html',
     'Idle crypto-mining farm. Start in a closet with one tired PC, grow into a datacenter, and let an AI run it for you.',
     '#7ee081', '#1f7a35', 'hashfarm.save.v1'),
    ('breachline', 'Breachline', 'breachline/index.html',
     'Run-based cyber defence. Hold your server for 30 rounds, pick upgrades, take on curses, and spend shards in the Lab.',
     '#4fd6ff', '#0a6f96', 'breachline.save.v1'),
    ('packetcourier', 'Packet Courier', 'packetcourier/index.html',
     'Network-building puzzles. Lay copper and fiber, place routers and firewalls, and keep packets flowing through cable cuts and floods.',
     '#b99bff', '#6a46c4', 'packetcourier.save.v1'),
]

def rd(p):
    with io.open(os.path.join(HERE, p), encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    with io.open(os.path.join(HERE, p), 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)

HEAD, BAR = rd('hub/theme-head.html'), rd('hub/game-bar.html')

def put(html, start, end, block, where):
    """Replace the block between the start and end markers, or insert it at `where`."""
    i = html.find(start)
    if i >= 0:
        j = html.index(end, i) + len(end)
        return html[:i] + block + html[j:]
    return where(html, block)

def after_head(html, block):
    m = re.search(r'<head[^>]*>', html, re.I)
    if not m: raise SystemExit('no <head> tag')
    return html[:m.end()] + '\n' + block + html[m.end():]

def before_body_end(html, block):
    i = html.lower().rfind('</body>')
    if i < 0: raise SystemExit('no </body> tag')
    return html[:i] + block + '\n' + html[i:]

def shared(html, site, name):
    fill = lambda s: s.replace('__SITE__', site).replace('__NAME__', name).replace('__HUB_URL__', HUB_URL if '__HUB_SLUG__' not in HUB_URL else '')
    html = put(html, '<!-- games-theme-head', '<!-- /games-theme-head -->', fill(HEAD), after_head)
    return put(html, '<!-- games-bar', '<!-- /games-bar -->', fill(BAR), before_body_end)

def js_string(s):
    # a JSON string is a valid JS string; break up "</" so the page can't close our <script> early
    return json.dumps(s, ensure_ascii=False).replace('</', '<\\/')

esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

# give every game the shared bar, in its own file
pages = {}
for gid, name, path, *_ in GAMES:
    old = rd(path)
    new = shared(old, gid, name)
    if new != old:
        wr(path, new); print('updated', path)
    pages[gid] = new

def art(gid):
    p = f'hub/art/{gid}.svg'
    return rd(p if os.path.exists(os.path.join(HERE, p)) else 'hub/art/default.svg').strip()

cards = '\n'.join(f'''   <article class="bay" style="--cd:{cd};--cl:{cl}"><div class="in">
    <div class="art" data-g="{gid}" title="Play {esc(name)}">{art(gid)}</div>
    <div class="body">
     <div class="nm"><h2>{esc(name)}</h2><span class="kb" title="Press {i+1} to play">{i+1}</span></div>
     <p>{esc(desc)}</p>
     <dl id="st-{gid}"></dl>
     <p class="note" id="nt-{gid}"></p>
     <div class="act"><button class="play" type="button" data-g="{gid}">Play {esc(name)}</button><span class="seen" id="sn-{gid}"></span></div>
    </div>
   </div></article>''' for i, (gid, name, _, desc, cd, cl, _k) in enumerate(GAMES))

n = len(GAMES)
tpl = shared(rd('hub/template.html'), 'hub', 'The hub')
tpl = (tpl.replace('<!--CARDS-->', cards)
          .replace('<!--COUNT-->', f'{n} game{"s" if n != 1 else ""}')
          .replace('<!--LASTKEY-->', str(n)))

def games_js(embed):
    rows = []
    for gid, name, path, _d, _c, _l, key in GAMES:
        body = f'html:{js_string(pages[gid])}' if embed else f'src:{json.dumps(path)}'
        rows.append(f'{{id:{json.dumps(gid)},name:{json.dumps(name)},key:{json.dumps(key)},{body}}}')
    return '[\n' + ',\n'.join(rows) + ']'

for out, embed in (('Play.html', True), ('index.html', False)):
    page = tpl.replace('/*GAMES*/', games_js(embed))
    wr(out, page)
    print('wrote', out, len(page.encode('utf-8')), 'bytes')
