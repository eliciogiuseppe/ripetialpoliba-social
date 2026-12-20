# Post e stories del 23/12/2026 (C35, G35): Fisica 1 · Il moto del proiettile in 4 passi.
# Terza materia prioritaria della settimana dopo C33 (Informatica) e C34 (Analisi 1); segue C28 e C31.
# Fisica ricontrollata due volte (attrito dell'aria trascurato, g ≈ 9,81 m/s²):
#   assi con origine nel punto di lancio e y verso l'alto: a_x = 0, a_y = −g;
#   v0x = v0 cos θ, v0y = v0 sin θ;
#   x = v0x t;  y = v0y t − ½ g t²;  v_y = v0y − g t;
#   punto più alto: v_y = 0  →  t = v0y / g;  atterraggio alla stessa quota: y = 0  →  t = 2 v0y / g;
#   esempio v0 = 20 m/s, θ = 30°: v0x = 20 · 0,866 ≈ 17,3 m/s, v0y = 20 · 0,5 = 10 m/s;
#     t_su = 10 / 9,81 ≈ 1,02 s;  y = 10 · 1,02 − ½ · 9,81 · 1,02² ≈ 10,2 − 5,1 ≈ 5,1 m  (= v0y² / 2g = 100 / 19,62 ≈ 5,10 m);
#     t_volo = 2 · 10 / 9,81 ≈ 2,04 s;  x = 17,3 · 2,04 ≈ 35,3 m  (= v0² sin 2θ / g = 400 · 0,866 / 9,81 ≈ 35,3 m);
#   nel punto più alto v_y = 0 ma v_x = v0 cos θ resta (≈ 17,3 m/s nell'esempio);
#   la gittata v0² sin 2θ / g vale solo con partenza e arrivo alla stessa quota;
#   sin 30 con la calcolatrice in radianti ≈ −0,988 (in gradi: 0,5).
# Niente date, niente prezzi, niente nomi di tutor.
import math
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota
from build_c19 import frac, ris, m
from build_c27 import segno, ROSSO, ROSSO_BG
from build_c28 import freccia, etichetta
from build_c31 import CSS, i_, sub, eq, s_, g, MEZZO, testa, card_formula, riga_caso, errore

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 8
F = "font-family:InterX,sans-serif"

V0 = g('v', '0')
V0X = g('v', '0x')
V0Y = g('v', '0y')
VX = g('v', 'x')
VY = g('v', 'y')
T2 = f"<span>{i_('t')}<sup>2</sup></span>"
TH = i_('θ')


