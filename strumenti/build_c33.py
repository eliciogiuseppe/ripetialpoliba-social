# Post e stories del 21/12/2026 (C33, G33): Informatica per l'ingegneria · Esegui il codice a mano, la tabella delle variabili.
# Solo concetti validi per ogni corso di programmazione: pseudocodice come in C18 e C27, nessuna sintassi di un linguaggio preciso.
# Esempio: somma e conteggio dei numeri positivi di a = [4, −2, 7], N = 3 (risultato s = 11, c = 2).
# Errore scovato: s ← 0 dentro il ciclo, s si azzera a ogni giro e alla fine vale 7.
# Niente esonero (Informatica non lo ha), niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c27 import testa, segno, array_svg, MONO, ROSSO, ROSSO_BG

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
MENO = "−"
VERDE, VERDE_BG = "#067647", "#DCFAE6"

PSEUDO = [
    (0, "s ← 0"),
    (0, "c ← 0"),
    (0, "per i da 0 a N − 1:"),
    (1, "se a[i] > 0 allora"),
    (2, "s ← s + a[i]"),
    (2, "c ← c + 1"),
    (0, "scrivi s, c"),
]
CHIAVI = ("per", "se", "scrivi")


def kw(t):
    p = t.split(" ", 1)
    if p[0] in CHIAVI:
        resto = p[1].replace(" allora", f' <span style="color:{BLUE}">allora</span>')
        return f'<span style="color:{BLUE}">{p[0]}</span> {resto}'
    return t


def pseudo_card(top=30, size=33, pad="30px 44px", righe=PSEUDO, extra=""):
    corpo = "".join(f'<div style="padding-left:{ind * 56}px;white-space:nowrap">{kw(t)}</div>' for ind, t in righe)
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad};{extra}">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.55;color:{INK}">{corpo}</div>
</div>"""


# ------------------------------------------------ tabella delle variabili
# ogni cella: (tipo, testo) con tipo 'v' normale, 'n' nuovo valore (evidenziato), 'o' ricopiato, 'x' sbagliato, 'k' giusto, '' vuota
def cella(tipo, t, size):
    base = f"font-family:{MONO};font-weight:700;font-size:{size}px;white-space:nowrap"
    if tipo == 'n':
        return f'<span style="{base};background:{HL};color:{INK};padding:4px 14px;border-radius:12px">{t}</span>'
    if tipo == 'o':
        return f'<span style="{base};color:#98A2B3">{t}</span>'
    if tipo == 'x':
        return f'<span style="{base};background:{ROSSO_BG};color:{ROSSO};padding:4px 14px;border-radius:12px">{t}</span>'
    if tipo == 'k':
        return f'<span style="{base};color:{VERDE}">{t}</span>'
    if tipo == 'vero':
        return f'<span style="{base};color:{VERDE}">{t}</span>'
    if tipo == 'falso':
        return f'<span style="{base};color:{ROSSO}">{t}</span>'
    if tipo == 'e':
        return f'<span style="display:inline-block;width:70%;height:{int(size * 1.3)}px;border:3px dashed #D0D5DD;border-radius:12px"></span>'
    if tipo == 'l':   # etichetta di riga in testo normale
        return f'<span style="font-family:InterX,sans-serif;font-weight:700;font-size:{size - 4}px;color:{MUTED}">{t}</span>'
    return f'<span style="{base};color:{INK}">{t}</span>'


def tabella(intest, righe, larg, size=32, h_riga=76, top=30, pad="18px 30px 14px", segna=None):
    """intest: testi delle colonne; righe: liste di (tipo, testo); larg: larghezze in fr; segna: indice di riga da cerchiare in rosso."""
    cols = " ".join(f"{w}fr" for w in larg)
    testa_html = "".join(
        f'<div style="display:flex;align-items:center;justify-content:center;font-family:{MONO};font-weight:700;font-size:{size - 6}px;color:{BLUE};white-space:nowrap">{t}</div>'
        for t in intest)
    corpo = ""
    for r, riga in enumerate(righe):
        sfondo = f"background:{ROSSO_BG}55;outline:3px solid {ROSSO};outline-offset:-3px;border-radius:18px;" if segna == r else ""
        celle = "".join(f'<div style="display:flex;align-items:center;justify-content:center">{cella(tipo, t, size)}</div>' for tipo, t in riga)
        corpo += f'<div style="display:grid;grid-template-columns:{cols};height:{h_riga}px;border-top:2px solid #EEF2F6;{sfondo}">{celle}</div>'
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
  <div style="display:grid;grid-template-columns:{cols};height:{int(h_riga * .8)}px">{testa_html}</div>
  {corpo}
</div>"""


