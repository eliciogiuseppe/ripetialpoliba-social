# Post e stories del 25/12/2026 (C37, G37): Analisi 1 · L'albero di Natale con y = |x|.
# Natale: tono leggero, un'immagine come C36. Resta su una materia prioritaria (Analisi 1):
# le trasformazioni dei grafici a partire da y = |x|.
#   1. ribalta:  y = −|x|          (−f(x): simmetrico rispetto all'asse x)
#   2. stringi:  y = −2|x|         (2·f(x): pendenza doppia, il tetto è più ripido)
#   3. alza:     y = 13 − 2|x|     (f(x) + 13: il vertice sale a (0, 13))
# I tre rami (ricontrollati due volte):
#   y = 13 − 2|x| per |x| ≤ 2  → base a y = 13 − 4 = 9, vertice (0, 13) = la stella
#   y = 11 − 2|x| per |x| ≤ 3  → base a y = 11 − 6 = 5; a quota 9 il ramo è largo |x| = 1 < 2: sporge il ramo sopra
#   y =  9 − 2|x| per |x| ≤ 4  → base a y =  9 − 8 = 1; a quota 5 il ramo è largo |x| = 2 < 3: sporge il ramo sopra
#   tronco tra y = 0 e y = 1 (decorazione, non è un grafico).
# Story 2: l'ordine conta. −2|x| + 13 = 13 − 2|x| (vertice a 13), mentre 2·(−|x| + 13) = 26 − 2|x| (vertice a 26).
# Niente date di appelli, niente prezzi, niente nomi di tutor, nessuna promessa sulla disponibilità
# dei tutor durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import elenco, testo_muto
from build_c27 import segno
from build_c19 import MATH_CSS as _MC
MATH_CSS = _MC + f".mm{{font-family:'InterX';font-weight:600;white-space:nowrap;color:{INK}}} .mm i{{font-style:italic}}"

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
X = '<i>x</i>'
AX = f'|{X}|'

RAMI = [  # (c, mezza larghezza, colore)
    (9, 4, NIGHT1),
    (11, 3, BLUE),
    (13, 2, '#4C8BFF'),
]


