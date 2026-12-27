# Post e stories del 30/12/2026 (C42, G42): Fisica 1 · Il moto circolare uniforme: la forza centripeta non è una forza in più.
# Terzo carosello della settimana dopo C40 (Informatica) e C41 (Analisi 1), sulla terza materia prioritaria, come C35 il 23/12.
# Segue C28 (il diagramma delle forze). Fisica ricontrollata due volte (g ≈ 9,81 m/s²):
#   T = periodo (s), f = 1/T (Hz), ω = 2π/T = 2π f (rad/s), v = ω r (m/s), v tangente alla circonferenza;
#   modulo di v costante ma direzione che cambia → accelerazione centripeta a_c = v²/r = ω² r, verso il centro;
#   a_c ∝ v²: velocità doppia → accelerazione 4 volte più grande;
#   2ª legge lungo il raggio: Σ F (componenti verso il centro) = m v²/r; la «forza centripeta» è questa somma;
#   chi la fornisce: auto in curva piana → attrito statico; pallina su un tavolo legata a un filo → tensione; Luna → gravità;
#   esempio: curva piana, r = 50 m, μs = 0,80: N = m g, F_a = m v²/r ≤ μs m g → v_max = √(μs g r)
#     = √(0,80 · 9,81 · 50) = √392,4 ≈ 19,8 m/s ≈ 71 km/h (19,81 · 3,6 = 71,3); la massa si semplifica;
#   forza centrifuga: non c'è nel riferimento inerziale (il suolo), compare solo nel riferimento non inerziale dell'auto;
#   giri al minuto → rad/s: × 2π ÷ 60; 120 giri/min = 120 · 2π / 60 = 4π ≈ 12,6 rad/s;
#   unità: v²/r → (m/s)²/m = m/s² (un'accelerazione); v/r → (m/s)/m = 1/s (non è un'accelerazione).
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
from build_c30 import rad
from build_c31 import CSS, i_, sub, eq, s_, g, testa, card_formula, errore
from build_c35 import risf, calcolo

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
F = "font-family:InterX,sans-serif"

V2 = f"<span>{i_('v')}<sup>2</sup></span>"
AC = g('a', 'c')
OMEGA = i_('ω')
PI = s_('π')
MU = g('μ', 's')
FA = g('F', 'a')
V_SU_R = frac(V2, i_('r'))