INTEST = ["i", "a[i]", "a[i] > 0", "s", "c"]
LARG = [1.1, 1, 1.5, 1, 1]
INIZIO = [('l', 'inizio'), ('o', '–'), ('o', '–'), ('n', '0'), ('n', '0')]
RIGHE_PIENE = [
    INIZIO,
    [('v', '0'), ('v', '4'), ('vero', 'vero'), ('n', '4'), ('n', '1')],
    [('v', '1'), ('v', f'{MENO}2'), ('falso', 'falso'), ('o', '4'), ('o', '1')],
    [('v', '2'), ('v', '7'), ('vero', 'vero'), ('n', '11'), ('n', '2')],
]
RIGHE_VUOTE = [INIZIO] + [[('v', str(i))] + [('e', '')] * 4 for i in range(3)]


def chip(etichetta, testo, colore=BLUE, sfondo="#fff"):
    return f"""<div style="flex:1;background:{sfondo};border-radius:30px;padding:24px 30px;box-shadow:0 10px 30px rgba(16,24,40,.08)">
  <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{colore}">{etichetta}</div>
  <div style="font-weight:700;font-size:34px;line-height:1.3;color:{INK};margin-top:10px">{testo}</div>
</div>"""


# ------------------------------------------------ slide
def deco_tabella():
    righe = ""
    for r in range(5):
        for c in range(4):
            righe += f'<rect x="{c * 150 + 4}" y="{r * 96 + 4}" width="142" height="88" rx="16" fill="none" stroke="{SKY}" stroke-width="5"/>'
    righe += f'<rect x="154" y="196" width="142" height="88" rx="16" fill="{HL}" opacity=".55"/>'
    return f'<svg width="608" height="488" viewBox="0 0 608 488" xmlns="http://www.w3.org/2000/svg">{righe}</svg>'


