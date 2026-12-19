# Post e stories del 22/12/2026 (C34, G34): Analisi 1 · Gli sviluppi di Taylor da sapere, in una pagina.
# Formato «formule in una pagina» come C19. Sviluppi di Mac Laurin (x → 0) con resto di Peano.
# Formule ricontrollate due volte:
#   e^x = 1 + x + x²/2 + x³/6 + o(x³)          ln(1 + x) = x − x²/2 + x³/3 + o(x³)
#   sin x = x − x³/6 + o(x³)                   cos x = 1 − x²/2 + x⁴/24 + o(x⁴)
#   tan x = x + x³/3 + o(x³)                   arctan x = x − x³/3 + o(x³)
#   (1 + x)^α = 1 + αx + α(α − 1)/2 · x² + o(x²)   √(1 + x) = 1 + x/2 − x²/8 + o(x²)   1/(1 − x) = 1 + x + x² + o(x²)
# Esempio del post: lim (e^x − 1 − x)/x² = 1/2. Esempio della story: lim (x − ln(1 + x))/x² = 1/2.
# Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c19 import MATH_CSS, frac, ris, uguale, X, lim, errore
from build_c19 import m as m0
from build_c21 import badge

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
CSS = MATH_CSS + f"""
.rad{{display:inline-flex;align-items:flex-start;white-space:nowrap}}
.rad .s{{font-weight:400;font-size:1.08em;line-height:1;margin-right:-.02em}}
.rad .in{{border-top:.06em solid currentColor;padding:.1em .08em 0 .06em;margin-top:.1em;line-height:1}}
.lato{{display:inline-block}}
"""

AL = '<i>α</i>'


def m(*parti, size=44):
    """Come m di C19, ma ogni pezzo di testo resta unito: niente spazi del flex tra x e il suo esponente."""
    unite = [t if t.startswith('<span class=') else f'<span>{t}</span>' for t in parti]
    return m0(*unite, size=size)


def p(n):
    return f'<sup>{n}</sup>'


def x(n=None):
    return X if n is None else f'{X}{p(n)}'


def o(n):
    return f'<span style="color:{MUTED}">+ o({x(n)})</span>'


def rad(t):
    return f'<span class="rad"><span class="s">√</span><span class="in">{t}</span></span>'


def no(t):
    return f'<span class="no" style="margin-left:.2em">{t}</span>'


def sv(sinistra, *destra, size=40, w=4):
    """Uno sviluppo: lato sinistro in blu (largo w em, per allineare gli =), poi = e i termini."""
    return m(f'<span class="lato" style="color:{BLUE};min-width:{w}em">{sinistra}</span>', uguale(), *destra, size=size)


def tabella(formule, pad=20, top=36):
    righe = ""
    for i, f in enumerate(formule):
        bordo = "" if i == len(formule) - 1 else "border-bottom:2px solid #EEF2F6;"
        righe += f'<div style="padding:{pad}px 0 {pad + 6}px;{bordo}">{f}</div>'
    return f'<div class="card" style="margin-top:{top}px;padding:8px 44px">{righe}</div>'


def intestazione(pagina, pill, titolo_html, size=88):
    return f"""{top_bar(f'{pagina}/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">{pill}</span>
  <div class="display" style="font-size:{size}px;margin-top:34px">{titolo_html}</div>"""


# ------------------------------------------------ gli sviluppi
E_X = sv(f'e{p(X)}', f'1 + {X} +', frac(x(2), '2'), '<span>+</span>', frac(x(3), '6'), o(3), w=4.4)
LN = sv(f'ln(1 + {X})', f'{X} −', frac(x(2), '2'), '<span>+</span>', frac(x(3), '3'), o(3), w=4.4)
SIN = sv(f'sin {X}', f'{X} −', frac(x(3), '6'), o(3), w=3.0)
COS = sv(f'cos {X}', '1 −', frac(x(2), '2'), '<span>+</span>', frac(x(4), '24'), o(4), w=3.0)
TAN = sv(f'tan {X}', f'{X} +', frac(x(3), '3'), o(3), w=3.0)
ARCTAN = sv(f'arctan {X}', f'{X} −', frac(x(3), '3'), o(3), w=4.5)
POT = sv(f'(1 + {X}){p(AL)}', f'1 + {AL}{X} +', frac(f'{AL}({AL} − 1)', '2'), x(2), o(2), w=4.5)
RAD = sv(rad(f'1 + {X}'), '1 +', frac(X, '2'), '<span>−</span>', frac(x(2), '8'), o(2), w=4.5)
GEO = sv(frac('1', f'1 − {X}'), f'1 + {X} + {x(2)}', o(2), w=4.5)


# ------------------------------------------------ slide
def cover():
    deco = m(f'e{p(X)}', '<span>≈</span>', f'1 + {X}', size=150)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div class="deco" style="position:absolute;right:-20px;bottom:70px;transform:rotate(-8deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:116px;margin-top:40px">Gli sviluppi<br>di {hl('Taylor')}</div>
  <div class="display" style="font-size:70px;margin-top:24px;color:{BLUE}">in una pagina</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">Quelli da sapere a memoria per i limiti, un esempio passo per passo e 2 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS + f".deco .m{{color:{SKY}}}")


