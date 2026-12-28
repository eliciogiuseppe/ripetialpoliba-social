# Post e stories del 31/12/2026 (C43, G43): Metodo Poli · Il semaforo degli argomenti.
# Ultimo giorno dell'anno: tono leggero. Apre la settimana 31/12–6/1 con il post di metodo
# (un'immagine come C8, C20, C26 e C36), senza ripetere C26 (piano leggero) né C36 (4 righe prima di staccare):
# qui si fa il punto sul programma, un colore per argomento, deciso con un esercizio e non a sensazione.
#   rosso  = non sai da dove partire          → si riparte da qui, un argomento alla volta
#   giallo = ci arrivi guardando gli appunti  → rifai l'esercizio senza guardare
#   verde  = lo rifai da solo, senza appunti  → un esercizio ogni tanto per non perderlo
# Esempio su Informatica per l'ingegneria (solo concetti validi per ogni corso: condizioni, cicli, array, funzioni);
# vale anche per Analisi 1 e Fisica 1. Riprende la regola dei due tentativi (stories di C8 e C20).
# Niente date di appelli, niente prezzi, niente nomi di tutor, nessuna promessa sulla disponibilità
# dei tutor durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import testo_muto
from build_c27 import ROSSO

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl

VERDE = "#12B76A"
GIALLO = HL
LUCI = {'rosso': ROSSO, 'giallo': GIALLO, 'verde': VERDE}

STELLA = f"""<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="{HL}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8v4.4M12 16.8v4.4M2.8 12h4.4M16.8 12h4.4M5.5 5.5l3 3M15.5 15.5l3 3M18.5 5.5l-3 3M8.5 15.5l-3 3"/></svg>"""


def luce(colore, d=78):
    return f'<div style="flex:none;width:{d}px;height:{d}px;border-radius:50%;background:{LUCI[colore]};box-shadow:inset 0 -6px 0 rgba(0,0,0,.12)"></div>'


def semaforo(h=300):
    """Il semaforo stilizzato: tre luci in una cassa scura."""
    return f"""<svg width="{h * 0.42:.0f}" height="{h}" viewBox="0 0 84 200" xmlns="http://www.w3.org/2000/svg">
  <rect x="4" y="4" width="76" height="192" rx="26" fill="{INK}"/>
  <circle cx="42" cy="44" r="22" fill="{ROSSO}"/>
  <circle cx="42" cy="100" r="22" fill="{GIALLO}"/>
  <circle cx="42" cy="156" r="22" fill="{VERDE}"/>
</svg>"""


# ------------------------------------------------ C43 · un'immagine: il semaforo degli argomenti
def riga_luce(colore, nome, quando, cosa, ultimo=False):
    bordo = "" if ultimo else "border-bottom:3px solid #DCE6FA;"
    return f"""<div style="display:flex;align-items:center;gap:30px;padding:21px 0 22px;{bordo}">
  {luce(colore)}
  <div style="flex:1">
    <div style="font-family:'InterD';font-weight:900;font-size:40px;letter-spacing:-0.02em;color:{INK}">{nome} · <span style="font-family:'InterX';font-weight:700;font-size:34px;letter-spacing:0">{quando}</span></div>
    <div style="font-weight:700;font-size:30px;color:{BLUE};margin-top:7px;white-space:nowrap">→ {cosa}</div>
  </div>
</div>"""


def chip(colore, testo):
    return f"""<div style="display:inline-flex;align-items:center;gap:14px;background:#fff;border:3px solid #DCE6FA;border-radius:999px;padding:12px 24px 12px 16px">
  <div style="width:30px;height:30px;border-radius:50%;background:{LUCI[colore]}"></div>
  <span style="font-weight:800;font-size:29px;color:{INK}">{testo}</span></div>"""