def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-70px;bottom:40px;transform:rotate(-8deg);opacity:.95">{deco_tabella()}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:112px;margin-top:40px">Esegui il<br>codice a {hl('mano')}</div>
  <div class="display" style="font-size:60px;margin-top:24px;color:{BLUE}">con la tabella delle variabili</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:700px">Il metodo per trovare l'errore riga per riga, senza computer. Vale in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_dati():
    arr = array_svg([4, f'{MENO}2', 7], cella=96)
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Passo 1 di 4')}
  <div class="display" style="font-size:84px;margin-top:28px">Scegli dati {hl('piccoli')}</div>
  <div class="body" style="margin-top:22px;font-size:33px;color:#344054">Un esempio che segui a mano: 3 elementi bastano. Questo algoritmo somma i numeri positivi e li conta.</div>
  <div style="display:flex;gap:26px;align-items:stretch">
    {pseudo_card(34, 33, "30px 36px", extra="flex:1")}
    <div class="card" style="margin-top:34px;flex:none;width:340px;padding:24px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center">
      <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">I DATI</div>
      <div style="margin-top:18px">{arr}</div>
      <div style="font-family:{MONO};font-weight:700;font-size:30px;color:{INK};margin-top:8px">N = 3</div>
    </div>
  </div>
  {nota("Se nel tuo corso l'indice parte da 1, il ciclo va da 1 a N: il metodo non cambia.", MUTED, 30)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_colonne():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Passo 2 di 4')}
  <div class="display" style="font-size:84px;margin-top:28px">Una colonna per<br>ogni {hl('variabile')}</div>
  <div class="body" style="margin-top:24px;font-size:33px;color:#344054">Più una per la condizione, dove scrivi vero o falso. La prima riga sono i valori prima del ciclo.</div>
  {tabella(INTEST, RIGHE_VUOTE, LARG, 32, 82, 30)}
  {nota("Nella condizione si nascondono molti errori: non saltarla.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_righe():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Passo 3 di 4')}
  <div class="display" style="font-size:84px;margin-top:28px">Una riga per<br>ogni {hl('giro')}</div>
  <div class="body" style="margin-top:24px;font-size:33px;color:#344054">A ogni giro del ciclo scrivi i nuovi valori. Quando la condizione è falsa, s e c restano uguali.</div>
  {tabella(INTEST, RIGHE_PIENE, LARG, 32, 82, 30)}
  <div style="display:flex;gap:30px;margin-top:24px;font-weight:600;font-size:27px;color:#344054;align-items:center">
    <span style="display:inline-flex;align-items:center;gap:12px"><span style="width:34px;height:26px;border-radius:8px;background:{HL}"></span>valore cambiato</span>
    <span style="display:inline-flex;align-items:center;gap:12px"><span style="font-family:{MONO};font-weight:700;color:#98A2B3">4</span>valore ricopiato</span>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def s_confronta():
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(4, 'Passo 4 di 4')}
  <div class="display" style="font-size:84px;margin-top:28px">Confronta con<br>il {hl('risultato atteso')}</div>
  <div style="display:flex;gap:24px;margin-top:34px">
    {chip('A MENTE', '4 + 7 = 11<br>2 numeri positivi')}
    {chip('LA TABELLA ✓', f'<span style="font-family:{MONO}">s = 11</span><br><span style="font-family:{MONO}">c = 2</span>', VERDE)}
  </div>
  {fai_cosi("Calcola il risultato prima di riempire la tabella. Se la tabella dà altro, cerca la prima riga in cui i valori si staccano: l'errore è lì.", 30).replace('font-size:41px', 'font-size:36px')}
  {nota(f'Poi rifai la tabella con un caso limite: con a = [{MENO}3] devono uscire s = 0 e c = 0.', MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper")


INTEST_ERR = ["i", "a[i]", "s", "atteso"]
LARG_ERR = [1, 1, 1, 1.3]
RIGHE_ERR = [
    [('v', '0'), ('v', '4'), ('v', '4'), ('k', '4')],
    [('v', '1'), ('v', f'{MENO}2'), ('x', '0'), ('k', '4')],
    [('v', '2'), ('v', '7'), ('x', '7'), ('k', '11')],
]


def s_errore():
    sbagliato = [
        (0, "c ← 0", None),
        (0, "per i da 0 a N − 1:", None),
        (1, "s ← 0", False),
        (1, "se a[i] > 0 allora", None),
        (2, "…", None),
    ]
    righe = ""
    for ind, t, ok in sbagliato:
        marca = segno(ok, 46) if ok is not None else '<div style="flex:none;width:46px"></div>'
        stile = f"background:{ROSSO_BG};border-radius:10px;padding:0 10px;margin-left:-10px" if ok is False else ""
        righe += f'<div style="display:flex;align-items:center;justify-content:space-between;min-height:52px"><div style="padding-left:{ind * 56}px;white-space:nowrap"><span style="{stile}">{kw(t)}</span></div>{marca}</div>'
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Un errore scovato</span>
  <div class="display" style="font-size:84px;margin-top:30px">Così trovi<br>l'{hl('errore')}</div>
  <div style="display:flex;gap:24px;align-items:stretch">
    <div class="card" style="margin-top:30px;flex:1.15;padding:22px 30px">
      <div style="font-family:{MONO};font-weight:700;font-size:28px;line-height:1.5;color:{INK}">{righe}</div>
    </div>
    <div style="margin-top:30px;flex:1;display:flex;flex-direction:column;justify-content:center;font-weight:600;font-size:30px;line-height:1.38;color:#344054">
      Stesso algoritmo, ma <b style="font-family:{MONO};color:{ROSSO}">s ← 0</b> è finito dentro il ciclo.
    </div>
  </div>
  {tabella(INTEST_ERR, RIGHE_ERR, LARG_ERR, 32, 76, 26, segna=1)}
  {nota("Al giro i = 1 la somma torna a 0: s si azzera a ogni giro e alla fine vale 7 invece di 11. L'inizializzazione va prima del ciclo.", INK, 24).replace('font-size:31px', 'font-size:29px')}
</div>"""
    return page(inner, PW, PH, "paper")


def c33():
    jobs = [("C33_traccia_1", cover()), ("C33_traccia_2", s_dati()), ("C33_traccia_3", s_colonne()),
            ("C33_traccia_4", s_righe()), ("C33_traccia_5", s_confronta()), ("C33_traccia_6", s_errore())]
    jobs.append(("C33_traccia_7", cta_blu(f'7/{TOT}', "Informatica per l'ingegneria", f"Il codice<br>non {hl('torna')}?",
                                          "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          "Mandalo a chi deve dare Informatica")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def casi_limite():
    def riga(dati, esce, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="padding:24px 0;{bordo}">
  <div style="font-family:{MONO};font-weight:700;font-size:38px;color:{INK}">{dati}</div>
  <div style="font-weight:600;font-size:34px;color:#344054;margin-top:8px">{esce}</div></div>"""
    return f"""<div class="card" style="margin-top:50px;padding:14px 48px">
  {riga(f'a = [5]', f'un solo elemento: deve uscire <b style="font-family:{MONO}">s = 5, c = 1</b>')}
  {riga(f'a = [{MENO}3, {MENO}8]', f'nessun positivo: deve uscire <b style="font-family:{MONO}">s = 0, c = 0</b>')}
  {riga('N = 0', f'array vuoto: il ciclo non parte, <b style="font-family:{MONO}">s = 0, c = 0</b>', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G33_story_1': lambda: carta('Dal nuovo post', f"Una colonna<br>per ogni<br>{hl('variabile')}",
                                 testo_muto("E una riga per ogni giro del ciclo. Così vedi il punto esatto in cui il codice sbaglia.", 40)
                                 + tabella(INTEST, RIGHE_PIENE, LARG, 36, 96, 50, "22px 34px 16px"), size=112),
    'G33_story_2': lambda: carta('Consiglio pratico', f"Prova i casi<br>{hl('limite')}",
                                 testo_muto("Dopo l'esempio normale, rifai la tabella con i dati scomodi. Per la somma dei positivi:", 40)
                                 + casi_limite(), size=116),
    'G33_story_3': lambda: blu("Informatica per l'ingegneria", f"Bloccato su<br>un {hl('esercizio')}?",
                               "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=116),
}


def posts():
    return [(n, h, PW, PH) for n, h in c33()]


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
