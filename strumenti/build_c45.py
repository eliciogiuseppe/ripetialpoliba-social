# Post e stories del 2/1/2027 (C45, G45): Analisi 1 · Massimo e minimo assoluti su [a, b]: i 3 candidati.
# Primo carosello della settimana 31/12–6/1 (dopo C43 metodo e C44 Informatica), sulla seconda materia prioritaria.
# Formato come C41. Non ripete C21 (lì massimi e minimi relativi con la derivata prima): qui gli assoluti su un intervallo chiuso.
# Matematica ricontrollata due volte:
#   Weierstrass: f continua su [a, b] chiuso e limitato → ha massimo e minimo assoluti.
#   Candidati: gli estremi a e b · i punti di (a, b) con f′(x) = 0 · i punti dove f non è derivabile.
#   f(x) = x³ − 3x su [−2, 3]: f′(x) = 3x² − 3 = 0 ⇔ x = ±1, tutti e due in (−2, 3).
#     f(−2) = −8 + 6 = −2 · f(−1) = −1 + 3 = 2 · f(1) = 1 − 3 = −2 · f(3) = 27 − 9 = 18
#     → massimo 18 in x = 3 (un estremo), minimo −2 in x = −2 e x = 1. In x = −1 c'è solo un massimo relativo.
#   Su [0, 3]: x = −1 è fuori, i candidati sono 0, 1, 3 (f = 0, −2, 18).
#   |x − 1| su [0, 3]: f′ = −1 per x < 1, f′ = 1 per x > 1, mai 0; in x = 1 non è derivabile.
#     f(0) = 1, f(1) = 0, f(3) = 2 → minimo 0 in x = 1, massimo 2 in x = 3.
#   1/x su (0, 1]: intervallo non chiuso, nessun massimo (va a +∞ per x → 0⁺).
# Niente esonero, niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c19 import frac, ris, uguale, X, errore
from build_c21 import badge
from build_c34 import p, no, intestazione
from build_c34 import m
from build_c41 import CSS, passo_c

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7

F = '<i>f</i>'
FX = f'{F}({X})'
D1 = f'{F}′({X})'
AB = '[<i>a</i>, <i>b</i>]'
GRIGIO = '#98A2B3'


def punto():
    return f'<span style="color:{GRIGIO};margin:0 .3em">·</span>'


# ------------------------------------------------ slide
def cover():
    deco = m(AB, size=200)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div class="deco" style="position:absolute;right:40px;bottom:70px;transform:rotate(-8deg)">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Analisi 1</span>
  <div class="display" style="font-size:112px;margin-top:40px">Massimo e<br>minimo {hl('assoluti')}</div>
  <div class="display" style="font-size:70px;margin-top:24px;color:{BLUE}">su [a, b] in 3 passi</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">I 3 candidati da controllare, un esempio passo per passo e 3 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS + f".deco .m{{color:{SKY}}}")


def weierstrass(size=31):
    return f"""<div class="card" style="margin-top:30px;padding:26px 44px 30px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">TEOREMA DI WEIERSTRASS</div>
    <div style="font-weight:700;font-size:{size}px;line-height:1.36;color:{INK};margin-top:14px">Se {F} è continua su un intervallo chiuso e limitato {AB}, massimo e minimo assoluti ci sono.</div>
  </div>"""


