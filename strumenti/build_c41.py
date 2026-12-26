# Post e stories del 29/12/2026 (C41, G41): Analisi 1 · Il dominio di una funzione: le 5 condizioni da controllare.
# Secondo carosello della settimana (dopo C40 Informatica), sulla seconda materia prioritaria, come C34 il 22/12.
# Formato «formule in una pagina» come C19 e C34. Matematica ricontrollata due volte:
#   g(x) al denominatore → g(x) ≠ 0             √f(x) con indice pari → f(x) ≥ 0
#   ln f(x) → f(x) > 0                           arcsin f(x), arccos f(x) → −1 ≤ f(x) ≤ 1
#   f(x)^g(x) con la x all'esponente → f(x) > 0   radice dispari ed e^x: nessuna condizione
#   tan x = sin x / cos x → cos x ≠ 0, cioè x ≠ π/2 + kπ
# Esempio: f(x) = √(x − 1) / ln(3 − x) → x ≥ 1, x < 3, ln(3 − x) ≠ 0 ⇔ 3 − x ≠ 1 ⇔ x ≠ 2 → D = [1, 2) ∪ (2, 3).
#   Controlli: x = 1 → 0/ln 2 = 0 (dentro) · x = 2 → ln 1 = 0 al denominatore (fuori) · x = 3 → ln 0 (fuori) · x = 0 → √(−1) (fuori).
# Errori: ≥ o > (√0 = 0 esiste, ln 0 no) · semplificare prima: (x² − 1)/(x − 1) = x + 1 solo per x ≠ 1 ·
#   ln(x²) = 2 ln x solo per x > 0 (ln(x²) esiste per x ≠ 0; la forma giusta è 2 ln|x|).
# Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c19 import MATH_CSS, frac, ris, uguale, X, errore
from build_c21 import badge
from build_c27 import segno
from build_c34 import CSS as CSS34, m, p, rad, no, tabella, intestazione

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
CSS = CSS34 + """
.cond{display:flex;align-items:center;justify-content:space-between;gap:24px}
.cond .tipo{font-weight:800;font-size:22px;letter-spacing:.14em;color:#62748E;margin-bottom:12px}
"""

F = f'<i>f</i>({X})'
G = f'<i>g</i>({X})'


def blu_m(t):
    return f'<span style="color:{BLUE}">{t}</span>'


def cond(tipo, sinistra, destra, size=40):
    """Una riga della tabella: cosa vedi (a sinistra, in blu) e la condizione da scrivere (a destra, evidenziata)."""
    return f"""<div class="cond">
  <div><div class="tipo">{tipo}</div>{m(blu_m(sinistra), size=size)}</div>
  {m(ris(destra), size=size - 2)}
</div>"""


# ------------------------------------------------ slide
def cover():
    deco = m('D', '<span>=</span>', '?', size=190)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div class="deco" style="position:absolute;right:30px;bottom:80px;transform:rotate(-8deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:116px;margin-top:40px">Il dominio<br>in 5 {hl('condizioni')}</div>
  <div class="display" style="font-size:70px;margin-top:24px;color:{BLUE}">da controllare sempre</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">Il primo passo dello studio di funzione: cosa controllare, un esempio passo per passo e 3 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS + f".deco .m{{color:{SKY}}}")


def s_condizioni():
    righe = [
        cond('FRAZIONE', frac(F, G), f'{G} ≠ 0'),
        cond('RADICE DI INDICE PARI', rad(F), f'{F} ≥ 0'),
        cond('LOGARITMO', f'ln {F}', f'{F} &gt; 0'),
        cond('ARCOSENO E ARCOCOSENO', f'arcsin {F}', f'−1 ≤ {F} ≤ 1'),
        cond('LA X ANCHE ALL\'ESPONENTE', f'{F}{p(G)}', f'{F} &gt; 0'),
    ]
    inner = intestazione(2, 'Dove guardare', f"Le 5 {hl('condizioni')}", 84) + f"""
  {tabella(righe, 15, 30)}
  {nota(f"Nessuna condizione per la radice di indice dispari e per e{p(X)}. La tangente è sin {X} / cos {X}: una frazione, quindi cos {X} ≠ 0.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def passo_c(n, testo, formula_html, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;gap:26px;padding:20px 0 24px;{bordo}">
  {badge(n, 60, 32)}
  <div style="flex:1"><div style="font-weight:700;font-size:30px;line-height:1.32;color:#344054">{testo}</div>
  <div style="margin-top:16px">{formula_html}</div></div>
</div>"""