# ------------------------------------------------ disegno della traiettoria
def traiettoria(w=820, theta=50, R=640, deco=False, assi=True, palla=True, v0=False, comp=False, ang=False,
                gravita=False, apice=False, quote=None, VW=900, VH=470, ox=120, oy=None, lv=170):
    """Parabola che parte dall'origine O e ricade alla stessa quota, a R pixel di distanza.
    quote = (testo altezza, testo distanza) per le misure dell'esempio."""
    oy = VH - 80 if oy is None else oy
    th = math.radians(theta)
    Hpx = R * math.tan(th) / 4
    xa, ya = ox + R / 2, oy - Hpx                 # punto più alto
    cx, cy = ox + R / 2, oy - 2 * Hpx             # controllo della Bézier quadratica
    col = "#A9C6F9" if deco else BLUE
    out = [f'<svg width="{w}" height="{w * VH / VW:.0f}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">']
    if assi:
        ac = SKY if deco else "#A8B8D8"
        out.append(freccia(ox - 30, oy, VW - 30, oy, ac, 5, 22))
        out.append(freccia(ox, oy + 30, ox, 40, ac, 5, 22))
        if not deco:
            out.append(etichetta(VW - 40, oy + 34, 'x', MUTED, 36))
            out.append(etichetta(ox - 34, 52, 'y', MUTED, 36))
            out.append(f'<text x="{ox - 30}" y="{oy + 34}" text-anchor="middle" dominant-baseline="central" style="{F};font-weight:800;font-size:32px" fill="{MUTED}">O</text>')
    out.append(f'<path d="M{ox},{oy} Q{cx:.1f},{cy:.1f} {ox + R},{oy}" fill="none" stroke="{col}" stroke-width="{7 if deco else 6}" '
               f'stroke-linecap="round" stroke-dasharray="{"22 16" if deco else "16 12"}"/>')
    if deco:
        bx, by = (ox + 2 * .3 * (1 - .3) * (cx - ox) + .3 ** 2 * R), (oy + 2 * .3 * (1 - .3) * (cy - oy))
        out.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="30" fill="{HL}" stroke="{INK}" stroke-width="7"/>')
    if quote and not deco:
        hq, dq = quote
        # altezza massima
        out.append(f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xa:.1f}" y2="{oy}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 9"/>')
        out.append(etichetta(xa + 18, (ya + oy) / 2, hq, INK, 34, 'start'))
        # distanza
        yq = oy + 44
        out.append(freccia(ox + (R / 2), yq, ox + 4, yq, INK, 4, 16))
        out.append(freccia(ox + (R / 2), yq, ox + R - 4, yq, INK, 4, 16))
        out.append(f'<rect x="{ox + R / 2 - 80}" y="{yq - 24}" width="160" height="48" fill="#fff"/>')
        out.append(f'<text x="{ox + R / 2}" y="{yq}" text-anchor="middle" dominant-baseline="central" style="{F};font-weight:800;font-size:34px" fill="{INK}">{dq}</text>')
    if gravita and not deco:
        gx, gy = ox + R * .80, oy - Hpx * 1.25
        out.append(freccia(gx, gy - 50, gx, gy + 60, ROSSO, 7, 24))
        out.append(etichetta(gx + 30, gy + 10, 'g', ROSSO, 42, 'start'))
    if apice and not deco:
        out.append(f'<circle cx="{xa:.1f}" cy="{ya:.1f}" r="20" fill="#fff" stroke="{INK}" stroke-width="6"/>')
        out.append(freccia(xa + 26, ya, xa + 150, ya, BLUE, 8, 26))
        out.append(etichetta(xa + 88, ya - 38, 'v', BLUE, 40, pedice='x'))
    if comp and not deco:
        ex, ey = ox + lv * math.cos(th), oy - lv * math.sin(th)
        out.append(f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ex:.1f}" y2="{oy}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="7 8"/>')
        out.append(f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{ox}" y2="{ey:.1f}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="7 8"/>')
        out.append(freccia(ox, oy, ex, oy, INK, 7, 24))
        out.append(freccia(ox, oy, ox, ey, INK, 7, 24))
        out.append(etichetta((ox + ex) / 2, oy + 40, 'v', INK, 36, pedice='0x'))
        out.append(etichetta(ox - 22, (oy + ey) / 2, 'v', INK, 36, 'end', pedice='0y'))
    if ang and not deco:
        r = 66
        out.append(f'<path d="M{ox + r},{oy} A{r},{r} 0 0 0 {ox + r * math.cos(th):.1f},{oy - r * math.sin(th):.1f}" fill="none" stroke="{INK}" stroke-width="4"/>')
        a2 = th / 2
        out.append(etichetta(ox + (r + 26) * math.cos(a2), oy - (r + 26) * math.sin(a2), 'θ', INK, 34))
    if v0 and not deco:
        ex, ey = ox + lv * math.cos(th), oy - lv * math.sin(th)
        out.append(freccia(ox, oy, ex, ey, BLUE, 9, 30))
        out.append(etichetta(ex - 22, ey - 30, 'v', BLUE, 42, 'end', pedice='0'))
    if palla and not deco:
        out.append(f'<circle cx="{ox}" cy="{oy}" r="20" fill="{HL}" stroke="{INK}" stroke-width="6"/>')
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------ pezzi delle slide
def moto(etich, colore, righe, sotto):
    rr = "".join(f'<div style="display:flex;justify-content:center;margin-top:18px">{r}</div>' for r in righe)
    return f"""<div class="card" style="margin-top:22px;padding:26px 40px 26px">
  <div style="display:flex;align-items:center;justify-content:space-between">
    <span style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{colore}">{etich}</span>
    <span style="font-weight:700;font-size:26px;color:{MUTED}">{sotto}</span>
  </div>{rr}</div>"""


def riga_tempo(quando, cond, risultato, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;padding:30px 0;{bordo}">
  <div><div style="font-weight:800;font-size:35px;color:{INK}">{quando}</div>
  <div style="margin-top:14px">{cond}</div></div>
  {risultato}</div>"""


def calcolo(etich, *righe):
    rr = "".join(f'<div style="margin-top:12px">{r}</div>' for r in righe)
    return f"""<div style="padding:18px 0;border-bottom:2px solid #EEF2F6">
  <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{BLUE}">{etich}</div>{rr}</div>"""


# ------------------------------------------------ slide
def cover():
    deco = traiettoria(w=820, deco=True, assi=False, theta=52, R=680)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-40px;bottom:150px;opacity:.95">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Fisica 1</span>
  <div class="display" style="font-size:118px;margin-top:40px">Il moto del<br>{hl('proiettile')}</div>
  <div class="display" style="font-size:62px;margin-top:26px;color:{BLUE}">Due moti in uno,<br>in 4 passi</div>
  <div class="body" style="margin-top:36px;color:{MUTED};max-width:820px">Assi, velocità iniziale, equazioni del moto e l'esempio del pallone.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_assi():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Scegli gli {hl('assi')}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">Origine nel punto di lancio, {i_('x')} in orizzontale e {i_('y')} verso l'alto.</div>
  <div class="card" style="margin-top:26px;padding:26px 30px 14px;display:flex;justify-content:center">{traiettoria(w=840, gravita=True)}</div>
  <div class="card" style="margin-top:22px;padding:26px 40px;display:flex;align-items:center;justify-content:center;gap:60px">
    {m(g('a', 'x'), eq(), s_('0'), size=48)}
    {m(g('a', 'y'), eq(), s_('−'), i_('g'), size=48)}
  </div>
  {nota("L'accelerazione è tutta in verticale. Trascuriamo l'attrito dell'aria.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_scomponi():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Scomponi {hl("<i>v</i><sub style='font-size:.55em;line-height:0'>0</sub>")}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">La velocità iniziale diventa due velocità: una in orizzontale e una in verticale.</div>
  <div class="card" style="margin-top:26px;padding:26px 30px 14px;display:flex;justify-content:center">{traiettoria(w=760, palla=False, v0=True, comp=True, ang=True, lv=230)}</div>
  <div class="card" style="margin-top:22px;padding:30px 40px;display:flex;flex-direction:column;align-items:center;gap:24px">
    {m(V0X, eq(), V0, s_('cos'), TH, size=50)}
    {m(V0Y, eq(), V0, s_('sin'), TH, size=50)}
  </div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_due_moti():
    orizz = moto('IN ORIZZONTALE', BLUE, [m(i_('x'), eq(), V0X, i_('t'), size=50)], 'velocità costante')
    vert = moto('IN VERTICALE', ROSSO, [m(i_('y'), eq(), V0Y, i_('t'), s_('−'), MEZZO, i_('g'), T2, size=50),
                                         m(VY, eq(), V0Y, s_('−'), i_('g'), i_('t'), size=50)], f"accelerazione −{i_('g')}")
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Due moti {hl('separati')}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">Ogni direzione ha le sue equazioni e non disturba l'altra.</div>
  {orizz}
  {vert}
  {nota(f"In verticale è un lancio verso l'alto, come se {i_('x')} non esistesse. In orizzontale {VX} non cambia mai.", MUTED, 28)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def risf(*parti, giallo=False):
    """Risultato evidenziato che contiene una frazione: gli elementi restano centrati in verticale."""
    return f'<span class="ris{" giallo" if giallo else ""}" style="display:inline-flex;align-items:center;gap:.26em;padding:.2em .45em">{"".join(parti)}</span>'


def s_tempo():
    righe = (riga_tempo('Il punto più alto', m(VY, eq(), s_('0'), size=42), m(risf(i_('t'), eq(), frac(V0Y, i_('g'))), size=46))
             + riga_tempo("L'atterraggio, alla stessa quota", m(i_('y'), eq(), s_('0'), size=42), m(risf(i_('t'), eq(), frac(f"2 {V0Y}", i_('g'))), size=46))
             + riga_tempo('Poi la distanza', f'<span style="font-weight:600;font-size:29px;color:{MUTED}">metti quel {i_("t")} in orizzontale</span>',
                          m(risf(i_('x'), eq(), V0X, i_('t'), giallo=True), size=46), True))
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(4, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Il {hl('tempo')} li collega</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">È l'unica grandezza in comune: trovalo da un'equazione e usalo nell'altra.</div>
  <div class="card" style="margin-top:26px;padding:4px 40px">{righe}</div>
  {nota(f"Se arriva a una quota diversa, scrivi {i_('y')} = quota d'arrivo e trova {i_('t')}: il metodo è lo stesso.", MUTED, 28)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_esempio():
    disegno = traiettoria(w=780, theta=30, R=660, VH=300, oy=210, palla=True, v0=False, quote=('5,1 m', '35,3 m'), assi=False)
    righe = (calcolo('SCOMPONI', m(V0X, eq(), s_('20 · cos 30°'), s_('≈'), s_('17,3 m/s'), size=34),
                     m(V0Y, eq(), s_('20 · sin 30°'), eq(), s_('10 m/s'), size=34))
             + calcolo('IN ALTO', m(i_('t'), eq(), s_('10 / 9,81'), s_('≈'), s_('1,02 s'), size=34),
                       m(i_('y'), eq(), s_('10 · 1,02 − ½ · 9,81 · 1,02²'), s_('≈'), ris('5,1 m'), size=34))
             + calcolo('A TERRA', m(i_('t'), eq(), s_('2 · 10 / 9,81'), s_('≈'), s_('2,04 s'), size=34),
                       m(i_('x'), eq(), s_('17,3 · 2,04'), s_('≈'), ris('35,3 m', True), size=34)).replace('border-bottom:2px solid #EEF2F6', 'border-bottom:none'))
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esempio</span>
  <div class="display" style="font-size:84px;margin-top:26px">Il {hl('pallone')}</div>
  <div class="body" style="margin-top:14px;font-size:30px;line-height:1.36;color:#344054">Parte da terra a 20 m/s, a 30° sull'orizzontale. Quanto sale e dove ricade? (<span style="white-space:nowrap">{i_('g')} = 9,81 m/s²</span>)</div>
  <div class="card" style="margin-top:20px;padding:18px 30px 6px;display:flex;justify-content:center">{disegno}</div>
  <div class="card" style="margin-top:18px;padding:6px 40px 6px">{righe}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    inner = f"""{top_bar(f'7/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:30px">3 errori che<br>costano {hl('punti')}</div>
  {errore(1, "Velocità zero in cima", f"Nel punto più alto si annulla solo {VY}. Resta {VX} = {V0} cos {TH}: il corpo va ancora avanti.")}
  {errore(2, f"{i_('g')} con il segno sbagliato", f"Con {i_('y')} verso l'alto l'accelerazione è −{i_('g')}. Con il + nell'equazione di {i_('y')}, il corpo non ricade più.")}
  {errore(3, "La gittata ovunque", f"<span style='white-space:nowrap'>{V0}² sin 2{TH} / {i_('g')}</span> vale solo se arriva alla stessa quota da cui parte. Se cade da un tavolo, usa {i_('y')} e trova {i_('t')}.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c35():
    jobs = [("C35_proiettile_1", cover()), ("C35_proiettile_2", s_assi()), ("C35_proiettile_3", s_scomponi()),
            ("C35_proiettile_4", s_due_moti()), ("C35_proiettile_5", s_tempo()), ("C35_proiettile_6", s_esempio()),
            ("C35_proiettile_7", s_errori())]
    jobs.append(("C35_proiettile_8", cta_blu(f'8/{TOT}', 'Fisica 1', f"La parabola<br>non {hl('torna')}?",
                                             "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                             "Mandalo a chi deve dare Fisica 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def story_due_moti():
    return f"""<div class="card" style="margin-top:50px;padding:36px 44px 40px">
  <div style="font-weight:800;font-size:28px;letter-spacing:.14em;color:{BLUE}">IN ORIZZONTALE</div>
  <div style="display:flex;justify-content:center;margin-top:22px">{m(i_('x'), eq(), V0X, i_('t'), size=64)}</div>
  <div style="border-top:2px solid #EEF2F6;margin-top:34px;padding-top:30px;font-weight:800;font-size:28px;letter-spacing:.14em;color:{ROSSO}">IN VERTICALE</div>
  <div style="display:flex;justify-content:center;margin-top:22px">{m(i_('y'), eq(), V0Y, i_('t'), s_('−'), MEZZO, i_('g'), T2, size=60)}</div>
</div>"""


def story_calcolatrice():
    def riga(ok, modo, html, testo, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;gap:30px;padding:42px 0;{bordo}">
  {segno(ok, 76)}
  <div style="flex:1"><div style="font-weight:800;font-size:26px;letter-spacing:.14em;color:{MUTED}">{modo}</div>
  <div style="margin-top:12px">{html}</div></div>
  <div style="font-weight:700;font-size:32px;color:{BLUE if ok else ROSSO}">{testo}</div></div>"""
    return f"""<div class="card" style="margin-top:50px;padding:10px 48px">
  {riga(True, 'IN GRADI · DEG', m(s_('sin 30°'), eq(), s_('0,5'), size=64), 'è 30°')}
  {riga(False, 'IN RADIANTI · RAD', m(s_('sin 30'), s_('≈'), s_('−0,99'), size=64), 'non è 30°', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G35_story_1': lambda: story('Dal nuovo post', f"Due moti<br>in {hl('uno')}",
                                 testo_muto("Il proiettile si studia separando le due direzioni.", 44)
                                 + story_due_moti()
                                 + testo_muto("Il tempo è lo stesso per tutti e due. I 4 passi e l'esempio sono nel nuovo post.", 40), 116),
    'G35_story_2': lambda: story('Consiglio pratico', f"Prima di tutto,<br>la {hl('calcolatrice')}",
                                 story_calcolatrice()
                                 + scheda("se gli angoli del testo sono in gradi, controlla che la calcolatrice sia in gradi (DEG) prima di iniziare.", 50), 108),
    'G35_story_3': lambda: blu('Fisica 1', f"La parabola<br>non {hl('torna')}?",
                               "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c35()]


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
