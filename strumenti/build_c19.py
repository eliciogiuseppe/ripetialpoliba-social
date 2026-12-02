# Post e stories del 5/12/2026 (C19, G19): Analisi 1 · I limiti notevoli in una pagina.
# Formule ricontrollate due volte (calendario: «formule da ricontrollare due volte»).
# Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, testo_muto, nota

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7

# ------------------------------------------------ formule in HTML
MATH_CSS = f"""
@font-face{{font-family:'InterX';font-weight:600;font-style:italic;src:url('{FONT_DIR}/Inter-SemiBoldItalic.otf');}}
@font-face{{font-family:'InterX';font-weight:700;font-style:italic;src:url('{FONT_DIR}/Inter-BoldItalic.otf');}}
@font-face{{font-family:'InterX';font-weight:800;font-style:italic;src:url('{FONT_DIR}/Inter-ExtraBoldItalic.otf');}}
.m{{font-family:'InterX';font-weight:600;display:inline-flex;align-items:center;gap:.26em;white-space:nowrap;color:{INK};line-height:1}}
.m i{{font-style:italic}}
.lim{{position:relative;display:inline-block;font-weight:600}}
.lim .sub{{position:absolute;left:50%;top:104%;transform:translateX(-50%);font-size:.5em;font-weight:700;color:{MUTED};white-space:nowrap}}
.frac{{display:inline-flex;flex-direction:column;align-items:stretch;text-align:center;line-height:1.18}}
.frac .n{{padding:0 .14em .1em}}
.frac .d{{border-top:.065em solid currentColor;padding:.1em .14em 0}}
.m sup{{font-size:.6em;line-height:0;position:relative;top:-.55em;vertical-align:baseline}}
.par{{display:inline-block;font-weight:300;transform:scale(1,2.05)}}
.ris{{display:inline-block;background:{SKY};color:{BLUE};font-weight:800;border-radius:.3em;padding:.16em .4em}}
.ris.giallo{{background:{HL};color:{INK}}}
.no{{font-weight:700;color:{MUTED}}}
"""

X = '<i>x</i>'


def lim(sotto=f'{X} → 0'):
    return f'<span class="lim">lim<span class="sub">{sotto}</span></span>'


def frac(n, d):
    return f'<span class="frac"><span class="n">{n}</span><span class="d">{d}</span></span>'


def ris(t, giallo=False):
    return f'<span class="ris{" giallo" if giallo else ""}">{t}</span>'


def m(*parti, size=44):
    return f'<span class="m" style="font-size:{size}px">{"".join(parti)}</span>'


def uguale():
    return '<span>=</span>'


def formula(n, d, r, sotto=f'{X} → 0', size=44):
    return m(lim(sotto), frac(n, d), uguale(), ris(r), size=size)


def riga_f(contenuto, ultimo=False, pad=22):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f'<div style="padding:{pad}px 0 {pad + 10}px;{bordo}">{contenuto}</div>'


def tabella(formule, pad=22):
    righe = "".join(riga_f(f, i == len(formule) - 1, pad) for i, f in enumerate(formule))
    return f'<div class="card" style="margin-top:40px;padding:8px 48px">{righe}</div>'


def intestazione(pagina, pill, titolo_html, size=88):
    return f"""{top_bar(f'{pagina}/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">{pill}</span>
  <div class="display" style="font-size:{size}px;margin-top:34px">{titolo_html}</div>"""


# ------------------------------------------------ slide
def cover():
    deco = m(lim(), frac(f'sin {X}', X), size=150)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div class="deco" style="position:absolute;right:-30px;bottom:40px;transform:rotate(-8deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:124px;margin-top:40px">I limiti<br>{hl('notevoli')}</div>
  <div class="display" style="font-size:70px;margin-top:24px;color:{BLUE}">in una pagina</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:800px">Quelli che tornano in quasi ogni esercizio, con il trucco per usarli e 2 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS + f".deco .m,.deco .m .lim .sub{{color:{SKY}}}")