ESEMPIO = frac(rad(f'{X} − 1'), f'ln(3 − {X})')


def traccia(size=44):
    return f"""<div class="card" style="margin-top:30px;padding:22px 44px 26px;display:flex;align-items:center;justify-content:space-between">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">TROVA IL DOMINIO</div>{m(f'<i>f</i>({X})', uguale(), ESEMPIO, size=size)}
  </div>"""


def s_esempio1():
    c1 = m(f'{X} − 1 ≥ 0', size=36)
    c2 = m(f'3 − {X} &gt; 0', size=36)
    c3 = m(f'ln(3 − {X}) ≠ 0', size=36)
    inner = intestazione(3, 'Esempio', f"Un pezzo alla<br>{hl('volta')}", 80) + f"""
  {traccia()}
  <div class="card" style="margin-top:22px;padding:4px 40px">
    {passo_c(1, "La radice: l'argomento non può essere negativo.", c1)}
    {passo_c(2, "Il logaritmo: l'argomento deve essere positivo.", c2)}
    {passo_c(3, "La frazione: il denominatore, cioè il logaritmo, non può valere 0.", c3, True)}
  </div>
  {nota("Il logaritmo al denominatore dà due condizioni: la 2 e la 3.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def retta(w=840):
    """Retta reale con 1 (pieno), 2 e 3 (vuoti): il dominio [1, 2) ∪ (2, 3) in blu."""
    x0, x1 = 60, w - 60
    def px(v):  # 0 … 4 sulla retta
        return x0 + (x1 - x0) * v / 4
    y = 70
    tacche = "".join(
        f'<text x="{px(v)}" y="{y + 62}" text-anchor="middle" font-size="34" fill="{INK}">{v}</text>' for v in (1, 2, 3))
    return f"""<svg width="{w}" height="150" viewBox="0 0 {w} 150" xmlns="http://www.w3.org/2000/svg" font-family="InterX,sans-serif" font-weight="700">
  <path d="M{x0 - 30} {y} H{x1 + 20}" stroke="#98A2B3" stroke-width="4"/>
  <path d="M{x1 + 6} {y - 12} L{x1 + 26} {y} L{x1 + 6} {y + 12}" fill="none" stroke="#98A2B3" stroke-width="4" stroke-linejoin="round"/>
  <path d="M{px(1)} {y} H{px(3)}" stroke="{BLUE}" stroke-width="14" stroke-linecap="butt"/>
  <circle cx="{px(1)}" cy="{y}" r="15" fill="{BLUE}"/>
  <circle cx="{px(2)}" cy="{y}" r="15" fill="#fff" stroke="{BLUE}" stroke-width="6"/>
  <circle cx="{px(3)}" cy="{y}" r="15" fill="#fff" stroke="{BLUE}" stroke-width="6"/>
  {tacche}
