# Post e stories dell'1/1/2027 (C44, G44): Informatica per l'ingegneria · Il conto alla rovescia in pseudocodice.
# Capodanno: tono leggero, un'immagine come C36, C37 e C43. Resta sulla prima materia prioritaria
# (Informatica per l'ingegneria) con un ciclo: solo pseudocodice come in C18, C27, C33 e C40
# (← assegna, = confronta), nessuna sintassi di un linguaggio preciso.
#   i ← 10
#   mentre i ≥ 1:
#       scrivi i
#       i ← i − 1
#   scrivi "Buon anno!"
# Scrive 10 9 8 7 6 5 4 3 2 1 e poi «Buon anno!»: il ciclo gira 10 volte (10 − 1 + 1).
# Errori (ricontrollati due volte, anche eseguendoli):
#   1. mentre i > 1   → scrive 10 … 2: con i = 1 la condizione è falsa, l'1 non arriva mai (9 giri)
#   2. senza i ← i − 1 → i resta 10: il ciclo non finisce mai e «Buon anno!» non arriva
#   3. i ← i − 1 prima di scrivi i → scrive 9 … 0 (10 giri, ma valori spostati di uno)
# Story 2: quanti giri fa un ciclo? ultimo − primo + 1 (da 10 a 1: 10 giri; da 0 a N − 1: N giri).
# Niente esonero (Informatica non lo ha), niente date di appelli, niente prezzi, niente nomi di tutor,
# nessuna promessa sulla disponibilità dei tutor durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import testo_muto
from build_c27 import segno, MONO, ROSSO
from build_c43 import STELLA

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
MENO = "−"
CHIAVI = ("mentre", "scrivi")

CODICE = [
    (0, "i ← 10"),
    (0, "mentre i ≥ 1:"),
    (1, "scrivi i"),
    (1, f"i ← i {MENO} 1"),
    (0, 'scrivi "Buon anno!"'),
]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kw(t):
    """Pseudocodice: la parola chiave iniziale in blu, la stringa in grigio."""
    p = t.split(" ", 1)
    if p[0] in CHIAVI:
        resto = esc(p[1]) if len(p) > 1 else ""
        if resto.startswith('"'):
            resto = f'<span style="color:{MUTED}">{resto}</span>'
        return f'<span style="color:{BLUE}">{p[0]}</span> {resto}'
    return esc(t)


def pseudo(righe, size=31, lh=1.62, segna=None):
    out = ""
    for n, (ind, t) in enumerate(righe):
        evid = f"background:{HL};border-radius:10px;margin-left:-10px;padding-right:10px;" if segna == n else ""
        out += f'<div style="padding-left:{ind * 56 + (10 if segna == n else 0)}px;white-space:nowrap;{evid}">{kw(t)}</div>'
    return f'<div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:{lh};color:{INK}">{out}</div>'


def uscita(size=33, cella=60, gap=10):
    """Quello che scrive il ciclo: 10 … 1 in due file, poi «Buon anno!»."""
    def c(n):
        return f'<div style="width:{cella}px;height:{cella}px;border-radius:16px;background:{SKY};color:{BLUE};display:flex;align-items:center;justify-content:center;font-family:{MONO};font-weight:700;font-size:{size}px">{n}</div>'
    fila1 = "".join(c(n) for n in range(10, 5, -1))
    fila2 = "".join(c(n) for n in range(5, 0, -1))
    return f"""<div style="display:flex;flex-direction:column;gap:{gap}px">
  <div style="display:flex;gap:{gap}px">{fila1}</div>
  <div style="display:flex;gap:{gap}px">{fila2}</div>
  <div style="height:{cella}px;border-radius:16px;background:{HL};color:{INK};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:{size - 4}px">Buon anno!</div>
</div>"""