def s_trigo():
    f = [
        formula(f'sin {X}', X, '1'),
        formula(f'tan {X}', X, '1'),
        formula(f'1 − cos {X}', f'{X}<sup>2</sup>', '1/2'),
        formula(f'arcsin {X}', X, '1'),
        formula(f'arctan {X}', X, '1'),
    ]
    inner = intestazione(2, f'Con seno e coseno · {X} → 0', f"I {hl('trigonometrici')}") + f"""
  {tabella(f, 16)}
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


def s_espo():
    a, al = '<i>a</i>', '<i>k</i>'
    f = [
        formula(f'e<sup>{X}</sup> − 1', X, '1'),
        formula(f'ln(1 + {X})', X, '1'),
        formula(f'{a}<sup>{X}</sup> − 1', X, f'ln {a}'),
        formula(f'(1 + {X})<sup>{al}</sup> − 1', X, al),
    ]
    inner = intestazione(3, f'Con {X} → 0', f"Esponenziali<br>e {hl('logaritmi')}", 80) + f"""
  {tabella(f, 16)}
  {nota(f"Qui {a} &gt; 0 e {al} è un numero reale qualsiasi.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


def s_e():
    a = '<i>a</i>'
    inf = f'{X} → ±∞'
    par = lambda dentro: f'<span class="par">(</span>{dentro}<span class="par">)</span>'
    f = [
        m(lim(inf), par(f'1 + {frac("1", X)}'), f'<sup style="top:-1.3em;margin-left:-.18em">{X}</sup>', uguale(), ris('e'), size=54),
        m(lim(), f'<span>(1 + {X})<sup>1/{X}</sup></span>', uguale(), ris('e'), size=54),
        m(lim(inf), par(f'1 + {frac(a, X)}'), f'<sup style="top:-1.3em;margin-left:-.18em">{X}</sup>', uguale(), ris(f'e<sup>{a}</sup>'), size=54),
    ]
    inner = intestazione(4, 'Il numero e', f"Le forme<br>del tipo {hl('1<sup style=&quot;font-size:.55em;top:-.75em;position:relative;vertical-align:baseline&quot;>∞</sup>')}") + f"""
  {tabella(f, 34)}
  {nota("Base che tende a 1, esponente che va all'infinito: riscrivi la base per ritrovare una di queste forme.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


def s_trucco():
    tre = f'3{X}'
    riga1 = m(lim(), frac(f'sin {tre}', X), uguale(), lim(), '3 ·', frac(f'sin {tre}', tre), size=42)
    riga2 = m('<span style="visibility:hidden">lim</span>', uguale(), '3 · 1', uguale(), ris('3', True), size=42)
    inner = intestazione(5, 'Il trucco', f"Non solo con {hl('x')}", 96) + f"""
  <div class="body" style="margin-top:28px;font-size:36px;color:#344054">Se al posto di {X} c'è qualcosa che tende a 0, il limite notevole vale lo stesso.</div>
  <div class="card" style="margin-top:30px;padding:30px 48px 44px">
    <div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{MUTED}">ESEMPIO</div>
    <div style="margin-top:22px">{riga1}</div>
    <div style="margin-top:34px">{riga2}</div>
  </div>
  {fai_cosi("moltiplica e dividi per quello che c'è dentro il seno, così ritrovi la forma del limite notevole.", 30)}
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


def errore(n, titolo, formula_html, spiega):
    return f"""<div class="card" style="margin-top:26px;padding:30px 46px 34px">
  <div style="display:flex;align-items:center;gap:20px">
    <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">ERRORE {n}</span>
    <span style="font-weight:800;font-size:34px;color:{INK}">{titolo}</span>
  </div>
  <div style="margin-top:26px">{formula_html}</div>
  <div style="font-weight:600;font-size:31px;line-height:1.38;color:#344054;margin-top:28px">{spiega}</div>
</div>"""


def s_errori():
    e1 = m(lim(f'{X} → +∞'), frac(f'sin {X}', X), uguale(), ris('0'), '<span class="no" style="margin-left:.2em">e non 1</span>', size=42)
    e2 = m(lim(), frac(f'1 − cos {X}', X), uguale(), ris('0'), '<span class="no" style="margin-left:.2em">e non 1/2</span>', size=42)
    inner = intestazione(6, 'Occhio', f"2 errori che<br>costano {hl('punti')}", 84) + f"""
  {errore(1, 'Se x va all\'infinito', e1, f"Valgono solo se l'argomento tende a 0. Qui sin {X} resta tra −1 e 1 e {X} cresce: il rapporto va a 0.")}
  {errore(2, 'La potenza conta', e2, f"Il limite notevole ha {X}<sup style='font-size:.6em'>2</sup> al denominatore. Con {X} il risultato è 0.")}
</div>"""
    return page(inner, PW, PH, "paper", MATH_CSS)


def c19():
    jobs = [("C19_limiti_1", cover()), ("C19_limiti_2", s_trigo()), ("C19_limiti_3", s_espo()),
            ("C19_limiti_4", s_e()), ("C19_limiti_5", s_trucco()), ("C19_limiti_6", s_errori())]
    jobs.append(("C19_limiti_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"I limiti<br>non {hl('tornano')}?",
                                         "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                         "Mandalo a chi deve dare Analisi 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def box_formula(html, top=56):
    return f'<div class="card" style="margin-top:{top}px;padding:56px 40px 70px;display:flex;justify-content:center">{html}</div>'


def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', MATH_CSS + '</style>', 1)


STORIES = {
    'G19_story_1': lambda: story('Limiti notevoli', f"Quello che<br>torna {hl('sempre')}",
                                 box_formula(formula(f'sin {X}', X, '1', size=80))
                                 + testo_muto(f"Vale anche con sin(3{X})/(3{X}) o sin({X}²)/{X}²: basta che l'argomento tenda a 0. Gli altri sono nel nuovo post."), 116),
    'G19_story_2': lambda: story('Errore tipico', f"Se x va<br>all'{hl('infinito')}",
                                 box_formula(m(lim(f'{X} → +∞'), frac(f'sin {X}', X), uguale(), ris('0'), size=76))
                                 + scheda(f"prima di usare un limite notevole controlla che l'argomento tenda a 0. Qui sin {X} resta tra −1 e 1 e {X} cresce: il rapporto va a 0.", 44), 116),
    'G19_story_3': lambda: blu('Analisi 1', f"I limiti<br>non {hl('tornano')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=128),
}


def posts():
    return [(n, h, PW, PH) for n, h in c19()]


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