def s_espo():
    inner = intestazione(2, f'Per {X} → 0', f"Esponenziale<br>e {hl('logaritmo')}", 84) + f"""
  {tabella([E_X, LN], 34, 40)}
  {nota(f"Sono sviluppi di Mac Laurin: Taylor centrato in 0. Valgono per {X} → 0.", MUTED, 34)}
  {nota(f"Nel logaritmo i segni si alternano e al denominatore c'è l'esponente, senza fattoriale.", BLUE, 18)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_trigo():
    inner = intestazione(3, f'Per {X} → 0', f"Seno, coseno<br>e {hl('tangente')}", 84) + f"""
  {tabella([SIN, COS, TAN], 24, 36)}
  {nota(f"Il seno ha solo potenze dispari, il coseno solo potenze pari. I denominatori sono i fattoriali: 3! = 6, 4! = 24.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_potenze():
    inner = intestazione(4, f'Per {X} → 0', f"Potenze e<br>{hl('arcotangente')}", 84) + f"""
  {tabella([POT, RAD, GEO, ARCTAN], 16, 34)}
  {nota(f"{AL} è un numero reale qualsiasi: con {AL} = ½ trovi la radice.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def passo_f(n, testo, formula_html, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;gap:26px;padding:20px 0 24px;{bordo}">
  {badge(n, 60, 32)}
  <div style="flex:1"><div style="font-weight:700;font-size:30px;line-height:1.32;color:#344054">{testo}</div>
  <div style="margin-top:16px">{formula_html}</div></div>
</div>"""


def s_esempio():
    traccia = m(lim(), frac(f'e{p(X)} − 1 − {X}', x(2)), size=44)
    p1 = m(f'e{p(X)}', uguale(), f'1 + {X} +', frac(x(2), '2'), o(2), size=36)
    p2 = m(f'e{p(X)} − 1 − {X}', uguale(), frac(x(2), '2'), o(2), size=36)
    p3 = m(lim(), frac(f'{x(2)}/2 + o({x(2)})', x(2)), uguale(), ris('½'), size=36)
    inner = intestazione(5, 'Esempio', f"Un limite, passo<br>per {hl('passo')}", 80) + f"""
  <div class="card" style="margin-top:30px;padding:24px 44px 30px;display:flex;align-items:center;justify-content:space-between">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">CALCOLA</div>{traccia}
  </div>
  <div class="card" style="margin-top:22px;padding:4px 40px">
    {passo_f(1, f"Al denominatore c'è {x(2)}: sviluppa fino a {x(2)}.", p1)}
    {passo_f(2, f"Sostituisci: 1 e {X} si cancellano.", p2)}
    {passo_f(3, f"Dividi per {x(2)}: o({x(2)})/{x(2)} tende a 0.", p3, True)}
  </div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    e1 = m(f'e{p(X)} − 1 − {X}', uguale(), f'o({X})', no('non basta'), size=40)
    e2 = m(f'sin {X}', '<span>≈</span>', X, no(f'solo se {X} → 0'), size=40)
    inner = intestazione(6, 'Occhio', f"2 errori che<br>costano {hl('punti')}", 84) + f"""
  {errore(1, 'Fermarsi troppo presto', e1, f"Con e{p(X)} = 1 + {X} + o({X}) al numeratore resta solo o({X}): diviso {x(2)} non dice niente. Se tutto si cancella, aggiungi un termine.")}
  {errore(2, 'Se x non va a 0', e2, f"Questi sviluppi valgono per {X} → 0. Se {X} → 3 poni <span style='white-space:nowrap'><i>t</i> = {X} − 3</span>, se {X} → ∞ poni <span style='white-space:nowrap'><i>t</i> = 1/{X}</span>: così <i>t</i> → 0.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c34():
    jobs = [("C34_taylor_1", cover()), ("C34_taylor_2", s_espo()), ("C34_taylor_3", s_trigo()),
            ("C34_taylor_4", s_potenze()), ("C34_taylor_5", s_esempio()), ("C34_taylor_6", s_errori())]
    jobs.append(("C34_taylor_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"I limiti<br>non {hl('tornano')}?",
                                         "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                         "Mandalo a chi deve dare Analisi 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def box_sviluppi():
    f = [sv(f'e{p(X)}', f'1 + {X} +', frac(x(2), '2'), o(2), size=52, w=3.1),
         sv(f'sin {X}', f'{X} −', frac(x(3), '6'), o(3), size=52, w=3.1),
         sv(f'cos {X}', '1 −', frac(x(2), '2'), o(3), size=52, w=3.1)]
    return tabella(f, 30, 56)


def box_story_esempio():
    traccia = m(lim(), frac(f'{X} − ln(1 + {X})', x(2)), uguale(), ris('½'), size=56)
    passaggio = m(f'ln(1 + {X})', uguale(), f'{X} −', frac(x(2), '2'), o(2), size=44)
    return f"""<div class="card" style="margin-top:50px;padding:40px 48px 44px">
  <div style="display:flex;justify-content:center">{traccia}</div>
  <div style="margin-top:34px;padding-top:30px;border-top:2px solid #EEF2F6;display:flex;justify-content:center">{passaggio}</div>
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G34_story_1': lambda: story('Dal nuovo post', f"I 3 sviluppi<br>da sapere<br>{hl('subito')}",
                                 box_sviluppi()
                                 + testo_muto(f"Per {X} → 0. Logaritmo, tangente, arcotangente e potenze sono nel nuovo post.", 44), 112),
    'G34_story_2': lambda: story('Consiglio pratico', f"Fino a che<br>{hl('ordine')}?",
                                 box_story_esempio()
                                 + scheda(f"guarda il denominatore. Qui è {x(2)}: sviluppa il logaritmo fino a {x(2)} e al numeratore resta {x(2)}/2. Se tutto si cancella, aggiungi un termine.", 36), 116),
    'G34_story_3': lambda: blu('Analisi 1', f"Bloccato<br>sui {hl('limiti')}?",
                               "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c34()]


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
