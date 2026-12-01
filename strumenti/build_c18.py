# Post e stories del 4/12/2026 (C18, G18): Informatica per l'ingegneria · Dal testo dell'esercizio all'algoritmo in 4 passi.
# Pseudocodice e diagramma di flusso, nessun linguaggio preciso (il linguaggio cambia da corso a corso).
# Esempio: il più grande tra N numeri. Niente esonero (Informatica non lo ha), niente date, niente prezzi.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda, riga_stadio
from build_g6_g12 import fai_cosi, cta_blu, testo_muto, tessera, nota

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
MONO = "'DejaVu Sans Mono',monospace"

FRECCIA_DX = f'''<svg width="210" height="210" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<rect x="10" y="30" width="30" height="40" rx="6" stroke="#fff" stroke-width="6"/>
<path d="M46 50 H80 M70 40 L80 50 L70 60" stroke="{HL}" stroke-width="7"/>
<circle cx="88" cy="50" r="5" fill="#fff"/></svg>'''


def testa(i, pill):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def traccia(testo, top=44, size=44):
    return f"""<div class="card" style="margin-top:{top}px;padding:36px 44px">
  <div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{MUTED}">LA TRACCIA</div>
  <div style="font-weight:700;font-size:{size}px;line-height:1.3;color:{INK};margin-top:14px">«{testo}»</div>
</div>"""


def chip(etichetta, testo):
    return f"""<div style="flex:1;background:#fff;border-radius:30px;padding:26px 30px;box-shadow:0 10px 30px rgba(16,24,40,.08)">
  <div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{BLUE}">{etichetta}</div>
  <div style="font-weight:700;font-size:36px;line-height:1.25;color:{INK};margin-top:10px">{testo}</div>
</div>"""


PSEUDO = [
    (0, "leggi il primo numero"),
    (0, "max ← primo numero"),
    (0, "finché ci sono altri numeri:"),
    (1, "leggi il prossimo numero x"),
    (1, "se x > max allora"),
    (2, "max ← x"),
    (0, "scrivi max"),
]


def pseudocodice(top=44, size=34, pad=40):
    righe = "".join(
        f'<div style="padding-left:{ind * 58}px;white-space:nowrap">'
        + (f'<span style="color:{BLUE}">{t.split(" ", 1)[0]}</span> {t.split(" ", 1)[1]}' if t.split(" ", 1)[0] in ("leggi", "finché", "se", "scrivi") else t)
        + '</div>'
        for ind, t in PSEUDO)
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}px {pad + 6}px">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.62;color:{INK}">{righe}</div>
</div>"""


# ------------------------------------------------ slide
def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-20px;bottom:10px;opacity:.95;transform:rotate(-8deg)">
  <svg width="540" height="540" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <rect x="34" y="6" width="32" height="16" rx="8" stroke="{SKY}" stroke-width="2.6"/>
  <path d="M50 22 V32" stroke="{SKY}" stroke-width="2.6"/>
  <path d="M50 32 L70 50 L50 68 L30 50 Z" stroke="{SKY}" stroke-width="2.6"/>
  <path d="M50 68 V78" stroke="{SKY}" stroke-width="2.6"/>
  <rect x="32" y="78" width="36" height="16" rx="3" stroke="{SKY}" stroke-width="2.6"/></svg></div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:112px;margin-top:40px">Dal testo<br>all'{hl('algoritmo')}</div>
  <div class="display" style="font-size:64px;margin-top:22px;color:{BLUE}">in 4 passi</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">Prima di scrivere codice. Valgono in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_dati():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(1, 'Passo 1')}
  <div class="display" style="font-size:96px;margin-top:44px">Cosa entra,<br>cosa {hl('esce')}</div>
  {traccia("Dati N numeri, trova il più grande.", 44)}
  <div style="display:flex;gap:24px;margin-top:24px">
    {chip('INGRESSO', 'N numeri')}
    {chip('USCITA', 'il più grande')}
  </div>
  {fai_cosi("sottolinea nella traccia i dati che ricevi e il risultato da restituire.", 36)}
</div>"""
    return page(inner, PW, PH, "paper")


