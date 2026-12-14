# Post e stories del 17/12/2026 (C30, G30): Analisi 1 · 5 errori che costano punti allo scritto.
# Errori non ancora trattati nei post precedenti (C19, C21, C25): disequazione fratta, radice del quadrato,
# proprietà inventate, de l'Hôpital senza forma indeterminata, equivalenze in una differenza.
# Matematica ricontrollata due volte. Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c19 import MATH_CSS, frac, ris, m, uguale, X, lim
from build_c21 import badge, regola
from build_c27 import testa, segno, ROSSO, ROSSO_BG

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 8
CSS = MATH_CSS + f"""
.rad{{display:inline-flex;align-items:flex-start;white-space:nowrap}}
.rad .s{{font-weight:400;font-size:1.08em;line-height:1;margin-right:-.02em}}
.rad .in{{border-top:.06em solid currentColor;padding:.1em .08em 0 .06em;margin-top:.1em;line-height:1}}
.mx{{font-family:'InterX';font-weight:600;white-space:nowrap}}
.mx i{{font-style:italic}}
.barrato{{text-decoration:line-through;text-decoration-color:{ROSSO};text-decoration-thickness:4px;color:{MUTED}}}
"""

A, B = '<i>a</i>', '<i>b</i>'


def rad(t):
    return f'<span class="rad"><span class="s">√</span><span class="in">{t}</span></span>'


def sup(t):
    return f'<sup>{t}</sup>'


def no(t):
    return f'<span class="no" style="margin-left:.2em">{t}</span>'


def card_errore(titolo, formula_html, spiega, top=30, pad="30px 46px 34px", size=31):
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
  <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">{titolo}</div>
  <div style="margin-top:24px">{formula_html}</div>
  <div style="font-weight:600;font-size:{size}px;line-height:1.38;color:#344054;margin-top:24px">{spiega}</div>