def c43():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;right:84px;top:196px;transform:rotate(6deg)">{semaforo(250)}</div>
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo Poli · Ultimo dell'anno</span>
  <div class="display" style="font-size:88px;line-height:1.1;margin-top:26px">Il semaforo<br>degli {hl('argomenti')}</div>
  <div style="font-weight:600;font-size:31px;line-height:1.35;color:{MUTED};margin-top:18px">Un colore per ogni argomento del programma.<br>Lo decide un esercizio, <b style="color:{INK}">non la sensazione</b>.</div>
  <div class="card" style="margin-top:26px;padding:12px 46px 8px">
    {riga_luce('rosso', 'Rosso', 'non sai da dove partire', 'riparti da qui, un argomento alla volta')}
    {riga_luce('giallo', 'Giallo', 'ci arrivi con gli appunti', "rifai l'esercizio senza guardare")}
    {riga_luce('verde', 'Verde', 'lo rifai da solo', 'un esercizio ogni tanto, per non perderlo', True)}
  </div>
  <div style="margin-top:24px;font-weight:800;font-size:24px;letter-spacing:.14em;color:{BLUE}">ESEMPIO DI INFORMATICA PER L'INGEGNERIA</div>
  <div style="margin-top:14px;display:flex;gap:14px;flex-wrap:nowrap">
    {chip('verde', 'condizioni')}{chip('giallo', 'cicli')}{chip('giallo', 'array')}{chip('rosso', 'funzioni')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:22px 36px">
    {STELLA}
    <div style="font-weight:800;font-size:35px">Fatto? Ora festeggia. Buon anno!</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
def luci_story(top=50):
    def r(colore, nome, testo, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;gap:32px;padding:30px 0;{bordo}">
  {luce(colore, 92)}
  <div><div style="font-family:'InterD';font-weight:900;font-size:50px;color:{INK}">{nome}</div>
  <div style="font-weight:600;font-size:38px;line-height:1.3;color:#344054;margin-top:4px">{testo}</div></div></div>"""
    return f"""<div class="card" style="margin-top:{top}px;padding:14px 48px">
  {r('rosso', 'Rosso', 'non sai da dove partire')}
  {r('giallo', 'Giallo', 'ci arrivi con gli appunti')}
  {r('verde', 'Verde', 'lo rifai da solo', True)}
</div>"""


def prova_story(top=50):
    def r(n, testo, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;gap:30px;padding:26px 0;{bordo}">
  <div style="flex:none;width:80px;height:80px;border-radius:24px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-family:'InterD';font-weight:900;font-size:44px">{n}</div>
  <div style="font-weight:700;font-size:39px;line-height:1.3;color:{INK}">{testo}</div></div>"""
    return f"""<div class="card" style="margin-top:{top}px;padding:12px 48px">
  <div style="font-weight:800;font-size:27px;letter-spacing:.14em;color:{BLUE};padding-top:26px">INFORMATICA · QUANDO È VERDE</div>
  {r(1, "Scrivi l'algoritmo da zero, senza guardare")}
  {r(2, 'Lo esegui a mano su un dato di prova')}
  {r(3, 'Regge anche un caso limite: array vuoto, un solo elemento', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G43_story_1': lambda: carta('Dal nuovo post', f"Il semaforo<br>degli {hl('argomenti')}",
                                 luci_story()
                                 + testo_muto("Un colore per argomento: quando riapri i libri sai da dove partire. L'esempio è nel nuovo post.", 46),
                                 size=116),
    'G43_story_2': lambda: carta('Consiglio pratico', f"Verde solo<br>se lo {hl('rifai')}",
                                 prova_story()
                                 + testo_muto("Se ti serve guardare gli appunti, è giallo.", 44),
                                 size=116),
    'G43_story_3': lambda: blu('Informatica · Analisi 1 · Fisica 1', f"Un rosso resta<br>{hl('rosso')}?",
                               "Dopo due tentativi, portalo a un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                               url_pill(1330), size=112),
}


def posts():
    return [("C43_semaforo", c43(), PW, PH)]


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
