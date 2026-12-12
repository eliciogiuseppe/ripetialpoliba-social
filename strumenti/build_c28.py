# Post e stories del 15/12/2026 (C28, G28): Fisica 1 · Il diagramma delle forze in 4 passi.
# Esempio: un blocco su un piano inclinato di un angolo α, con attrito.
# Fisica ricontrollata due volte: peso verticale (P = m g), normale perpendicolare al piano,
# attrito lungo il piano contro lo scivolamento; assi lungo e perpendicolare al piano:
#   x: m g sin α − F_a = m a      y: N − m g cos α = 0  →  N = m g cos α
# Niente date, niente prezzi, niente nomi di tutor.
import math
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota
from build_c19 import MATH_CSS, m, ris
from build_c21 import badge

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
ROSSO, ROSSO_BG = "#B42318", "#FEE4E2"
SPENTO = "#A8B8D8"
CSS = MATH_CSS + """
.m sub{font-size:.6em;line-height:0;position:relative;top:.32em;vertical-align:baseline}
"""

ALFA = 30
SA, CA = math.sin(math.radians(ALFA)), math.cos(math.radians(ALFA))
D = (CA, SA)       # lungo il piano, verso il basso (coordinate SVG: y verso il basso)
N_ = (SA, -CA)     # perpendicolare al piano, verso l'esterno
F = "font-family:InterX,sans-serif"


# ------------------------------------------------ disegno del piano inclinato
def freccia(x1, y1, x2, y2, col, sw=9, testa=30, tratteggio=False):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bx, by = x2 - ux * testa, y2 - uy * testa
    px, py = -uy, ux
    hw = testa * .55
    dash = ' stroke-dasharray="14 11"' if tratteggio else ''
    cap = 'butt' if tratteggio else 'round'
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="{cap}"{dash}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px * hw:.1f},{by + py * hw:.1f} {bx - px * hw:.1f},{by - py * hw:.1f}" fill="{col}"/>')


def etichetta(x, y, testo, col, size=38, anchor="middle", pedice=None):
    p = f'<tspan font-size="{int(size * .62)}" dy="{size * .22:.0f}">{pedice}</tspan>' if pedice else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" dominant-baseline="central" '
            f'style="{F};font-weight:800;font-style:italic;font-size:{size}px" fill="{col}">{testo}{p}</text>')