</svg>"""


def s_esempio2():
    r1 = m(f'{X} − 1 ≥ 0', '<span>→</span>', ris(f'{X} ≥ 1'), size=36)
    r2 = m(f'3 − {X} &gt; 0', '<span>→</span>', ris(f'{X} &lt; 3'), size=36)
    r3 = m(f'3 − {X} ≠ 1', '<span>→</span>', ris(f'{X} ≠ 2'), size=36)
    dominio = m('D', uguale(), ris('[1, 2) ∪ (2, 3)', True), size=50)
    inner = intestazione(4, 'Esempio', f"Risolvi e<br>{hl('interseca')}", 80) + f"""
  <div class="card" style="margin-top:30px;padding:4px 40px">
    {passo_c(1, "Risolvi la radice e l'argomento del logaritmo.", r1 + '<div style="height:18px"></div>' + r2)}
    {passo_c(2, "Il logaritmo vale 0 solo quando l'argomento vale 1.", r3, True)}
  </div>
  <div class="card" style="margin-top:22px;padding:26px 40px 30px;display:flex;flex-direction:column;align-items:center">
    {retta()}
    <div style="margin-top:14px">{dominio}</div>
  </div>
  {nota("Tieni solo i punti che rispettano tutte le condizioni insieme: è un sistema, non un elenco.", MUTED, 24)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    e1 = m(rad('0'), uguale(), '0', no('esiste'), '<span style="color:#98A2B3;margin:0 .35em">·</span>', 'ln 0', no('non esiste'), size=38)
    e2 = m(frac(f'{X}{p(2)} − 1', f'{X} − 1'), uguale(), f'{X} + 1', no(f'solo per {X} ≠ 1'), size=38)
    inner = intestazione(5, 'Occhio', f"3 errori che<br>costano {hl('punti')}", 84) + f"""
  {errore(1, '≥ o &gt;?', e1, f"Sotto la radice lo zero va bene: {X} ≥ 0. Dentro il logaritmo no: {X} &gt; 0. Un uguale in più o in meno cambia il dominio.")}
  {errore(2, 'Semplificare prima', e2, f"Il dominio si trova sulla funzione di partenza: {X} = 1 resta fuori anche se dopo la semplificazione il denominatore sparisce.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errore3():
    e3 = m(f'ln({X}{p(2)})', uguale(), f'2 ln {X}', no(f'solo per {X} &gt; 0'), size=40)
    giusta = m(f'ln({X}{p(2)})', uguale(), ris(f'2 ln |{X}|'), size=32)
    inner = intestazione(6, 'Occhio', f"Le proprietà<br>dei {hl('logaritmi')}", 84) + f"""
  {errore(3, 'Perdere metà del dominio', e3, f"ln({X}{p(2)}) esiste per ogni {X} ≠ 0, 2 ln {X} solo per {X} &gt; 0. La forma giusta, per {X} ≠ 0, è {giusta}")}
  {fai_cosi("Trova il dominio per primo, prima di semplificare o usare le proprietà, e scrivilo accanto al testo: ti serve per limiti, asintoti e grafico.", 30).replace('font-size:41px', 'font-size:36px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c41():
    jobs = [("C41_dominio_1", cover()), ("C41_dominio_2", s_condizioni()), ("C41_dominio_3", s_esempio1()),
            ("C41_dominio_4", s_esempio2()), ("C41_dominio_5", s_errori()), ("C41_dominio_6", s_errore3())]
    jobs.append(("C41_dominio_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"Il dominio<br>non {hl('torna')}?",
                                          "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          "Mandalo a chi deve dare Analisi 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def box_condizioni():
    righe = [
        cond('FRAZIONE', frac(F, G), f'{G} ≠ 0', 46),
        cond('RADICE PARI', rad(F), f'{F} ≥ 0', 46),
        cond('LOGARITMO', f'ln {F}', f'{F} &gt; 0', 46),
    ]
    return tabella(righe, 22, 50)


def box_prova():
    def riga(ok, valore, perche, last=False):
        b = "" if last else "border-bottom:2px solid #EEF2F6;"
        esito = 'dentro' if ok else 'fuori'
        col = BLUE if ok else '#B42318'
        return f"""<div style="display:flex;align-items:center;gap:28px;padding:26px 0;{b}">
  {segno(ok, 62)}
  <div style="flex:1">{m(f'{X} = {valore}', size=44)}
  <div style="font-weight:600;font-size:32px;color:{MUTED};margin-top:10px">{perche}</div></div>
  <div style="font-weight:800;font-size:36px;color:{col}">{esito}</div></div>"""
    return f"""<div class="card" style="margin-top:44px;padding:14px 46px">
  {riga(False, '2', 'ln(3 − 2) = ln 1 = 0 al denominatore')}
  {riga(False, '0', '√(0 − 1) = √(−1) non esiste')}
  {riga(True, '1,5', '√0,5 / ln 1,5 si calcola', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G41_story_1': lambda: story('Dal nuovo post', f"Il dominio:<br>da dove<br>{hl('partire')}",
                                 box_condizioni()
                                 + testo_muto("Arcoseno, arcocoseno, la x all'esponente e 3 errori da evitare sono nel nuovo post.", 44), 112),
    'G41_story_2': lambda: story('Consiglio pratico', f"Prova con<br>un {hl('numero')}",
                                 testo_muto(f"Hai trovato D = [1, 2) ∪ (2, 3) per <span style='white-space:nowrap'>√({X} − 1) / ln(3 − {X})</span>? Mettici dentro qualche numero:", 40)
                                 + box_prova()
                                 + testo_muto("Un numero escluso non deve funzionare, uno tenuto sì: è un controllo veloce prima di andare avanti.", 44), 116),
    'G41_story_3': lambda: blu('Analisi 1', f"Bloccato sul<br>{hl('dominio')}?",
                               "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c41()]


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