def s_candidati():
    c1 = m(f'{X} = <i>a</i>', punto(), f'{X} = <i>b</i>', size=36)
    c2 = m(D1, uguale(), '0', size=36)
    c3 = m(f'|{X}|', no(f'in {X} = 0'), size=36)
    inner = intestazione(2, 'Il metodo', f"I 3 {hl('candidati')}", 84) + f"""
  {weierstrass()}
  <div class="card" style="margin-top:22px;padding:4px 40px">
    {passo_c(1, "Gli estremi dell'intervallo.", c1)}
    {passo_c(2, "I punti dentro (<i>a</i>, <i>b</i>) dove la derivata si annulla.", c2)}
    {passo_c(3, f"I punti dove {F} non è derivabile, come lo spigolo del valore assoluto.", c3, True)}
  </div>
  {nota(f"Poi calcola {F} in ogni candidato: il valore più grande è il massimo, il più piccolo è il minimo.", BLUE, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def traccia(size=44):
    return f"""<div class="card" style="margin-top:30px;padding:22px 44px 26px;display:flex;align-items:center;justify-content:space-between">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED};line-height:1.5">MASSIMO E MINIMO<br>SU [−2, 3]</div>{m(FX, uguale(), f'{X}{p(3)} − 3{X}', size=size)}
  </div>"""


def s_esempio1():
    c1 = m(f'{X} = −2', punto(), f'{X} = 3', size=36)
    c2 = m(D1, uguale(), f'3{X}{p(2)} − 3 = 0', '<span>→</span>', ris(f'{X} = ±1'), size=36)
    c3 = m('nessun punto in più', size=34)
    inner = intestazione(3, 'Esempio', f"Trova i<br>{hl('candidati')}", 80) + f"""
  {traccia()}
  <div class="card" style="margin-top:22px;padding:4px 40px">
    {passo_c(1, "Gli estremi dell'intervallo.", c1)}
    {passo_c(2, "La derivata si annulla in due punti, tutti e due dentro (−2, 3).", c2)}
    {passo_c(3, f"{F} è un polinomio: è derivabile dappertutto.", c3, True)}
  </div>
  {nota("I candidati sono 4: −2, −1, 1 e 3.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def tabella_valori(righe, size=40, pad=20, top=30):
    """Righe (x, conto, valore, etichetta): una tabella x | f(x) con il massimo e il minimo evidenziati."""
    corpo = ""
    for i, (xv, conto, val, etichetta) in enumerate(righe):
        bordo = "" if i == len(righe) - 1 else "border-bottom:2px solid #EEF2F6;"
        if etichetta == 'massimo':
            v = ris(val, True)
        elif etichetta == 'minimo':
            v = ris(val)
        else:
            v = f'<span style="padding:.16em .4em">{val}</span>'
        tag = f'<div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{INK if etichetta == "massimo" else BLUE};width:150px;text-align:right">{etichetta.upper()}</div>' if etichetta else '<div style="width:150px"></div>'
        corpo += f"""<div style="display:flex;align-items:center;padding:{pad}px 0 {pad + 4}px;{bordo}">
  <div style="width:200px">{m(f'{X} = {xv}', size=size)}</div>
  <div style="flex:1;color:{MUTED}">{m(f'<span style="color:{MUTED}">{conto}</span>', size=size - 6)}</div>
  <div style="width:150px;text-align:right">{m(v, size=size)}</div>
  {tag}
</div>"""
    lab = 'font-weight:800;font-size:22px;letter-spacing:.14em;color:#62748E'
    testa = f"""<div style="display:flex;align-items:center;padding:22px 0 16px;border-bottom:2px solid #EEF2F6">
  <div style="width:200px;{lab}">CANDIDATO</div><div style="flex:1;{lab}">IL CONTO</div>
  <div style="width:150px;text-align:right">{m(f'<span style="color:#62748E">{FX}</span>', size=28)}</div><div style="width:150px"></div>
</div>"""
    return f'<div class="card" style="margin-top:{top}px;padding:8px 40px">{testa}{corpo}</div>'


def s_esempio2():
    righe = [('−2', '−8 + 6', '−2', 'minimo'), ('−1', '−1 + 3', '2', ''),
             ('1', '1 − 3', '−2', 'minimo'), ('3', '27 − 9', '18', 'massimo')]
    risultato = f"""<div class="card" style="margin-top:22px;padding:26px 44px 30px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">IL RISULTATO</div>
    <div style="margin-top:18px">{m('massimo', uguale(), ris('18', True), no(f'in {X} = 3'), size=38)}</div>
    <div style="margin-top:20px">{m('minimo', uguale(), ris('−2'), no(f'in {X} = −2 e {X} = 1'), size=38)}</div>
  </div>"""
    inner = intestazione(4, 'Esempio', f"Confronta<br>i {hl('valori')}", 80) + f"""
  {tabella_valori(righe)}
  {risultato}
  {nota("Il massimo è in un estremo: senza <i>a</i> e <i>b</i> lo perdevi.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    e1 = m(f'{F}(−1) = 2', no('non è il massimo'), size=38)
    e2 = m(f'{X} = −1', no('è fuori da [0, 3]'), size=38)
    inner = intestazione(5, 'Occhio', f"3 errori che<br>costano {hl('punti')}", 84) + f"""
  {errore(1, 'Dimenticare gli estremi', e1, f"In {X} = −1 c'è solo un massimo relativo. Quello assoluto è {F}(3) = 18, in un estremo: la derivata da sola non lo trova.")}
  {errore(2, "Uscire dall'intervallo", e2, f"Su [0, 3] la derivata di {X}<sup style='font-size:.6em'>3</sup> − 3{X} si annulla anche in {X} = −1, che però è fuori: i candidati sono solo 0, 1 e 3.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errore3():
    e3 = m(f'{FX} = |{X} − 1|', no('su [0, 3]'), size=38)
    inner = intestazione(6, 'Occhio', f"Dove la derivata<br>non {hl('esiste')}", 84) + f"""
  {errore(3, 'Saltare gli spigoli', e3, f"{F}′ vale −1 o 1, mai 0. Eppure il minimo c'è: {F}(1) = 0, nello spigolo in {X} = 1, dove {F} non è derivabile. Il massimo è {F}(3) = 2.")}
  {fai_cosi("Scrivi prima la lista dei candidati, poi una tabella con i valori. E dai sia il massimo, cioè il valore, sia il punto, cioè la <i>x</i>.", 30).replace('font-size:41px', 'font-size:36px')}
  {nota(f"Senza un intervallo chiuso il massimo può mancare: <span style='white-space:nowrap'>1/{X} su (0, 1]</span> non ha massimo.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c45():
    jobs = [("C45_maxmin_1", cover()), ("C45_maxmin_2", s_candidati()), ("C45_maxmin_3", s_esempio1()),
            ("C45_maxmin_4", s_esempio2()), ("C45_maxmin_5", s_errori()), ("C45_maxmin_6", s_errore3())]
    jobs.append(("C45_maxmin_7", cta_blu(f'7/{TOT}', 'Analisi 1', f"Un esercizio<br>non {hl('torna')}?",
                                         "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                         "Mandalo a chi deve dare Analisi 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def box_candidati():
    voci = ["Gli estremi <i>a</i> e <i>b</i>",
            f"I punti dove {F}′ = 0",
            f"I punti dove {F} non è derivabile"]
    righe = ""
    for i, t in enumerate(voci, 1):
        bordo = "" if i == len(voci) else "border-bottom:2px solid #EEF2F6;"
        righe += f"""<div style="display:flex;align-items:center;gap:30px;padding:30px 0;{bordo}">
  {badge(i, 80, 42)}<div style="font-weight:700;font-size:44px;line-height:1.25;color:{INK}">{t}</div></div>"""
    return f'<div class="card" style="margin-top:50px;padding:10px 46px">{righe}</div>'


def box_max_punto():
    def riga(etichetta, html, last=False):
        b = "" if last else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="padding:24px 0 28px;{b}">
  <div style="font-weight:800;font-size:26px;letter-spacing:.14em;color:{MUTED}">{etichetta}</div>
  <div style="margin-top:14px">{html}</div></div>"""
    return f"""<div class="card" style="margin-top:40px;padding:10px 46px">
  {riga('MASSIMO · IL VALORE', m(ris('18', True), size=50))}
  {riga('PUNTO DI MASSIMO · LA X', m(f'{X} = 3', size=50))}
  {riga('MINIMO · IL VALORE', m(ris('−2'), size=50))}
  {riga('PUNTI DI MINIMO · LE X', m(f'{X} = −2', punto(), f'{X} = 1', size=50), True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G45_story_1': lambda: story('Dal nuovo post', f"Max e min<br>su [a, b]: i 3<br>{hl('candidati')}",
                                 box_candidati()
                                 + testo_muto("Calcola la funzione in ognuno e confronta. L'esempio passo per passo e 3 errori da evitare sono nel nuovo post.", 44), 108),
    'G45_story_2': lambda: story('Consiglio pratico', f"Il massimo<br>o il {hl('punto')}?",
                                 testo_muto(f"All'esame scrivi tutti e due. Per <span style='white-space:nowrap'>{X}<sup style='font-size:.6em'>3</sup> − 3{X} su [−2, 3]:</span>", 40)
                                 + box_max_punto()
                                 + testo_muto("Il minimo è un numero solo, i punti di minimo possono essere più di uno.", 40), 116),
    'G45_story_3': lambda: blu('Analisi 1', f"Massimi e<br>minimi non<br>{hl('tornano')}?",
                               "Prenota un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1260), size=112),
}


def posts():
    return [(n, h, PW, PH) for n, h in c45()]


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