def scena(forze=(), evidenzia=(), componenti=False, assi=False, w=840, blocco=None, tri=None, deco=False,
          vista=None, sbagliata=False, assi_in=(775, 105), moto=False):
    """Piano inclinato di ALFA gradi con il blocco. forze: sottoinsieme di P, N, Fa.
    vista = (x, y, larghezza, altezza): ritaglio del disegno attorno al blocco."""
    VW, VH = 900, 470
    vx, vy, vw, vh = vista or (0, 0, VW, VH)
    bx0, by0, lung = 40, 440, 700
    ax, ay = bx0, by0 - lung * math.tan(math.radians(ALFA))
    cx, cy = bx0 + lung, by0
    tri_fill, tri_stroke = tri or ((SKY, BLUE) if not deco else ('none', SKY))
    b_fill, b_stroke = blocco or (('#fff', INK) if not deco else ('none', SKY))
    out = [f'<svg width="{w}" height="{w * vh / vw:.0f}" viewBox="{vx} {vy} {vw} {vh}" xmlns="http://www.w3.org/2000/svg">']
    # piano e suolo
    out.append(f'<line x1="10" y1="{by0}" x2="{VW - 10}" y2="{by0}" stroke="{tri_stroke if deco else SPENTO}" stroke-width="5" stroke-linecap="round"/>')
    out.append(f'<polygon points="{ax},{ay:.1f} {bx0},{by0} {cx},{cy}" fill="{tri_fill}" stroke="{tri_stroke}" stroke-width="6" stroke-linejoin="round"/>')
    # angolo alfa in basso a destra
    r = 110
    out.append(f'<path d="M{cx - r},{cy} A{r},{r} 0 0 1 {cx - r * CA:.1f},{cy - r * SA:.1f}" fill="none" stroke="{tri_stroke if deco else BLUE}" stroke-width="5"/>')
    if not deco and vx + vw > 650:
        out.append(etichetta(cx - r - 46, cy - 30, 'α', BLUE, 40))
    # blocco
    t, s = .5, 120
    px, py = ax + t * (cx - ax), ay + t * (cy - ay)
    ox, oy = px + N_[0] * s / 2, py + N_[1] * s / 2
    ang = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    pts = " ".join(f"{ox + D[0] * a * s / 2 + N_[0] * b * s / 2:.1f},{oy + D[1] * a * s / 2 + N_[1] * b * s / 2:.1f}" for a, b in ang)
    out.append(f'<polygon points="{pts}" fill="{b_fill}" stroke="{b_stroke}" stroke-width="6" stroke-linejoin="round"/>')
    LP = 190

    def col(nome):
        return BLUE if (not evidenzia or nome in evidenzia) else SPENTO

    if componenti:
        par = (ox + D[0] * LP * SA, oy + D[1] * LP * SA)
        perp = (ox - N_[0] * LP * CA, oy - N_[1] * LP * CA)
        # parallelogramma
        out.append(f'<line x1="{par[0]:.1f}" y1="{par[1]:.1f}" x2="{ox:.1f}" y2="{oy + LP:.1f}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="6 8"/>')
        out.append(f'<line x1="{perp[0]:.1f}" y1="{perp[1]:.1f}" x2="{ox:.1f}" y2="{oy + LP:.1f}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="6 8"/>')
        out.append(freccia(ox, oy, *par, INK, 7, 26, True))
        out.append(freccia(ox, oy, *perp, INK, 7, 26, True))
        out.append(f'<text x="{par[0] + 18:.1f}" y="{par[1] + 34:.1f}" text-anchor="start" dominant-baseline="central" style="{F};font-weight:700;font-size:30px" fill="{INK}"><tspan font-style="italic">m g</tspan> sin <tspan font-style="italic">α</tspan></text>')
        out.append(f'<text x="{perp[0] - 18:.1f}" y="{perp[1] + 6:.1f}" text-anchor="end" dominant-baseline="central" style="{F};font-weight:700;font-size:30px" fill="{INK}"><tspan font-style="italic">m g</tspan> cos <tspan font-style="italic">α</tspan></text>')
    if 'P' in forze:
        out.append(freccia(ox, oy, ox, oy + LP, col('P')))
        out.append(etichetta(ox + 34, oy + LP - 6, 'P', col('P'), 42, 'start'))
    if 'N' in forze:
        nx, ny = ox + N_[0] * LP * CA, oy + N_[1] * LP * CA
        out.append(freccia(ox, oy, nx, ny, col('N')))
        out.append(etichetta(nx + 34, ny + 10, 'N', col('N'), 42, 'start'))
    if 'Fa' in forze:
        fx, fy = ox - D[0] * 105, oy - D[1] * 105
        out.append(freccia(ox, oy, fx, fy, col('Fa')))
        out.append(etichetta(fx - 24, fy - 32, 'F', col('Fa'), 42, 'end', 'a'))
    if sbagliata:
        wx, wy = ox - N_[0] * 165, oy - N_[1] * 165
        out.append(freccia(ox, oy, wx, wy, ROSSO, 7, 26, True))
        out.append(etichetta(wx - 26, wy + 22, '✗', ROSSO, 40))
    if moto:
        mx, my = ox + D[0] * 165, oy + D[1] * 165
        out.append(freccia(ox, oy, mx, my, ROSSO, 7, 26, True))
        out.append(etichetta(mx + 10, my + 44, '✗', ROSSO, 46))
    if forze or componenti:
        out.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="9" fill="{INK}"/>')
    if assi:
        o = assi_in
        L = 95
        xe = (o[0] + D[0] * L, o[1] + D[1] * L)
        ye = (o[0] + N_[0] * L, o[1] + N_[1] * L)
        out.append(freccia(*o, *xe, MUTED, 5, 20))
        out.append(freccia(*o, *ye, MUTED, 5, 20))
        out.append(etichetta(xe[0] + 4, xe[1] + 30, 'x', MUTED, 34))
        out.append(etichetta(ye[0] + 26, ye[1] + 8, 'y', MUTED, 34))
    out.append('</svg>')
    return "".join(out)


