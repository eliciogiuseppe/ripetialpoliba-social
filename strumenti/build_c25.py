# Post e stories dell'11/12/2026 (C25, G25): Analisi 1 · Integrali, per parti o per sostituzione?
# Formule ricontrollate due volte (derivando ogni risultato).
# Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, testo_muto, nota
from build_c19 import MATH_CSS, frac, ris, m, uguale, X
from build_c21 import badge, passo, regola, freccia, esito

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
CSS = MATH_CSS + f"""
.int{{font-family:'InterX';font-weight:400;font-size:1.5em;line-height:.8;position:relative;top:.04em;margin-right:-.08em}}
.dx{{font-weight:600}}
.gr{{color:{MUTED};font-weight:700}}
.box{{background:{SKY};border-radius:22px;padding:18px 26px}}
"""

I = '<span class="int">∫</span>'
T = '<i>t</i>'
C = '<i>c</i>'


def dx(v=X):
    return f'<span class="dx">d{v}</span>'


def sp(t):
    return f'<span>{t}</span>'


def esempio_box(righe, top=28, pad="30px 46px 38px", etichetta="ESEMPIO"):
    corpo = "".join(f'<div style="margin-top:{30 if i else 22}px">{r}</div>' for i, r in enumerate(righe))
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">{etichetta}</div>
    {corpo}
  </div>"""


def nascosto(t='='):
    return f'<span style="visibility:hidden">{t}</span>'


# ------------------------------------------------ slide
def cover():
    deco = f'<div style="font-family:InterX;font-weight:300;font-size:620px;line-height:1.3;color:{SKY}">∫</div>'
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:70px;top:430px;transform:rotate(8deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:112px;margin-top:40px">Integrali:<br>per {hl('parti')}</div>
  <div class="display" style="font-size:72px;margin-top:24px;color:{BLUE}">o per sostituzione?</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:760px">Come riconoscere il metodo giusto, un esempio per ciascuno e 2&nbsp;errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_domande():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Prima di scegliere</span>
  <div class="display" style="font-size:88px;margin-top:32px">3 domande,<br>in {hl('ordine')}</div>
  <div class="card" style="margin-top:36px;padding:4px 44px">
    {passo(1, 'È immediato?', "Confrontalo con la tabella degli integrali fondamentali. A volte basta spezzare la somma o portare fuori una costante.")}
    {passo(2, "C'è una funzione e la sua derivata?", "Una funzione dentro un'altra e, fuori, la sua derivata, anche a meno di una costante: <b style='color:" + BLUE + "'>sostituzione</b>.")}
    {passo(3, 'È un prodotto di funzioni diverse?', "Un polinomio per un esponenziale, un seno o un coseno, oppure un logaritmo: <b style='color:" + BLUE + "'>per parti</b>.", True)}
  </div>
  {nota("Alla fine deriva il risultato: se ritrovi la funzione di partenza, è giusto.", BLUE, 30)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_sostituzione():
    g = f'<i>g</i>({X})'
    regola_html = m(I, sp(f'<i>f</i>({g})'), '·', sp(f"<i>g</i>′({X})"), dx(), uguale(), I, sp(f'<i>f</i>({T})'), dx(T), size=40)
    con = f'<div style="font-weight:600;font-size:30px;color:{MUTED};margin-top:20px">con {T} = <i>g</i>({X}) e d{T} = <i>g</i>′({X}) d{X}</div>'
    r1 = m(I, sp(f'2{X} cos({X}<sup>2</sup>)'), dx(), size=40)
    r2 = m(sp(f'{T} = {X}<sup>2</sup>'), '<span class="gr" style="margin:0 .3em">·</span>', sp(f'd{T} = 2{X} d{X}'), size=34)
    r3 = m(uguale(), I, sp(f'cos {T}'), dx(T), uguale(), sp(f'sin {T} + {C}'), size=40)
    r4 = m(uguale(), ris(f'sin({X}<sup>2</sup>) + {C}'), size=40)
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo 1</span>
  <div class="display" style="font-size:88px;margin-top:32px">Per {hl('sostituzione')}</div>
  <div class="card" style="margin-top:34px;padding:4px 46px">
    {regola('LA REGOLA', regola_html + con, ultimo=True, pad=24)}
  </div>
  {esempio_box([r1, r2, r3, r4])}
  {nota(f"Qui 2{X} è proprio la derivata di {X}<sup style='font-size:.6em'>2</sup>: per questo la sostituzione funziona.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_parti():
    regola_html = m(I, sp(f'<i>f</i>({X})'), sp(f"<i>g</i>′({X})"), dx(), uguale(), sp(f'<i>f</i>({X})'), sp(f'<i>g</i>({X})'), '−', I, sp(f"<i>f</i>′({X})"), sp(f'<i>g</i>({X})'), dx(), size=36)
    r1 = m(I, sp(f'{X} e<sup>{X}</sup>'), dx(), size=40)
    r2 = m(sp(f'<i>f</i> = {X}'), '<span class="gr" style="margin:0 .3em">·</span>', sp(f"<i>g</i>′ = e<sup>{X}</sup>"), freccia(), sp(f"<i>f</i>′ = 1"), '<span class="gr" style="margin:0 .3em">·</span>', sp(f'<i>g</i> = e<sup>{X}</sup>'), size=32)
    r3 = m(uguale(), sp(f'{X} e<sup>{X}</sup>'), '−', I, sp(f'e<sup>{X}</sup>'), dx(), size=40)
    r4 = m(uguale(), ris(f'({X} − 1) e<sup>{X}</sup> + {C}'), size=40)
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo 2</span>
  <div class="display" style="font-size:88px;margin-top:32px">Per {hl('parti')}</div>
  <div class="card" style="margin-top:34px;padding:4px 40px">
    {regola('LA REGOLA', regola_html, sotto=f"<i>f</i> è quella che derivi, <i>g</i>′ quella che integri.", ultimo=True, pad=24)}
  </div>
  {esempio_box([r1, r2, r3, r4])}
  {nota(f"Derivando, la {X} diventa 1: il nuovo integrale è più facile del primo.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_chi():
    def riga_scelta(caso, scelta, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="padding:24px 0 28px;{bordo}">
  <div style="font-weight:700;font-size:33px;color:{INK}">{caso}</div>
  <div style="margin-top:14px;display:flex;align-items:center;gap:16px;font-weight:700;font-size:30px;color:{BLUE}">{freccia()}<span>{scelta}</span></div>
</div>"""
    r1 = m(I, sp(f'ln {X}'), dx(), uguale(), I, sp(f'1 · ln {X}'), dx(), size=36)
    r2 = m(sp(f'<i>f</i> = ln {X}'), '<span class="gr" style="margin:0 .3em">·</span>', sp(f"<i>g</i>′ = 1"), freccia(), sp(f"<i>f</i>′ = {frac('1', X)}".replace('<span class="frac">', '<span class="frac" style="font-size:.8em;vertical-align:middle">')), '<span class="gr" style="margin:0 .3em">·</span>', sp(f'<i>g</i> = {X}'), size=32)
    r3 = m(uguale(), sp(f'{X} ln {X}'), '−', I, sp('1'), dx(), uguale(), ris(f'{X} ln {X} − {X} + {C}'), size=36)
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Per parti</span>
  <div class="display" style="font-size:88px;margin-top:32px">Chi {hl('derivare')}?</div>
  <div class="card" style="margin-top:32px;padding:4px 46px">
    {riga_scelta(f"Polinomio per e<sup style='font-size:.6em'>{X}</sup>, sin {X} o cos {X}", "deriva il polinomio: a ogni passo scende di grado")}
    {riga_scelta(f"Polinomio per ln {X} o arctan {X}", "deriva il logaritmo o l'arcotangente", True)}
  </div>
  {esempio_box([r1, r2, r3], top=26, pad="26px 46px 34px", etichetta=f"ANCHE ln {X} DA SOLO")}
  {nota(f"Con e<sup style='font-size:.6em'>{X}</sup> sin {X} o e<sup style='font-size:.6em'>{X}</sup> cos {X} applica la regola due volte: ritrovi l'integrale di partenza e lo ricavi come un'incognita.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def errore(n, titolo, formula_html, spiega):
    return f"""<div class="card" style="margin-top:26px;padding:30px 46px 34px">
  <div style="display:flex;align-items:center;gap:20px">
    <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">ERRORE {n}</span>
    <span style="font-weight:800;font-size:34px;color:{INK}">{titolo}</span>
  </div>
  <div style="margin-top:26px">{formula_html}</div>
  <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:26px">{spiega}</div>
</div>"""


def s_errori():
    e1 = m(I, sp(f'{X} cos({X}<sup>2</sup>)'), dx(), uguale(), ris(f'½ sin({X}<sup>2</sup>) + {C}'), size=38)
    e2 = m(I, sp(f'{X} e<sup>{X}</sup>'), dx(), uguale(), sp(f'½ {X}<sup>2</sup> e<sup>{X}</sup>'), '−', I, sp(f'½ {X}<sup>2</sup> e<sup>{X}</sup>'), dx(), size=38)
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:32px">2 errori che<br>costano {hl('punti')}</div>
  {errore(1, 'La costante che manca', e1, f"E non sin({X}<sup style='font-size:.6em'>2</sup>) + {C}. Con {T} = {X}<sup style='font-size:.6em'>2</sup> hai d{T} = 2{X} d{X}, quindi <span style='white-space:nowrap'>{X} d{X} = d{T}/2</span>.")}
  {errore(2, 'I ruoli scambiati', e2, f"Con <i>f</i> = e<sup style='font-size:.6em'>{X}</sup> la potenza sale e il nuovo integrale è più difficile. Scambia: deriva {X}.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c25():
    jobs = [("C25_integrali_1", cover()), ("C25_integrali_2", s_domande()), ("C25_integrali_3", s_sostituzione()),
            ("C25_integrali_4", s_parti()), ("C25_integrali_5", s_chi()), ("C25_integrali_6", s_errori())]
    jobs.append(("C25_integrali_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"Gli integrali<br>non {hl('tornano')}?",
                                            "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                            "Mandalo a chi deve dare Analisi 1").replace('font-size:118px', 'font-size:110px')))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def box_formula(html, top=56):
    return f'<div class="card" style="margin-top:{top}px;padding:56px 40px 70px;display:flex;justify-content:center">{html}</div>'


def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


DOMANDE = [('È immediato?', 'la tabella'),
           ("Una funzione e la sua derivata?", 'sostituzione'),
           ('Un prodotto di funzioni diverse?', 'per parti')]


def lista_domande():
    righe = "".join(f"""<div style="display:flex;align-items:flex-start;gap:28px;margin-top:34px">
  {badge(i, 76, 40)}<div><div style="font-weight:700;font-size:42px;line-height:1.25;color:{INK}">{d}</div>
  <div style="margin-top:10px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:38px;color:{BLUE}">{freccia()}<span>{r}</span></div></div></div>""" for i, (d, r) in enumerate(DOMANDE, 1))
    return f'<div style="margin-top:20px">{righe}</div>'


STORIES = {
    'G25_story_1': lambda: story('Integrali', f"Come riconoscere<br>il {hl('metodo')}",
                                 lista_domande()
                                 + testo_muto("Le formule e un esempio per metodo sono nel nuovo post.", 56), 100),
    'G25_story_2': lambda: story('Errore tipico', f"La costante<br>che {hl('manca')}",
                                 box_formula(m(I, sp(f'{X} cos({X}<sup>2</sup>)'), dx(), uguale(), ris(f'½ sin({X}<sup>2</sup>) + {C}'), size=56))
                                 + scheda(f"con {T} = {X}² hai d{T} = 2{X} d{X}, quindi {X} d{X} = d{T}/2. Poi deriva il risultato: devi ritrovare {X} cos({X}²).", 44), 116),
    'G25_story_3': lambda: blu('Analisi 1', f"Gli integrali<br>non {hl('tornano')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c25()]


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