def passo_mano(n, valore, testo, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:30px;padding:13px 0;{bordo}">
  <div style="flex:none;width:96px;height:76px;border-radius:22px;background:{SKY};color:{BLUE};display:flex;align-items:center;justify-content:center;font-family:'InterD';font-weight:900;font-size:44px">{valore}</div>
  <div style="font-weight:600;font-size:37px;color:{INK}">{testo}</div></div>"""


def s_mano():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(2, 'Passo 2')}
  <div class="display" style="font-size:96px;margin-top:44px">Risolvilo<br>prima {hl('a mano')}</div>
  <div class="body" style="margin-top:36px;font-size:38px;color:#344054">Con pochi numeri, come faresti senza computer: 4, 9, 2, 7.</div>
  <div class="card" style="margin-top:30px;padding:10px 44px">
    {passo_mano(1, '4', 'per ora il più grande è 4')}
    {passo_mano(2, '9', 'è più grande: ora è 9')}
    {passo_mano(3, '2', 'no, resta 9')}
    {passo_mano(4, '7', 'no, resta 9', True)}
  </div>
  {nota("Il controllo che ripeti per ogni numero diventerà il ciclo.", BLUE, 30)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_pseudo():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(3, 'Passo 3')}
  <div class="display" style="font-size:96px;margin-top:44px">Scrivi i passi in<br>{hl('pseudocodice')}</div>
  {pseudocodice(44, 36, 40)}
  {nota("Una azione per riga, niente sintassi. Nel linguaggio del tuo corso lo traduci dopo.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper")


def flusso_svg():
    # diagramma di flusso del massimo di N numeri, coordinate in px (920 x 800)
    B, I, Y, M = BLUE, INK, HL, MUTED
    f = "font-family:InterX,sans-serif"

    def testo(x, y, t, size=27, peso=700, col=I):
        return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:{peso};font-size:{size}px" fill="{col}">{t}</text>'

    def ovale(cx, cy, t, w=210, h=64):
        return f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{B}"/>' + testo(cx, cy, t, 28, 800, '#fff')

    def rett(cx, cy, t, w=330, h=70):
        return f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{B}" stroke-width="4"/>' + testo(cx, cy, t)

    def para(cx, cy, t, w=340, h=70, k=22):
        x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
        return f'<path d="M{x0 + k} {y0} H{x1 + k} L{x1 - k} {y1} H{x0 - k} Z" fill="{SKY}" stroke="{B}" stroke-width="4" stroke-linejoin="round"/>' + testo(cx, cy, t)

    def rombo(cx, cy, t, w=300, h=124):
        return f'<path d="M{cx} {cy - h / 2} L{cx + w / 2} {cy} L{cx} {cy + h / 2} L{cx - w / 2} {cy} Z" fill="{Y}" stroke="{I}" stroke-width="4" stroke-linejoin="round"/>' + testo(cx, cy, t, 27, 800)

    def linea(d, punta=True):
        m = ' marker-end="url(#pf)"' if punta else ''
        return f'<path d="{d}" fill="none" stroke="{I}" stroke-width="4" stroke-linejoin="round"{m}/>'

    def etich(x, y, t):
        return testo(x, y, t, 25, 800, B)

    cx, rx = 340, 735
    out = [f'<svg width="782" height="680" viewBox="0 0 920 800" xmlns="http://www.w3.org/2000/svg">',
           f'<defs><marker id="pf" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{I}"/></marker></defs>']
    # collegamenti (sotto i blocchi)
    out += [
        linea(f"M{cx} 64 V96"),                       # inizio -> leggi
        linea(f"M{cx} 166 V196"),                     # leggi -> max
        linea(f"M{cx} 266 V300"),                     # max -> rombo 1
        linea(f"M{cx} 424 V456"),                     # rombo 1 sì -> leggi x
        linea(f"M{cx} 526 V552"),                     # leggi x -> rombo 2
        linea(f"M{cx} 676 V708"),                     # rombo 2 sì -> max <- x
        linea(f"M{cx - 140} 743 H60 V362 H{cx - 156}"),   # ritorno al rombo 1
        linea(f"M{cx - 130} 614 H60", False),         # rombo 2 no -> ritorno
        linea(f"M{cx + 150} 362 H{rx} V456"),         # rombo 1 no -> scrivi max
        linea(f"M{rx} 526 V572"),                     # scrivi max -> fine
    ]
    out += [
        ovale(cx, 32, 'Inizio'),
        para(cx, 131, 'leggi il primo numero'),
        rett(cx, 231, 'max ← primo numero'),
        rombo(cx, 362, 'altri numeri?'),
        para(cx, 491, 'leggi il prossimo x'),
        rombo(cx, 614, 'x &gt; max?', 260, 124),
        rett(cx, 743, 'max ← x', 280),
        para(rx, 491, 'scrivi max', 260),
        ovale(rx, 604, 'Fine', 180),
        etich(cx + 30, 440, 'sì'), etich(cx + 30, 692, 'sì'),
        etich(cx + 190, 340, 'no'), etich(cx - 175, 592, 'no'),
        '</svg>']
    return "".join(out)


def s_flusso():
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Passo 3 · Oppure</span>
  <div class="display" style="font-size:80px;margin-top:30px">Gli stessi passi in<br>un {hl('diagramma di flusso')}</div>
  <div class="card" style="margin-top:40px;padding:34px 0 30px;display:flex;justify-content:center">{flusso_svg()}</div>
</div>"""
    return page(inner, PW, PH, "paper", "svg text{font-family:'InterX'}")


def caso(titolo, esito, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="padding:16px 0;{bordo}">
  <div style="font-weight:700;font-size:37px;color:{INK}">{titolo}</div>
  <div style="font-weight:600;font-size:31px;color:{MUTED};margin-top:4px">{esito}</div></div>"""


def s_limiti():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(4, 'Passo 4')}
  <div class="display" style="font-size:96px;margin-top:44px">Provalo con i<br>{hl('casi limite')}</div>
  <div class="body" style="margin-top:34px;font-size:38px;color:#344054">Rifai i passi a mano con dati scomodi.</div>
  <div class="card" style="margin-top:28px;padding:6px 44px">
    {caso('Un solo numero: 5', 'il risultato deve essere 5')}
    {caso('Tutti negativi: −5, −2, −8', 'il risultato deve essere −2', True)}
  </div>
  <div class="card" style="margin-top:28px;padding:38px 46px">
    <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:26px;letter-spacing:.14em;padding:12px 24px;border-radius:999px">OCCHIO</span>
    <div style="font-weight:700;font-size:37px;line-height:1.32;color:{INK};margin-top:20px">Se parti da max ← 0, con numeri tutti negativi esce 0: sbagliato. Per questo si parte dal primo numero.</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def c18():
    jobs = [("C18_algoritmo_1", cover()), ("C18_algoritmo_2", s_dati()), ("C18_algoritmo_3", s_mano()),
            ("C18_algoritmo_4", s_pseudo()), ("C18_algoritmo_5", s_flusso()), ("C18_algoritmo_6", s_limiti())]
    jobs.append(("C18_algoritmo_7", cta_blu(f'7/{TOT}', "Informatica per l'ingegneria", f"Ti blocchi<br>sulla {hl('traccia')}?",
                                            "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                            "Mandalo a chi deve dare Informatica")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
STORIES = {
    'G18_story_1': lambda: carta('Dal testo all\'algoritmo', f"Prima di tutto:<br>cosa entra,<br>cosa {hl('esce')}",
                                 scheda("nella traccia sottolinea i dati che ricevi e il risultato da restituire. Scrivili in due righe, prima del codice.", 56)
                                 + tessera(FRECCIA_DX, 90), size=112),
    'G18_story_2': lambda: carta('Esempio in pseudocodice', f"Il più grande<br>di N {hl('numeri')}",
                                 pseudocodice(56, 38, 48)
                                 + testo_muto("Una azione per riga, niente sintassi. Gli altri passi sono nel nuovo post."), size=116),
    'G18_story_3': lambda: blu("Informatica per l'ingegneria", f"Ti blocchi<br>sulla {hl('traccia')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c18()]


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