def corpo_solo(w=300):
    """Il blocco staccato dal piano, ridotto a un punto."""
    s = 130
    VW = VH = 260
    ox, oy = VW / 2, VH / 2
    ang = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    pts = " ".join(f"{ox + D[0] * a * s / 2 + N_[0] * b * s / 2:.1f},{oy + D[1] * a * s / 2 + N_[1] * b * s / 2:.1f}" for a, b in ang)
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">'
            f'<polygon points="{pts}" fill="{HL}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="{ox}" cy="{oy}" r="11" fill="{INK}"/>'
            f'<text x="{ox + 22}" y="{oy - 18}" dominant-baseline="central" style="{F};font-weight:800;font-style:italic;font-size:36px" fill="{INK}">m</text></svg>')


# ------------------------------------------------ pezzi delle slide
def testa(i, pill, size=150):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:{size}px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def segno(ok, d=54):
    bg, c, t = (SKY, BLUE, '✓') if ok else (ROSSO_BG, ROSSO, '✗')
    return f'<div style="flex:none;width:{d}px;height:{d}px;border-radius:17px;background:{bg};color:{c};display:flex;align-items:center;justify-content:center;font-family:InterX,sans-serif;font-weight:900;font-size:{int(d * .58)}px">{t}</div>'


def card_scena(svg, top=30, pad="26px 30px 18px"):
    return f'<div class="card" style="margin-top:{top}px;padding:{pad};display:flex;justify-content:center">{svg}</div>'


def i_(t):
    return f'<i>{t}</i>'


FA = f'{i_("F")}<sub>a</sub>'


