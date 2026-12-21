# Post e stories del 24/12/2026 (C36, G36): Metodo Poli · 4 righe prima di chiudere i libri.
# Vigilia di Natale: tono leggero. Post di metodo della settimana, segue C26 (piano leggero per le feste)
# senza ripeterlo: qui si parla del foglio da scrivere PRIMA di staccare, per ripartire senza decidere niente.
# Esempio su Analisi 1; vale anche per Fisica 1 e Informatica per l'ingegneria.
# Niente date di appelli, niente prezzi, niente nomi di tutor, nessuna promessa sulla disponibilità dei tutor
# durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import elenco, testo_muto
from build_c27 import segno

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl

REGALO = f"""<svg width="54" height="54" viewBox="0 0 24 24" fill="none" stroke="{HL}" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="8" width="17" height="4.2" rx="1.2"/><path d="M5 12.2V20.5h14v-8.3M12 8v12.5"/><path d="M12 8C9 8 7.2 6.900 7.200 5.300 7.200 4 8.200 3.300 9.200 3.300 11 3.300 12 5.500 12 8zM12 8c3 0 4.800-1.100 4.800-2.700 0-1.300-1-2-2-2C13 3.300 12 5.500 12 8z"/></svg>"""


# ------------------------------------------------ C36 · un'immagine: il foglio con le 4 righe
def riga_foglio(n, etichetta, esempio, ultimo=False):
    bordo = "" if ultimo else "border-bottom:3px solid #DCE6FA;"
    return f"""<div style="display:flex;align-items:center;gap:32px;padding:22px 0 23px;{bordo}">
  <div class="display" style="flex:none;width:84px;height:84px;border-radius:26px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:50px">{n}</div>
  <div style="flex:1">
    <div style="font-family:'InterD';font-weight:900;font-size:42px;letter-spacing:-0.02em;color:{INK}">{etichetta}</div>
    <div style="font-weight:600;font-size:31px;color:{MUTED};margin-top:7px;white-space:nowrap">{esempio}</div>
  </div>
</div>"""


def c36():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo Poli · Vigilia di Natale</span>
  <div class="display" style="font-size:88px;line-height:1.1;margin-top:26px">Scrivi 4 righe,<br>poi {hl('chiudi i libri')}</div>
  <div class="card" style="margin-top:40px;padding:30px 46px 10px">
    <div style="font-weight:800;font-size:26px;letter-spacing:.14em;color:{BLUE};padding-bottom:6px">IL TUO FOGLIO · ESEMPIO DI ANALISI 1</div>
    {riga_foglio(1, 'Fin dove sei arrivato', '«Studio di funzione, asintoti compresi»')}
    {riga_foglio(2, 'Cosa non torna', '«Per parti: quale funzione derivo?»')}
    {riga_foglio(3, 'Il prossimo esercizio', '«Uno solo: il primo integrale per parti»')}
    {riga_foglio(4, 'Quando riparti', '«Lunedì mattina, alle 9:30»', True)}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {REGALO}
    <div style="font-weight:800;font-size:36px">Fatto? Ora stacca. Buona Vigilia!</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
def dubbio(materia, vago, preciso, top):
    return f"""<div class="card" style="margin-top:{top}px;padding:34px 44px 38px">
  <div style="font-weight:800;font-size:27px;letter-spacing:.14em;color:{BLUE}">{materia}</div>
  <div style="display:flex;align-items:center;gap:26px;margin-top:22px">{segno(False, 62)}<div style="font-weight:600;font-size:40px;line-height:1.25;color:{MUTED}">{vago}</div></div>
  <div style="display:flex;align-items:center;gap:26px;margin-top:24px">{segno(True, 62)}<div style="font-weight:800;font-size:42px;line-height:1.25;color:{INK}">{preciso}</div></div>
</div>"""


# 1 riprende il post, 2 consiglio pratico (il dubbio preciso), 3 invito a prenotare
STORIES = {
    'G36_story_1': lambda: carta('Vigilia di Natale', f"4 righe, poi<br>{hl('stacca')}",
                                 elenco(['Fin dove sei arrivato', 'Cosa non torna', 'Il prossimo esercizio', 'Quando riparti'],
                                        "Quando riapri il quaderno sai già da dove iniziare. L'esempio è nel nuovo post."), size=124),
    'G36_story_2': lambda: carta('Consiglio pratico', f"Scrivi il dubbio<br>{hl('preciso')}",
                                 dubbio('ANALISI 1', '«Non ho capito gli integrali»', '«Per parti: quale funzione derivo?»', 50)
                                 + dubbio('FISICA 1', '«Non mi vengono le forze»', '«Piano inclinato: seno o coseno?»', 30)
                                 + testo_muto("Un dubbio preciso si chiarisce prima.", 40), size=112),
    'G36_story_3': lambda: blu('Informatica · Analisi 1 · Fisica 1', f"Un dubbio resta<br>sul {hl('foglio')}?",
                               "Portalo a un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=112),
}


def posts():
    return [("C36_vigilia", c36(), PW, PH)]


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