# ------------------------------------------------ disegni
def cerchio(w=560, pos=(35,), v=True, a=False, raggio=False, deco=False, VW=600, VH=600, R=210, lv=150, la=120, verso=True, vista=None):
    """Circonferenza di centro C, percorsa in senso antiorario. pos = angoli (gradi) delle posizioni della pallina."""
    cx, cy = VW / 2, VH / 2
    col = SKY if deco else BLUE
    vx, vy, vw, vh = vista or (0, 0, VW, VH)
    out = [f'<svg width="{w}" height="{w * vh / vw:.0f}" viewBox="{vx} {vy} {vw} {vh}" style="flex:none" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{col}" stroke-width="{7 if deco else 6}" stroke-dasharray="{"22 16" if deco else "16 12"}"/>')
    if verso and not deco:
        # freccia del verso di rotazione (antiorario), a sinistra in basso
        a0, a1 = math.radians(200), math.radians(240)
        rr = R + 44
        x0, y0 = cx + rr * math.cos(a0), cy - rr * math.sin(a0)
        x1, y1 = cx + rr * math.cos(a1), cy - rr * math.sin(a1)
        out.append(f'<path d="M{x0:.1f},{y0:.1f} A{rr},{rr} 0 0 0 {x1:.1f},{y1:.1f}" fill="none" stroke="{MUTED}" stroke-width="5" stroke-linecap="round"/>')
        # punta tangente al verso antiorario in a1
        tx, ty = -math.sin(a1), -math.cos(a1)
        out.append(freccia(x1 - tx * 4, y1 - ty * 4, x1 + tx * 26, y1 + ty * 26, MUTED, 5, 22))
    if not deco:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{INK}"/>')
        out.append(etichetta(cx - 30, cy + 30, 'C', MUTED, 34))
    for ang in pos:
        t = math.radians(ang)
        bx, by = cx + R * math.cos(t), cy - R * math.sin(t)
        if raggio and not deco:
            out.append(f'<line x1="{cx}" y1="{cy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{INK}" stroke-width="4"/>')
            mx, my = (cx + bx) / 2, (cy + by) / 2
            nx, ny = -math.sin(t), -math.cos(t)          # perpendicolare al raggio (verso esterno-sinistra)
            out.append(etichetta(mx + nx * 30, my + ny * 30, 'r', INK, 40))
        if a and not deco:
            ux, uy = (cx - bx) / R, (cy - by) / R       # verso il centro
            ex, ey = bx + ux * la, by + uy * la
            out.append(freccia(bx + ux * 22, by + uy * 22, ex, ey, ROSSO, 8, 26))
            px, py = -uy, ux
            out.append(etichetta(ex + px * 34 + ux * -30, ey + py * 34 + uy * -30, 'a', ROSSO, 38, pedice='c'))
        if v and not deco:
            tx, ty = -math.sin(t), -math.cos(t)          # tangente, verso antiorario (coordinate SVG)
            ex, ey = bx + tx * lv, by + ty * lv
            out.append(freccia(bx + tx * 22, by + ty * 22, ex, ey, BLUE, 8, 26))
            ox_, oy_ = math.cos(t), -math.sin(t)          # verso l'esterno
            out.append(etichetta(ex + ox_ * 34, ey + oy_ * 34, 'v', BLUE, 40))
        out.append(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{28 if deco else 20}" fill="{"none" if deco else HL}" stroke="{SKY if deco else INK}" stroke-width="{7 if deco else 6}"/>')
    out.append('</svg>')
    return "".join(out)


def auto(w=560, VW=900, VH=440):
    """L'auto vista da dietro, ridotta a un punto: peso, normale e attrito verso il centro della curva (a sinistra)."""
    suolo = 330
    cx = 620
    out = [f'<svg width="{w}" height="{w * VH / VW:.0f}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<line x1="20" y1="{suolo}" x2="{VW - 20}" y2="{suolo}" stroke="#A8B8D8" stroke-width="5" stroke-linecap="round"/>')
    # carrozzeria vista da dietro
    out.append(f'<rect x="{cx - 120}" y="{suolo - 150}" width="240" height="105" rx="26" fill="#fff" stroke="{INK}" stroke-width="6"/>')
    out.append(f'<path d="M{cx - 82},{suolo - 150} L{cx - 60},{suolo - 205} L{cx + 60},{suolo - 205} L{cx + 82},{suolo - 150}" fill="{SKY}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    for dx in (-80, 80):
        out.append(f'<rect x="{cx + dx - 26}" y="{suolo - 52}" width="52" height="52" rx="12" fill="{INK}"/>')
    oy = suolo - 100
    L = 165
    out.append(freccia(cx, oy, cx, oy - L, BLUE, 9, 30))
    out.append(etichetta(cx + 30, oy - L + 14, 'N', BLUE, 42, 'start'))
    out.append(freccia(cx, oy, cx, oy + L, BLUE, 9, 30))
    out.append(etichetta(cx + 30, oy + L - 14, 'P', BLUE, 42, 'start'))
    out.append(freccia(cx, oy, cx - 260, oy, ROSSO, 9, 30))
    out.append(etichetta(cx - 225, oy - 42, 'F', ROSSO, 42, 'middle', 'a'))
    out.append(f'<circle cx="{cx}" cy="{oy}" r="10" fill="{INK}"/>')
    # verso il centro della curva, in alto a sinistra
    out.append(freccia(330, 46, 40, 46, MUTED, 5, 20))
    out.append(f'<text x="40" y="92" dominant-baseline="central" style="{F};font-weight:700;font-size:30px" fill="{MUTED}">verso il centro della curva</text>')
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------ pezzi delle slide
def riga_g(chip, titolo, testo, ultimo=False, chip_w=230):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:28px;padding:16px 0;{bordo}">
  <div style="flex:none;width:{chip_w}px;display:flex;justify-content:center;background:{SKY};border-radius:22px;padding:14px 0"><span class="m" style="font-size:34px;color:{BLUE}">{chip}</span></div>
  <div><div style="font-weight:800;font-size:33px;color:{INK}">{titolo}</div>
  <div style="font-weight:600;font-size:27px;line-height:1.32;color:#344054;margin-top:2px">{testo}</div></div></div>"""


def chip_m(*parti):
    return "".join(parti)


def riga_chi(caso, forza, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;padding:22px 0;{bordo}">
  <div style="font-weight:700;font-size:31px;line-height:1.28;color:{INK}">{caso}</div>
  <span style="flex:none;display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:27px;padding:10px 22px;border-radius:999px">{forza}</span></div>"""


SOMMA = m(s_('Σ'), g('F', 'verso il centro'), eq(), i_('m'), V_SU_R, size=56)


# ------------------------------------------------ slide
def cover():
    deco = cerchio(w=620, deco=True, pos=(35,))
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-100px;bottom:20px;opacity:.95">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Fisica 1</span>
  <div class="display" style="font-size:118px;margin-top:40px">Il moto<br>{hl('circolare')}</div>
  <div class="display" style="font-size:62px;margin-top:26px;color:{BLUE}">La forza centripeta<br>non è una forza in più</div>
  <div class="body" style="margin-top:36px;color:{MUTED};max-width:600px">Le grandezze, l'accelerazione verso il centro, l'esempio dell'auto in curva e 3 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_grandezze():
    righe = (riga_g(i_('T'), 'Il periodo', 'il tempo di un giro, in secondi')
             + riga_g(chip_m(i_('f'), eq(), s_('1 /'), i_('T')), 'La frequenza', 'i giri al secondo, in hertz (Hz)')
             + riga_g(chip_m(OMEGA, eq(), s_('2π /'), i_('T')), 'La velocità angolare', "l'angolo al secondo, in rad/s")
             + riga_g(chip_m(i_('v'), eq(), OMEGA, i_('r')), 'La velocità', 'tangente alla circonferenza, in m/s', True))
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Un giro, 4 {hl('grandezze')}</div>
  <div class="card" style="margin-top:28px;padding:18px 40px 18px 24px;display:flex;align-items:center;gap:26px">
    {cerchio(w=280, pos=(35,), raggio=True, VW=640, VH=600, lv=150, vista=(50, 5, 520, 550))}
    <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054"><b style="color:{INK}">Uniforme</b> vuol dire che ogni giro dura lo stesso tempo. La velocità {i_('v')} è sempre tangente alla circonferenza di raggio {i_('r')}.</div>
  </div>
  <div class="card" style="margin-top:20px;padding:4px 36px">{righe}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_accelerazione():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Verso il {hl('centro')}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">Il modulo di {i_('v')} non cambia, la direzione sì: per questo c'è un'accelerazione, sempre diretta verso il centro.</div>
  <div class="card" style="margin-top:24px;padding:18px 30px 12px;display:flex;justify-content:center">{cerchio(w=380, pos=(90, 0), a=True, VW=640, VH=620, R=200, lv=140, la=120, vista=(60, 40, 540, 520))}</div>
  {card_formula(m(AC, eq(), V_SU_R, eq(), f"<span>{i_('ω')}<sup>2</sup></span>", i_('r'), size=60),
                "Velocità doppia, accelerazione 4 volte più grande: conta il quadrato.", top=22, pad="28px 40px")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_forze():
    chi = (riga_chi("Un'auto in curva su strada piana", "l'attrito")
           + riga_chi("Una pallina su un tavolo, legata a un filo", 'la tensione')
           + riga_chi('La Luna attorno alla Terra', 'la gravità', True))
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Le forze, poi la {hl('somma')}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">Fai il diagramma delle forze come sempre, scegli un asse verso il centro e scrivi la seconda legge su quell'asse:</div>
  {card_formula(SOMMA, "La «forza centripeta» è il nome di questa somma: non è una forza da aggiungere al disegno.", top=24, pad="32px 40px")}
  <div style="margin-top:30px;font-weight:800;font-size:24px;letter-spacing:.14em;color:{BLUE}">CHI TIENE IL CORPO IN CURVA</div>
  <div class="card" style="margin-top:14px;padding:4px 40px">{chi}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_esempio():
    righe = (calcolo('IN VERTICALE', m(i_('N'), eq(), i_('m'), i_('g'), size=36))
             + calcolo('VERSO IL CENTRO', m(FA, eq(), i_('m'), V_SU_R, s_('≤'), MU, i_('m'), i_('g'), s_('→'),
                                           risf(i_('v'), s_('≤'), rad(f"{MU} {i_('g')} {i_('r')}")), size=36))
             + calcolo('LA VELOCITÀ MASSIMA', m(rad('0,80 · 9,81 · 50'), s_('≈'), ris('19,8 m/s'), s_('≈'), ris('71 km/h', True), size=36))
             .replace('border-bottom:2px solid #EEF2F6', 'border-bottom:none'))
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esempio</span>
  <div class="display" style="font-size:84px;margin-top:26px">L'auto in {hl('curva')}</div>
  <div class="body" style="margin-top:14px;font-size:30px;line-height:1.36;color:#344054">Curva piana di raggio 50 m, attrito statico <span style="white-space:nowrap">{i_('μ')}<sub style="font-size:.6em">s</sub> = 0,80.</span> Qual è la velocità massima senza slittare? (<span style="white-space:nowrap">{i_('g')} = 9,81 m/s²</span>)</div>
  <div class="card" style="margin-top:20px;padding:18px 30px 8px;display:flex;justify-content:center">{auto(w=560)}</div>
  <div class="card" style="margin-top:18px;padding:6px 40px 6px">{righe}</div>
  {nota("La massa si semplifica: non conta quanto pesa l'auto.", MUTED, 18)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:30px">3 errori che<br>costano {hl('punti')}</div>
  {errore(1, "La centripeta in più", "Nel diagramma vanno solo le forze vere: peso, normale, attrito, tensione. La centripeta è la loro somma verso il centro: se la disegni, la conti due volte.")}
  {errore(2, "La forza centrifuga", "Se studi il moto dal suolo, come negli esercizi standard, non c'è. Compare solo se ti metti sull'auto, in un riferimento non inerziale.")}
  {errore(3, "I giri al minuto", f"Prima di usare {OMEGA}, passa ai rad/s: moltiplica per 2π e dividi per 60. <span style='white-space:nowrap'>120 giri/min = 4π rad/s ≈ 12,6 rad/s.</span>")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c42():
    jobs = [("C42_circolare_1", cover()), ("C42_circolare_2", s_grandezze()), ("C42_circolare_3", s_accelerazione()),
            ("C42_circolare_4", s_forze()), ("C42_circolare_5", s_esempio()), ("C42_circolare_6", s_errori())]
    jobs.append(("C42_circolare_7", cta_blu(f'7/{TOT}', 'Fisica 1', f"La curva<br>non {hl('torna')}?",
                                            "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                            "Mandalo a chi deve dare Fisica 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def story_somma():
    chi = (riga_chi("Auto in curva", "l'attrito")
           + riga_chi("Pallina legata a un filo", 'la tensione')
           + riga_chi('La Luna', 'la gravità', True)).replace('font-size:31px', 'font-size:38px').replace('font-size:27px', 'font-size:32px')
    return f"""<div class="card" style="margin-top:50px;padding:40px 44px 20px">
  <div style="display:flex;justify-content:center">{m(s_('Σ'), g('F', 'verso il centro'), eq(), i_('m'), V_SU_R, size=62)}</div>
  <div style="margin-top:30px;border-top:2px solid #EEF2F6;padding-top:6px">{chi}</div>
</div>"""


def story_unita():
    def riga(ok, formula, unita, testo, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;gap:30px;padding:30px 0;{bordo}">
  {segno(ok, 76)}
  <div style="flex:1">{formula}
  <div style="font-weight:700;font-size:34px;color:{MUTED};margin-top:16px">{unita}</div></div>
  <div style="font-weight:700;font-size:32px;text-align:right;color:{BLUE if ok else ROSSO}">{testo}</div></div>"""
    return f"""<div class="card" style="margin-top:50px;padding:10px 48px">
  {riga(True, m(AC, eq(), V_SU_R, size=64), '(m/s)² / m = m/s²', "è un'accelerazione")}
  {riga(False, m(AC, eq(), frac(i_('v'), i_('r')), size=64), '(m/s) / m = 1/s', 'non lo è', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G42_story_1': lambda: story('Dal nuovo post', f"La centripeta<br>non si {hl('disegna')}",
                                 testo_muto("È la somma delle forze verso il centro, non una forza in più.", 44)
                                 + story_somma()
                                 + testo_muto("L'esempio dell'auto in curva e 3 errori da evitare sono nel nuovo post.", 40), 112),
    'G42_story_2': lambda: story('Consiglio pratico', f"Controlla le<br>{hl('unità')}",
                                 story_unita()
                                 + scheda("prima di mettere i numeri, guarda se la formula dà l'unità giusta. Se non torna, la formula è sbagliata.", 44), 116),
    'G42_story_3': lambda: blu('Fisica 1', f"La curva<br>non {hl('torna')}?",
                               "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c42()]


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