def riga_contatto(chi, simbolo, testo, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:22px;padding:20px 0;{bordo}">
  <div style="flex:none;width:68px;height:68px;border-radius:20px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-family:InterX;font-weight:800;font-style:italic;font-size:38px">{simbolo}</div>
  <div><div style="font-weight:800;font-size:33px;color:{INK}">{chi}</div>
  <div style="font-weight:600;font-size:28px;line-height:1.32;color:#344054;margin-top:2px">{testo}</div></div></div>"""


# ------------------------------------------------ slide
def cover():
    deco = scena(w=900, deco=True)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-60px;bottom:40px;opacity:.95">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Fisica 1</span>
  <div class="display" style="font-size:112px;margin-top:40px">Il diagramma<br>delle {hl('forze')}</div>
  <div class="display" style="font-size:72px;margin-top:24px;color:{BLUE}">in 4 passi</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">Il primo passo di quasi ogni esercizio di dinamica, con l'esempio del blocco sul piano inclinato.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_isola():
    piccola = scena(w=470, blocco=(HL, INK))
    pannello = f"""<div class="card" style="margin-top:34px;padding:30px 34px 30px">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <div style="display:flex;flex-direction:column;align-items:center;gap:6px">
      <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">LA SCENA</div>{piccola}</div>
    <svg width="64" height="40" viewBox="0 0 64 40"><path d="M4 20H54M40 6l16 14-16 14" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div style="display:flex;flex-direction:column;align-items:center;gap:6px">
      <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">IL CORPO DA SOLO</div>{corpo_solo(250)}</div>
  </div>
</div>"""
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Passo 1 di 4')}
  <div class="display" style="font-size:86px;margin-top:30px">Isola il<br>{hl('corpo')}</div>
  {pannello}
  <div class="body" style="margin-top:34px;font-size:36px;color:#344054">Scegli il corpo che studi e disegnalo staccato dal resto. Nel diagramma vanno solo le forze che agiscono <b style="color:{INK}">su di lui</b>.</div>
  {nota("Più corpi, come due blocchi legati da una fune? Un diagramma per ciascuno.", MUTED, 26).replace('font-size:31px', 'font-size:30px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_peso():
    righe = [(True, f"{i_('P')} verticale,<br>verso il basso"), (False, f"{i_('P')} perpendicolare<br>al piano")]
    corpo = ""
    for k, (ok, t) in enumerate(righe):
        bordo = "border-bottom:2px solid #EEF2F6;" if k == 0 else ""
        corpo += f"""<div style="display:flex;align-items:center;gap:26px;padding:16px 0;{bordo}">{segno(ok)}
  <div style="font-weight:700;font-size:31px;line-height:1.25;color:{INK}">{t}</div></div>"""
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Passo 2 di 4')}
  <div class="display" style="font-size:86px;margin-top:30px">Prima il {hl('peso')}</div>
  <div style="display:flex;gap:24px;margin-top:34px;align-items:stretch">
    <div class="card" style="flex:none;width:400px;padding:20px 20px;display:flex;align-items:center;justify-content:center">{scena(('P',), w=360, vista=(245, 60, 320, 360), sbagliata=True)}</div>
    <div style="flex:1;display:flex;flex-direction:column;gap:24px">
      <div class="card" style="padding:30px 30px;display:flex;flex-direction:column;align-items:center;gap:16px">
        <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">IL PESO</div>
        {m(i_('P'), '<span>=</span>', ris(f"{i_('m')} {i_('g')}"), size=56)}
        <div style="font-weight:600;font-size:27px;line-height:1.3;color:{MUTED};text-align:center">con {i_('g')} ≈ 9,81 m/s²</div>
      </div>
      <div class="card" style="flex:1;padding:6px 30px;display:flex;flex-direction:column;justify-content:center">{corpo}</div>
    </div>
  </div>
  {nota("Il peso agisce sempre, anche se il corpo non tocca niente. È la prima freccia da disegnare.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_contatti():
    lista = (riga_contatto("Una superficie", 'N', "la normale, perpendicolare alla superficie")
             + riga_contatto("L'attrito", 'F<span style="font-size:.6em;position:relative;top:.3em">a</span>', "lungo la superficie, contro lo scivolamento")
             + riga_contatto("Una fune", 'T', "la tensione, lungo la fune: tira, non spinge", True))
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Passo 3 di 4')}
  <div class="display" style="font-size:86px;margin-top:30px">Poi i {hl('contatti')}</div>
  <div class="body" style="margin-top:20px;font-size:35px;color:#344054">Una forza per ogni cosa che tocca il corpo.</div>
  <div style="display:flex;gap:24px;margin-top:30px;align-items:stretch">
    <div class="card" style="flex:none;width:390px;padding:20px 16px;display:flex;align-items:center;justify-content:center">{scena(('P', 'N', 'Fa'), evidenzia=('N', 'Fa'), w=358, vista=(245, 22, 345, 385))}</div>
    <div class="card" style="flex:1;padding:4px 30px;display:flex;flex-direction:column;justify-content:center">{lista}</div>
  </div>
  {nota("A parte il peso, ogni forza nasce da un contatto: niente contatto, niente forza.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_assi():
    ex = m(i_('m'), i_('g'), '<span>sin</span>', i_('α'), '<span>−</span>', f'<span>{FA}</span>', '<span>=</span>', i_('m'), i_('a'), size=38)
    ey = m(i_('N'), '<span>−</span>', i_('m'), i_('g'), '<span>cos</span>', i_('α'), '<span>=</span>', '<span>0</span>', size=38)
    ny = m(ris(f"{i_('N')} = {i_('m')} {i_('g')} cos {i_('α')}"), size=38)

    def eq(asse, html, dopo=''):
        return f"""<div style="display:flex;align-items:center;gap:24px;padding:16px 0">
  <span style="flex:none;display:inline-flex;align-items:center;justify-content:center;width:120px;background:{SKY};color:{BLUE};font-weight:800;font-size:26px;letter-spacing:.06em;padding:12px 0;border-radius:999px">lungo <i style="margin-left:8px">{asse}</i></span>
  {html}{dopo}</div>"""

    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(4, 'Passo 4 di 4')}
  <div class="display" style="font-size:86px;margin-top:30px">Assi e {hl('componenti')}</div>
  {card_scena(scena(('P', 'N', 'Fa'), evidenzia=('N', 'Fa'), componenti=True, assi=True, w=800, vista=(150, 18, 750, 440), assi_in=(790, 95)), 28, "16px 30px 10px")}
  <div class="card" style="margin-top:22px;padding:12px 40px 14px">
    {eq('x', ex)}
    <div style="border-top:2px solid #EEF2F6"></div>
    {eq('y', ey)}
    <div style="padding:0 0 10px 144px">{ny}</div>
  </div>
  {nota(f"Asse {i_('x')} lungo il piano: l'accelerazione ha una sola componente.", MUTED, 22).replace('font-size:31px', 'font-size:29px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def errore(n, titolo, spiega):
    return f"""<div class="card" style="margin-top:24px;padding:30px 44px 32px">
  <div style="display:flex;align-items:center;gap:20px">
    <span style="flex:none;display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">ERRORE {n}</span>
    <span style="font-weight:800;font-size:34px;color:{INK}">{titolo}</span>
  </div>
  <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:20px">{spiega}</div>
</div>"""


def s_errori():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:30px">3 errori che<br>costano {hl('punti')}</div>
  {errore(1, 'La «forza del moto»', "Il blocco scende, ma non serve una forza in più che lo spinga. Per ogni freccia chiediti chi la esercita: se non trovi nessuno, cancellala.")}
  {errore(2, f"{i_('N')} = {i_('m')} {i_('g')} sempre", f"Sul piano inclinato {i_('N')} = {i_('m')} {i_('g')} cos {i_('α')}. Ricavala dall'equazione lungo {i_('y')}, non a memoria.")}
  {errore(3, 'Azione e reazione insieme', "Le due forze del terzo principio agiscono su corpi diversi: nello stesso diagramma non ci vanno.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c28():
    jobs = [("C28_forze_1", cover()), ("C28_forze_2", s_isola()), ("C28_forze_3", s_peso()),
            ("C28_forze_4", s_contatti()), ("C28_forze_5", s_assi()), ("C28_forze_6", s_errori())]
    jobs.append(("C28_forze_7", cta_blu(f'7/{TOT}', 'Fisica 1', f"Le forze<br>non {hl('tornano')}?",
                                        "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                        "Mandalo a chi deve dare Fisica 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


STORIES = {
    'G28_story_1': lambda: story('Il primo passo', f"Fisica 1:<br>isola il {hl('corpo')}",
                                 testo_muto("Disegnalo da solo, staccato dal resto. Poi il peso e una forza per ogni contatto. I 4 passi sono nel nuovo post.", 44)
                                 + card_scena(scena(('P', 'N', 'Fa'), w=780, vista=(190, 18, 600, 440)), 50, "30px 30px 20px"), 110),
    'G28_story_2': lambda: story('Errore tipico', f"La «forza<br>del {hl('moto')}»",
                                 f'''<div style="display:flex;gap:40px;align-items:center;margin-top:56px">
  <div class="card" style="flex:none;padding:22px 26px 14px;display:flex;justify-content:center">{scena(('P', 'N', 'Fa'), w=380, vista=(245, 22, 345, 380), moto=True)}</div>
  <div class="body" style="flex:1;font-size:41px;color:{MUTED}">Il blocco scende, ma non serve una forza in più che lo spinga: basta la componente del peso.</div>
</div>'''
                                 + scheda("per ogni freccia chiediti chi esercita quella forza. Se non trovi nessuno, cancellala.", 50), 116),
    'G28_story_3': lambda: blu('Fisica 1', f"Le forze<br>non {hl('tornano')}?",
                               "Prenota un tutor di Fisica 1 che l'esame l'ha già passato.", url_pill(1180), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c28()]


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
