# Post e stories del 7/12/2026 (C21, G21): Analisi 1 · Lo studio di funzione, la scaletta completa.
# Formule ricontrollate due volte. Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, testo_muto, nota
from build_c19 import MATH_CSS, lim, frac, ris, m, uguale, X

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
CSS = MATH_CSS + ".m sub{font-size:.6em;line-height:0;position:relative;top:.3em;vertical-align:baseline}"

FX = f'<span><i>f</i>({X})</span>'
F1 = f"<span><i>f</i>′({X})</span>"
F2 = f"<span><i>f</i>″({X})</span>"


def testa(i, pill):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def badge(n, d=76, size=40):
    return f'<div style="flex:none;width:{d}px;height:{d}px;border-radius:22px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-family:\'InterD\';font-weight:900;font-size:{size}px">{n}</div>'


def passo(n, titolo, testo, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;gap:30px;padding:26px 0;{bordo}">
  {badge(n)}
  <div><div style="font-weight:800;font-size:38px;color:{INK}">{titolo}</div>
  <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:8px">{testo}</div></div>
</div>"""


def regola(etichetta, html, sotto=None, ultimo=False, pad=22):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    s = f'<div style="font-weight:600;font-size:28px;color:{MUTED};margin-top:16px">{sotto}</div>' if sotto else ""
    return f"""<div style="padding:{pad}px 0 {pad + 6}px;{bordo}">
  <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{BLUE}">{etichetta}</div>
  <div style="margin-top:18px">{html}</div>{s}
</div>"""


def freccia():
    return f'<span style="color:{MUTED};font-weight:700">→</span>'


def esito(t):
    return f'<span style="font-weight:700;font-style:normal">{t}</span>'


# ------------------------------------------------ disegni
def grafico_deco():
    # una funzione razionale stilizzata: asintoto verticale, orizzontale, un minimo
    return f'''<svg width="560" height="460" viewBox="0 0 140 115" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M8 95 H132 M20 108 V6" stroke="{SKY}" stroke-width="2.4"/>
<path d="M62 6 V108" stroke="{SKY}" stroke-width="2" stroke-dasharray="4 4"/>
<path d="M8 40 H132" stroke="{SKY}" stroke-width="2" stroke-dasharray="4 4"/>
<path d="M10 44 C30 46 46 54 54 80 C57 92 58 100 59 108" stroke="{SKY}" stroke-width="3.4"/>
<path d="M65 8 C68 40 74 70 88 72 C104 74 118 50 132 43" stroke="{SKY}" stroke-width="3.4"/>
</svg>'''


def schema_segno():
    # schema del segno di f'(x): + − +  → max e min
    B, I, M = BLUE, INK, MUTED
    f = "font-family:InterX,sans-serif"

    def t(x, y, s, size=34, peso=800, col=I, stile="normal"):
        return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:{peso};font-size:{size}px;font-style:{stile}" fill="{col}">{s}</text>'

    def freccia_su(x1, y1, x2, y2):
        return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{B}" stroke-width="5" marker-end="url(#ps)"/>'

    out = ['<svg width="820" height="300" viewBox="0 0 820 300" xmlns="http://www.w3.org/2000/svg">',
           f'<defs><marker id="ps" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{B}"/></marker></defs>']
    # etichette di riga
    out += [t(70, 40, 'x', 34, 700, M, 'italic'), t(70, 140, "f′(x)", 32, 700, I, 'italic'), t(70, 245, 'f(x)', 32, 700, I, 'italic')]
    # linee
    out += [
            f'<path d="M150 90 H800 M150 195 H800" stroke="#EEF2F6" stroke-width="3"/>',
            f'<path d="M370 68 V290 M590 68 V290" stroke="{M}" stroke-width="3" stroke-dasharray="7 7"/>']
    out += [t(370, 40, 'x₁', 32, 800, I, 'italic'), t(590, 40, 'x₂', 32, 800, I, 'italic')]
    # segni
    out += [t(260, 140, '+', 60, 900, B), t(480, 140, '−', 60, 900, B), t(700, 140, '+', 60, 900, B)]
    out += [f'<rect x="350" y="118" width="40" height="44" fill="#fff"/>', f'<rect x="570" y="118" width="40" height="44" fill="#fff"/>',
            t(370, 140, '0', 32, 800, M), t(590, 140, '0', 32, 800, M)]
    # andamento
    out += [freccia_su(215, 270, 305, 220), freccia_su(435, 220, 525, 270), freccia_su(655, 270, 745, 220)]
    out += [f'<rect x="322" y="222" width="96" height="44" rx="22" fill="{HL}"/>', t(370, 245, 'max', 26, 800, I),
            f'<rect x="542" y="222" width="96" height="44" rx="22" fill="{HL}"/>', t(590, 245, 'min', 26, 800, I)]
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------ slide
def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-10px;bottom:40px;transform:rotate(-6deg)">{grafico_deco()}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:124px;margin-top:40px">Lo studio<br>di {hl('funzione')}</div>
  <div class="display" style="font-size:70px;margin-top:24px;color:{BLUE}">la scaletta completa</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">I passi in ordine, dal dominio al grafico. E&nbsp;2&nbsp;errori che costano punti.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_prima():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Passi 1 · 2 · 3</span>
  <div class="display" style="font-size:92px;margin-top:32px">Prima di<br>{hl('derivare')}</div>
  <div class="card" style="margin-top:36px;padding:4px 44px">
    {passo(1, 'Il dominio', "Dove la funzione esiste: denominatori diversi da&nbsp;0, argomenti dei logaritmi &gt; 0, radici pari con il radicando ≥ 0.")}
    {passo(2, 'Le simmetrie', f"Pari se <i>f</i>(−{X}) = <i>f</i>({X}), dispari se <i>f</i>(−{X}) = −<i>f</i>({X}). In quei casi basta studiarla per {X} ≥ 0.")}
    {passo(3, 'Intersezioni e segno', f"Con l'asse <i>y</i> metti {X} = 0, con l'asse {X} risolvi <span style='white-space:nowrap'><i>f</i>({X}) = 0</span>. Poi trova dove <i>f</i>({X}) &gt; 0.", True)}
  </div>
  {nota("Sul foglio cancella le zone dove il grafico non può stare: ti guidano fino alla fine.", BLUE, 30)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_asintoti():
    inf = f'{X} → ±∞'
    vert = m(lim(f'{X} → {X}<sub>0</sub>'), FX, uguale(), ris('±∞'), freccia(), esito(f'{X} = {X}<sub>0</sub>'), size=40)
    oriz = m(lim(inf), FX, uguale(), ris('ℓ'), freccia(), esito('<i>y</i> = ℓ'), size=40)
    obl1 = m('<i>m</i>', uguale(), lim(inf), frac(FX, X), size=40)
    obl2 = m('<i>q</i>', uguale(), lim(inf), f'<span>[ <i>f</i>({X}) − <i>m</i>{X} ]</span>', size=40)
    obliquo = f'<div style="display:flex;flex-direction:column;gap:46px">{obl1}{obl2}</div>'
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  {testa(4, 'Passo 4')}
  <div class="display" style="font-size:88px;margin-top:36px">Limiti e {hl('asintoti')}</div>
  <div class="card" style="margin-top:34px;padding:4px 46px">
    {regola('VERTICALE', vert, pad=20)}
    {regola('ORIZZONTALE', oriz, pad=20)}
    {regola('OBLIQUO · <i style="text-transform:none">y</i> = <i style="text-transform:none">mx</i> + <i style="text-transform:none">q</i>', obliquo, ultimo=True, pad=20)}
  </div>
  {nota(f"Calcola i limiti agli estremi del dominio. L'obliquo si cerca solo se il limite all'infinito è ±∞, e serve <i>m</i> finito e diverso da 0, <i>q</i>&nbsp;finito.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_derivata1():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  {testa(5, 'Passo 5')}
  <div class="display" style="font-size:88px;margin-top:36px">La derivata {hl('prima')}</div>
  <div class="body" style="margin-top:26px;font-size:34px;color:#344054">Dove {F1} &gt; 0 la funzione cresce, dove {F1} &lt; 0 decresce. Fai lo schema del segno:</div>
  <div class="card" style="margin-top:28px;padding:30px 0 26px;display:flex;justify-content:center">{schema_segno()}</div>
  <div class="card" style="margin-top:26px;padding:32px 46px 36px">
    <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">OCCHIO</span>
    <div style="font-weight:700;font-size:34px;line-height:1.32;color:{INK};margin-top:18px">Guarda anche i punti dove <i>f</i> non è derivabile: lì possono esserci massimi o minimi.</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_derivata2():
    r1 = m(F2, '&gt; 0', freccia(), esito('concavità verso l’alto'), size=40)
    r2 = m(F2, '&lt; 0', freccia(), esito('concavità verso il basso'), size=40)
    r3 = m(F2, 'cambia segno', freccia(), esito('flesso'), size=40)
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Passi 6 · 7</span>
  <div class="display" style="font-size:88px;margin-top:32px">Concavità<br>e {hl('grafico')}</div>
  <div class="card" style="margin-top:34px;padding:4px 46px">
    {regola('06 · DERIVATA SECONDA', f'<div style="display:flex;flex-direction:column;gap:26px">{r1}{r2}{r3}</div>', ultimo=True, pad=24)}
  </div>
  <div class="card" style="margin-top:26px;padding:30px 46px 34px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{BLUE}">07 · IL GRAFICO</div>
    <div style="font-weight:700;font-size:35px;line-height:1.34;color:{INK};margin-top:16px">Metti insieme dominio, segno, asintoti, massimi, minimi e flessi. Se qualcosa non torna, ricontrolla i conti.</div>
  </div>
  {nota("Leggi bene la traccia: a volte dice se la derivata seconda è richiesta.", MUTED, 26)}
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
    e1 = m(lim(), frac(f'sin {X}', X), uguale(), ris('1'), size=42)
    e2 = m(f'<span><i>f</i>({X}) = {X}<sup>3</sup></span>', '<span style="color:#98A2B3;margin:0 .2em">·</span>', "<span><i>f</i>′(0) = 0</span>", size=42)
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:205px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:32px">2 errori che<br>costano {hl('punti')}</div>
  {errore(1, 'Non ogni buco è un asintoto', e1, f"{X} = 0 è fuori dal dominio, ma il limite è finito: lì non c'è un asintoto verticale. Serve un limite che fa ±∞.")}
  {errore(2, "<i>f</i>′ = 0 non basta", e2, f"Ma <i>f</i>′({X}) = 3{X}<sup style='font-size:.6em'>2</sup> non cambia segno: in 0 c'è un flesso a tangente orizzontale, non un massimo né un minimo.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c21():
    jobs = [("C21_funzione_1", cover()), ("C21_funzione_2", s_prima()), ("C21_funzione_3", s_asintoti()),
            ("C21_funzione_4", s_derivata1()), ("C21_funzione_5", s_derivata2()), ("C21_funzione_6", s_errori())]
    jobs.append(("C21_funzione_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"Lo studio di<br>funzione non<br>{hl('torna')}?",
                                           "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                           "Mandalo a chi deve dare Analisi 1").replace('font-size:118px', 'font-size:104px')))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def box_formula(html, top=56):
    return f'<div class="card" style="margin-top:{top}px;padding:56px 40px 70px;display:flex;justify-content:center">{html}</div>'


def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


SCALETTA = ['Dominio', 'Simmetrie', 'Intersezioni e segno', 'Limiti e asintoti',
            'Derivata prima', 'Derivata seconda', 'Il grafico']


def lista_scaletta():
    righe = "".join(f"""<div style="display:flex;align-items:center;gap:28px;margin-top:20px">
  {badge(i, 70, 38)}<div style="font-weight:700;font-size:42px;color:{INK}">{t}</div></div>""" for i, t in enumerate(SCALETTA, 1))
    return f'<div style="margin-top:30px">{righe}</div>'


STORIES = {
    'G21_story_1': lambda: story('Studio di funzione', f"La scaletta<br>in 7 {hl('passi')}",
                                 lista_scaletta()
                                 + testo_muto("Le formule e 2 errori da evitare sono nel nuovo post.", 40), 112),
    'G21_story_2': lambda: story('Errore tipico', f"Non ogni buco<br>è un {hl('asintoto')}",
                                 box_formula(m(lim(), frac(f'sin {X}', X), uguale(), ris('1'), size=80))
                                 + scheda(f"prima di scrivere un asintoto verticale, calcola il limite. Qui {X} = 0 è fuori dal dominio, ma il limite vale 1: nessun asintoto. Serve un limite che fa +∞ o −∞.", 44), 112),
    'G21_story_3': lambda: blu('Analisi 1', f"Lo studio di<br>funzione non<br>{hl('torna')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1290), size=112),
}


def posts():
    return [(n, h, PW, PH) for n, h in c21()]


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