def errore(codice, effetto, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:26px;padding:12px 0;{bordo}">
  {segno(False, 50)}
  <div>
    <div style="font-weight:600;font-size:28px;color:{MUTED};white-space:nowrap">{codice}</div>
    <div style="font-weight:700;font-size:27px;color:{ROSSO};margin-top:6px;white-space:nowrap">→ {effetto}</div>
  </div>
</div>"""


def m(t, colore=INK):
    return f'<span style="font-family:{MONO};font-weight:700;color:{colore}">{kw(t)}</span>'


ETI = f"font-weight:800;font-size:22px;letter-spacing:.14em;color:{BLUE}"


# ------------------------------------------------ C44 · un'immagine
def c44():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:186px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica · Buon anno</span>
  <div class="display" style="font-size:80px;line-height:1.1;margin-top:24px">Il conto alla rovescia<br>in {hl('pseudocodice')}</div>
  <div class="card" style="margin-top:28px;padding:24px 36px;display:flex;gap:30px;align-items:flex-start">
    <div style="flex:1">
      <div style="{ETI}">IL CICLO</div>
      <div style="margin-top:12px">{pseudo(CODICE)}</div>
    </div>
    <div style="flex:none;width:3px;align-self:stretch;background:#DCE6FA"></div>
    <div style="flex:none">
      <div style="{ETI}">SCRIVE</div>
      <div style="margin-top:14px">{uscita()}</div>
    </div>
  </div>
  <div style="margin-top:24px;{ETI}">3 ERRORI CHE LO ROVINANO</div>
  <div class="card" style="margin-top:12px;padding:4px 36px">
    {errore(m('mentre i > 1:'), "si ferma a 2: l'1 non arriva mai")}
    {errore(f'manca {m(f"i ← i {MENO} 1")}', 'i resta 10: il ciclo non finisce più')}
    {errore(f'{m(f"i ← i {MENO} 1")} prima di {m("scrivi i")}', 'scrive da 9 a 0', True)}
  </div>
  <div style="margin-top:20px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:18px 34px">
    {STELLA}
    <div style="font-weight:800;font-size:33px">Buon anno da Ripeti al Poliba!</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
def codice_story(top=50):
    return f"""<div class="card" style="margin-top:{top}px;padding:40px 52px">
  {pseudo(CODICE, 44, 1.6)}
</div>"""


def giri_story(top=50):
    def r(da, a, calcolo, giri, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="padding:28px 0;{bordo}">
  <div style="font-weight:700;font-size:36px;color:{MUTED}">da <b style="font-family:{MONO};color:{INK}">{da}</b> a <b style="font-family:{MONO};color:{INK}">{a}</b></div>
  <div style="display:flex;align-items:baseline;gap:22px;margin-top:8px">
    <div style="font-family:{MONO};font-weight:700;font-size:44px;color:{INK};white-space:nowrap">{calcolo}</div>
    <div style="font-family:'InterD';font-weight:900;font-size:48px;color:{BLUE};white-space:nowrap">= {giri}</div>
  </div>
</div>"""
    return f"""<div class="card" style="margin-top:{top}px;padding:14px 50px">
  <div style="font-weight:800;font-size:27px;letter-spacing:.14em;color:{BLUE};padding-top:26px">ULTIMO {MENO} PRIMO + 1</div>
  {r('10', '1', f'10 {MENO} 1 + 1', '10 giri')}
  {r('0', f'N {MENO} 1', f'(N {MENO} 1) {MENO} 0 + 1', 'N giri', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G44_story_1': lambda: carta('Buon anno', f"Il conto alla<br>{hl('rovescia')}",
                                 codice_story()
                                 + testo_muto("Sembra facile, ma 3 errori lo rovinano. Li trovi nel post di oggi.", 46),
                                 size=116),
    'G44_story_2': lambda: carta('Consiglio pratico', f"Quanti giri<br>fa il {hl('ciclo')}?",
                                 giri_story()
                                 + testo_muto("Poi controlla il primo e l'ultimo valore: qui 10 e 1, non 9 e 0.", 44),
                                 size=116),
    'G44_story_3': lambda: blu("Informatica per l'ingegneria", f"Un ciclo che<br>non si {hl('ferma')}?",
                               "Quando riparti, portalo a un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                               url_pill(1330), size=112),
}


def posts():
    return [("C44_capodanno", c44(), PW, PH)]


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