</div>"""


def righe_ok(righe, top=30, size=36, pad="8px 40px"):
    """Righe di formule affiancate a ✗ / ✓; None = separatore più marcato."""
    corpo = ""
    n = len(righe)
    for i, (ok, t, bordo_forte) in enumerate(righe):
        if i == n - 1:
            bordo = ""
        elif bordo_forte:
            bordo = "border-bottom:3px solid #DCE3EC;"
        else:
            bordo = ""
        stile = "barrato" if ok is False else ""
        corpo += f"""<div style="display:flex;align-items:center;gap:28px;padding:16px 0;{bordo}">
  {segno(ok, 54)}
  <div class="mx {stile}" style="font-size:{size}px;color:{INK}">{t}</div></div>"""
    return f'<div class="card" style="margin-top:{top}px;padding:{pad}">{corpo}</div>'


def schema_segno(w=840):
    """Segno di (x − 1)/x: + per x < 0, − tra 0 e 1, + per x > 1."""
    f = "font-family:InterX,sans-serif"

    def t(x, y, s, size=34, peso=800, col=INK):
        return f'<text x="{x}" y="{y}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:{peso};font-size:{size}px" fill="{col}">{s}</text>'

    x0, x1 = 430, 640           # posizione di 0 e di 1
    centri = [310, 535, 735]
    xi = '<tspan font-style="italic">x</tspan>'
    righe = [(96, f'{xi} − 1', ['−', '−', '+'], False),
             (170, xi, ['−', '+', '+'], False),
             (248, 'frazione', ['+', '−', '+'], True)]
    out = [f'<svg width="{w}" height="{round(w * 292 / 840)}" viewBox="0 0 840 292" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="196" y="214" width="636" height="68" rx="16" fill="{PAPER}"/>')
    out.append(f'<path d="M20 133 H830 M20 207 H830" stroke="#EEF2F6" stroke-width="3"/>')
    out.append(f'<path d="M{x0} 52 V286 M{x1} 52 V286" stroke="{MUTED}" stroke-width="3" stroke-dasharray="7 7"/>')
    out += [t(x0, 26, '0'), t(x1, 26, '1')]
    for y, et, segni, finale in righe:
        out.append(f'<text x="20" y="{y}" dominant-baseline="central" style="{f};font-weight:{800 if finale else 700};font-size:{30 if finale else 34}px" fill="{BLUE if finale else INK}">{et}</text>')
        for c, s in zip(centri, segni):
            if finale and s == '+':
                out.append(f'<rect x="{c - 32}" y="{y - 30}" width="64" height="60" rx="14" fill="{HL}"/>')
            out.append(t(c, y, s, 54, 900, INK if finale else BLUE))
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------ slide
def cover():
    deco = f'<div style="font-family:InterD;font-weight:300;font-size:640px;line-height:1;color:{SKY}">≠</div>'
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:30px;bottom:150px;transform:rotate(-10deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:112px;margin-top:40px">5 errori che<br>costano {hl('punti')}</div>
  <div class="display" style="font-size:68px;margin-top:22px;color:{BLUE}">allo scritto</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:800px">Un esempio per ciascuno, la versione giusta e il controllo da fare prima di consegnare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def intestazione(pag, n, titolo_html, size=80, top_titolo=30):
    return f"""{top_bar(f'{pag}/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(n, f'Errore {n} di 5')}
  <div class="display" style="font-size:{size}px;margin-top:{top_titolo}px">{titolo_html}</div>"""


DIS = m(frac(f'{X} − 1', X), '<span>&gt;</span>', '<span>0</span>', size=40)


def s_disequazione():
    sbagliato = f'{X} − 1 &gt; 0 &nbsp;→&nbsp; {X} &gt; 1'
    giusto = f'{X} &lt; 0 &nbsp;oppure&nbsp; {X} &gt; 1'
    inner = intestazione(2, 1, f"Moltiplicare per<br>il {hl('denominatore')}", 76, 24) + f"""
  <div class="card" style="margin-top:28px;padding:22px 40px 18px">
    <div style="display:flex;align-items:center;justify-content:space-between">
      <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">ESEMPIO</div>{DIS}
    </div>
    <div style="display:flex;align-items:center;gap:24px;padding:16px 0 12px;margin-top:10px;border-top:2px solid #EEF2F6">{segno(False, 50)}<div class="mx barrato" style="font-size:34px">{sbagliato}</div></div>
    <div style="display:flex;align-items:center;gap:24px;padding:4px 0">{segno(True, 50)}<div class="mx" style="font-size:34px;color:{INK}">{giusto}</div></div>
  </div>
  <div class="card" style="margin-top:20px;padding:20px 30px 10px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED};margin-left:10px">IL SEGNO, PEZZO PER PEZZO</div>
    <div style="margin-top:4px;display:flex;justify-content:center">{schema_segno(760)}</div>
  </div>
  {nota(f"Il denominatore può essere negativo: non moltiplicare, studia il segno di sopra e di sotto. E {X} = 0 resta fuori.", MUTED, 20).replace('font-size:31px', 'font-size:28px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


RACCOGLI = (f'<div style="margin-top:22px;padding-top:20px;border-top:2px solid #EEF2F6">'
            + m(rad(f'{X}<sup>2</sup> + 1'), uguale(), f'<span>|{X}| · </span>', rad(f'1 + 1/{X}<sup>2</sup>'), size=36) + '</div>')


def s_radice():
    regola_html = m(rad(f'{X}{sup(2)}'), uguale(), ris(f'|{X}|'), no(f'e non {X}'), size=48)
    es = m(lim(f'{X} → −∞'), frac(rad(f'{X}{sup(2)} + 1'), X), uguale(), ris('−1'), no('e non 1'), size=42)
    inner = intestazione(3, 2, f"La radice<br>del {hl('quadrato')}") + f"""
  <div class="card" style="margin-top:30px;padding:4px 46px">
    {regola('LA REGOLA', regola_html, sotto=f"Se {X} &lt; 0, allora |{X}| = −{X}.", ultimo=True, pad=24)}
  </div>
  {card_errore('ESEMPIO', es + RACCOGLI, f"Con {X} negativo |{X}|/{X} = −1: il limite è −1.", 26)}
  {nota("Succede spesso nei limiti a −∞: prima di semplificare, controlla il segno.", BLUE, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_proprieta():
    righe = [
        (False, f'ln({A} + {B}) = ln {A} + ln {B}', False),
        (True, f'ln({A} · {B}) = ln {A} + ln {B}', True),
        (False, f'({A} + {B}){sup(2)} = {A}{sup(2)} + {B}{sup(2)}', False),
        (True, f'({A} + {B}){sup(2)} = {A}{sup(2)} + 2{A}{B} + {B}{sup(2)}', True),
        (False, f'{rad(f"{A} + {B}")} = {rad(A)} + {rad(B)}', False),
        (True, f'{rad("9 + 16")} = 5, mentre 3 + 4 = 7', False),
    ]
    righe = [(ok, t.replace('<sup>', '<sup style="font-size:.6em;position:relative;top:-.5em;vertical-align:baseline;line-height:0">'), f) for ok, t, f in righe]
    inner = intestazione(4, 3, f"Le proprietà<br>{hl('inventate')}") + f"""
  {righe_ok(righe, 30, 36, "6px 40px")}
  {nota(f"Il logaritmo del prodotto vale con {A}, {B} &gt; 0. Nel dubbio prova con due numeri: se non torna, la regola non esiste.", MUTED, 26).replace('font-size:31px', 'font-size:30px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_hopital():
    es = m(lim(), frac(f'{X} + 1', f'{X} + 2'), uguale(), ris('½'), no('e non 1'), size=44)
    quando = f"""<div style="font-weight:700;font-size:33px;line-height:1.36;color:{INK}">Solo con le forme <span class="mx" style="color:{BLUE}">0/0</span> o <span class="mx" style="color:{BLUE}">∞/∞</span>.</div>
<div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:14px">Derivi sopra e sotto separatamente: non è la derivata del quoziente. Se lo applichi più volte, ricontrolla la forma a ogni passo.</div>"""
    inner = intestazione(5, 4, f"De l'Hôpital<br>senza {hl('controllare')}") + f"""
  {card_errore('ESEMPIO', es, f"Non è una forma indeterminata: sostituisci {X} = 0 e hai finito. Derivando sopra e sotto verrebbe 1, che è sbagliato.", 30)}
  <div class="card" style="margin-top:26px;padding:4px 46px">
    {regola('QUANDO SI USA', quando, ultimo=True, pad=24)}
  </div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_equivalenze():
    es = m(lim(), frac(f'sin {X} − {X}', f'{X}{sup(3)}'), uguale(), ris(f'−{frac("1", "6")}'.replace('<span class="frac">', '<span class="frac" style="font-size:.72em;vertical-align:middle">')), no('e non 0'), size=44)
    sbagliato = f'<div style="display:flex;align-items:center;gap:24px;margin-top:22px">{segno(False, 50)}<div class="mx barrato" style="font-size:34px">sin {X} − {X} ~ {X} − {X} = 0</div></div>'
    taylor = f'sin {X} = {X} − {X}<sup style="font-size:.6em">3</sup>/6 + o({X}<sup style="font-size:.6em">3</sup>), quindi al numeratore resta −{X}<sup style="font-size:.6em">3</sup>/6 + o({X}<sup style="font-size:.6em">3</sup>).'
    inner = intestazione(6, 5, f"Le equivalenze in<br>una {hl('differenza')}") + f"""
  <div class="card" style="margin-top:30px;padding:28px 46px 32px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">ESEMPIO</div>
    <div style="margin-top:24px">{es}</div>
    {sbagliato}
  </div>
  {fai_cosi(f"Usa Taylor: {taylor}", 26, "FAI COSÌ").replace('font-size:41px', 'font-size:33px')}
  {nota("Nei prodotti e nei quozienti le equivalenze vanno bene. Nelle somme e nelle differenze possono cancellare tutto.", MUTED, 24).replace('font-size:31px', 'font-size:29px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


CONTROLLO = [
    ("Il dominio", "Le soluzioni che hai trovato stanno nel dominio?"),
    ("Il segno", "Hai moltiplicato per qualcosa che può essere negativo?"),
    ("La forma", "Prima di de l'Hôpital c'è davvero 0/0 o ∞/∞?"),
    ("Le equivalenze", "Le hai usate solo in prodotti e quozienti?"),
    ("Una prova", "Con un numero al posto di <i>x</i>, il risultato torna?"),
]


CONTROLLO_STORY = [CONTROLLO[0], CONTROLLO[1], ("De l'Hôpital", "C'è davvero 0/0 o ∞/∞?"), CONTROLLO[3]]


def lista_controllo(voci, size_t=34, size_d=29, pad=20, d=68):
    righe = ""
    for i, (t, dsc) in enumerate(voci, 1):
        bordo = "" if i == len(voci) else "border-bottom:2px solid #EEF2F6;"
        righe += f"""<div style="display:flex;align-items:center;gap:28px;padding:{pad}px 0;{bordo}">
  {badge(i, d, int(d * .53))}
  <div><div style="font-weight:800;font-size:{size_t}px;color:{INK}">{t}</div>
  <div style="font-weight:600;font-size:{size_d}px;line-height:1.35;color:#344054;margin-top:4px">{dsc}</div></div></div>"""
    return righe


def s_controllo():
    inner = f"""{top_bar(f'7/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Prima di consegnare</span>
  <div class="display" style="font-size:88px;margin-top:32px">Il controllo<br>in 5 {hl('domande')}</div>
  <div class="card" style="margin-top:36px;padding:6px 44px">{lista_controllo(CONTROLLO)}</div>
  {nota("Bastano due minuti alla fine dello scritto.", MUTED, 28)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c30():
    jobs = [("C30_errori_1", cover()), ("C30_errori_2", s_disequazione()), ("C30_errori_3", s_radice()),
            ("C30_errori_4", s_proprieta()), ("C30_errori_5", s_hopital()), ("C30_errori_6", s_equivalenze()),
            ("C30_errori_7", s_controllo())]
    jobs.append(("C30_errori_8", cta_blu(f'8/{TOT}', 'Analisi 1', f"Gli esercizi<br>non {hl('tornano')}?",
                                         "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                         "Mandalo a chi deve dare Analisi 1").replace('font-size:118px', 'font-size:112px')))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def story_disequazione():
    return f"""<div class="card" style="margin-top:56px;padding:34px 44px 26px">
  <div style="display:flex;justify-content:center">{m(frac(f'{X} − 1', X), '<span>&gt;</span>', '<span>0</span>', size=58)}</div>
  <div style="display:flex;align-items:center;gap:26px;padding:22px 0 14px;margin-top:22px;border-top:2px solid #EEF2F6">{segno(False, 60)}<div class="mx barrato" style="font-size:42px">{X} − 1 &gt; 0 → {X} &gt; 1</div></div>
  <div style="display:flex;align-items:center;gap:26px;padding:8px 0">{segno(True, 60)}<div class="mx" style="font-size:42px;color:{INK}">{X} &lt; 0 oppure {X} &gt; 1</div></div>
</div>"""


STORIES = {
    'G30_story_1': lambda: story('Errore tipico', f"Moltiplicare<br>per il<br>{hl('denominatore')}",
                                 story_disequazione()
                                 + scheda(f"studia il segno di sopra e di sotto, poi scegli gli intervalli. E {X} = 0 resta fuori.", 36)
                                 + testo_muto("Gli altri 4 errori sono nel nuovo post.", 44), 108),
    'G30_story_2': lambda: story('Prima di consegnare', f"Il controllo<br>{hl('finale')}",
                                 f'<div class="card" style="margin-top:56px;padding:10px 48px">{lista_controllo(CONTROLLO_STORY, 42, 36, 28, 80)}</div>', 116),
    'G30_story_3': lambda: blu('Analisi 1', f"Gli esercizi<br>non {hl('tornano')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c30()]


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