# ------------------------------------------------ il grafico dell'albero (SVG)
def albero(w=420, h=600):
    s = 35.0                                   # px per unità, uguale sui due assi
    ox = w / 2
    oy = h - 1.5 * s                           # y = 0
    X_ = lambda x: ox + x * s
    Y_ = lambda y: oy - y * s
    out = []
    # quadretti leggeri, un'unità
    for i in range(-5, 6):
        out.append(f'<line x1="{X_(i):.1f}" y1="{Y_(-1.4):.1f}" x2="{X_(i):.1f}" y2="{Y_(14.6):.1f}" stroke="#EEF2FA" stroke-width="2"/>')
    for j in range(-1, 15):
        out.append(f'<line x1="{X_(-5.4):.1f}" y1="{Y_(j):.1f}" x2="{X_(5.4):.1f}" y2="{Y_(j):.1f}" stroke="#EEF2FA" stroke-width="2"/>')
    # assi con le frecce
    out.append(f'<line x1="{X_(-5.4):.1f}" y1="{oy:.1f}" x2="{X_(5.3):.1f}" y2="{oy:.1f}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<path d="M{X_(5.5):.1f} {oy:.1f} l-16 -8 v16 z" fill="{INK}"/>')
    out.append(f'<line x1="{ox:.1f}" y1="{Y_(-1.4):.1f}" x2="{ox:.1f}" y2="{Y_(14.7):.1f}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<path d="M{ox:.1f} {Y_(14.9):.1f} l-8 16 h16 z" fill="{INK}"/>')
    out.append(f'<text x="{X_(5.35):.1f}" y="{oy + 34:.1f}" font-family="InterX" font-style="italic" font-weight="700" font-size="26" fill="{INK}" text-anchor="middle">x</text>')
    out.append(f'<text x="{ox + 16:.1f}" y="{Y_(14.55):.1f}" font-family="InterX" font-style="italic" font-weight="700" font-size="26" fill="{INK}">y</text>')
    # tacche e numeri
    for i in (-4, -3, -2, 2, 3, 4):
        out.append(f'<line x1="{X_(i):.1f}" y1="{oy - 6:.1f}" x2="{X_(i):.1f}" y2="{oy + 6:.1f}" stroke="{INK}" stroke-width="3"/>')
        out.append(f'<text x="{X_(i):.1f}" y="{oy + 32:.1f}" font-family="InterX" font-weight="700" font-size="22" fill="{MUTED}" text-anchor="middle">{"−" if i < 0 else ""}{abs(i)}</text>')
    # tronco (decorazione)
    out.append(f'<rect x="{X_(-0.6):.1f}" y="{Y_(1):.1f}" width="{1.2 * s:.1f}" height="{1 * s:.1f}" fill="{MUTED}"/>')
    # i tre rami, dal basso
    for c, a, col in RAMI:
        base = c - 2 * a
        pts = f'{X_(-a):.1f},{Y_(base):.1f} {X_(0):.1f},{Y_(c):.1f} {X_(a):.1f},{Y_(base):.1f}'
        out.append(f'<polygon points="{pts}" fill="{col}" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>')
    # palline (decorazione)
    for x, y in ((-2.2, 2.0), (1.4, 3.0), (2.6, 1.6), (-1.0, 6.2), (1.6, 5.8), (-0.6, 9.8), (0.8, 10.6)):
        out.append(f'<circle cx="{X_(x):.1f}" cy="{Y_(y):.1f}" r="9" fill="{HL}"/>')
    # numeri sull'asse y: le basi dei rami e la stella (dopo i rami, così restano leggibili)
    for j in (1, 5, 9, 13):
        out.append(f'<line x1="{ox - 6:.1f}" y1="{Y_(j):.1f}" x2="{ox + 6:.1f}" y2="{Y_(j):.1f}" stroke="{INK}" stroke-width="3"/>')
        out.append(f'<text x="{X_(-5.0):.1f}" y="{Y_(j) + 8:.1f}" font-family="InterX" font-weight="700" font-size="22" fill="{MUTED}" text-anchor="middle">{j}</text>')
        out.append(f'<line x1="{X_(-4.6):.1f}" y1="{Y_(j):.1f}" x2="{ox - 8:.1f}" y2="{Y_(j):.1f}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="5 7" opacity=".55"/>')
    # la stella sul vertice (0, 13)
    out.append(stella(ox, Y_(13), 30))
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{"".join(out)}</svg>'


def stella(cx, cy, r, fill=HL, stroke='#D9A800'):
    import math
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        ang = -math.pi / 2 + k * math.pi / 5
        pts.append(f'{cx + rr * math.cos(ang):.1f},{cy + rr * math.sin(ang):.1f}')
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-linejoin="round"/>'


def stella_svg(size=48):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{stella(50, 54, 46)}</svg>'


def mossa(n, verbo, formula):
    return f"""<div style="display:flex;align-items:center;gap:20px;padding:12px 0">
  <div class="display" style="flex:none;width:58px;height:58px;border-radius:18px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px">{n}</div>
  <div>
    <div style="font-weight:800;font-size:28px;color:{INK}">{verbo}</div>
    <div class="mm" style="font-size:31px;margin-top:6px">{formula}</div>
  </div>
</div>"""


def ramo(col, formula, dominio):
    return f"""<div style="display:flex;align-items:center;gap:18px;padding:9px 0">
  <div style="flex:none;width:30px;height:30px;border-radius:9px;background:{col}"></div>
  <div class="mm" style="font-size:28px">{formula}</div>
  <div class="mm" style="font-size:22px;color:{MUTED};font-weight:600;margin-left:auto">{dominio}</div>
</div>"""


ETI = f"font-weight:800;font-size:22px;letter-spacing:.14em;color:{BLUE}"


# ------------------------------------------------ C37 · un'immagine
def c37():
    colonna = f"""<div style="flex:1;display:flex;flex-direction:column;padding-top:4px">
  <div style="{ETI}">DA <span style="letter-spacing:0">y = |x|</span> IN 3 MOSSE</div>
  <div style="margin-top:8px">
    {mossa(1, 'Ribalta', f'<i>y</i> = −{AX}')}
    {mossa(2, 'Stringi (× 2)', f'<i>y</i> = −2{AX}')}
    {mossa(3, 'Alza di 13', f'<i>y</i> = 13 − 2{AX}')}
  </div>
  <div style="height:3px;background:#DCE6FA;margin:16px 0 18px"></div>
  <div style="{ETI}">I 3 RAMI</div>
  <div style="margin-top:8px">
    {ramo(RAMI[2][2], f'<i>y</i> = 13 − 2{AX}', f'{AX} ≤ 2')}
    {ramo(RAMI[1][2], f'<i>y</i> = 11 − 2{AX}', f'{AX} ≤ 3')}
    {ramo(RAMI[0][2], f'<i>y</i> = 9 − 2{AX}', f'{AX} ≤ 4')}
  </div>
  <div style="display:flex;align-items:center;gap:14px;margin-top:14px">
    {stella_svg(40)}<div style="font-weight:700;font-size:26px;color:{INK}">La stella: il vertice <span class="mm" style="font-size:26px">(0, 13)</span></div>
  </div>
</div>"""
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1 · Buon Natale</span>
  <div class="display" style="font-size:84px;line-height:1.1;margin-top:26px">L'albero di Natale<br>con {hl('y = |x|')}</div>
  <div class="card" style="margin-top:36px;padding:26px 34px 26px 14px;display:flex;gap:18px;align-items:center">
    {albero()}
    {colonna}
  </div>
  <div style="margin-top:22px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:22px 36px">
    {stella_svg(54)}
    <div style="font-weight:800;font-size:36px">Buon Natale da Ripeti al Poliba!</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


# ------------------------------------------------ stories (1080x1920)
def confronto(ok, sopra, sotto, top):
    return f"""<div class="card" style="margin-top:{top}px;padding:34px 44px 36px">
  <div style="display:flex;align-items:center;gap:26px">{segno(ok, 62)}<div style="font-weight:800;font-size:34px;color:{BLUE if ok else MUTED}">{sopra}</div></div>
  <div class="mm" style="font-size:50px;margin-top:22px;color:{INK if ok else MUTED}">{sotto}</div>
</div>"""


def carta_m(*a, **k):
    h = carta(*a, **k)
    return h.replace('</style>', MATH_CSS + '</style>', 1)


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G37_story_1': lambda: carta_m('Buon Natale', f"L'albero con<br>{hl('y = |x|')}",
                                   elenco([f'Ribalta: <span class="mm" style="font-size:42px"><i>y</i> = −{AX}</span>',
                                           f'Stringi: <span class="mm" style="font-size:42px"><i>y</i> = −2{AX}</span>',
                                           f'Alza: <span class="mm" style="font-size:42px"><i>y</i> = 13 − 2{AX}</span>'],
                                          "Ripeti con 11 e con 9 e hai i tre rami. L'albero intero è nel post di oggi."), size=124),
    'G37_story_2': lambda: carta_m('Consiglio pratico', f"Prima moltiplica,<br>poi {hl('alza')}",
                                   confronto(True, 'Il vertice va a quota 13', f'−2{AX} + 13 = 13 − 2{AX}', 50)
                                   + confronto(False, 'Il vertice va a quota 26', f'2 · (−{AX} + 13) = 26 − 2{AX}', 30)
                                   + testo_muto(f'Controlla con un punto:<br>in <span class="mm" style="font-size:44px;color:{MUTED}"><i>x</i> = 0</span> deve venire 13.', 40), size=112),
    'G37_story_3': lambda: blu('Analisi 1', f"Un grafico che<br>non {hl('torna')}?",
                               "Quando riparti, portalo a un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=112),
}


def posts():
    return [("C37_natale", c37(), PW, PH)]


if __name__ == '__main__':
    import sys
    cosa = sys.argv[1] if len(sys.argv) > 1 else 'tutto'
    jobs = []
    if cosa in ('tutto', 'post'):
        jobs += posts()
    if cosa in ('tutto', 'stories'):
        jobs += [(k, f(), SW, SH) for k, f in STORIES.items()]
    render(jobs)
    print('ok', len(jobs))
