# Post e stories del 6/12/2026 (C20, G20): Metodo Poli · Rifare un esercizio sbagliato in 4 mosse.
# 6 dicembre, San Nicola: tono leggero (nella caption e nella prima story).
# Vale per Analisi 1 e Informatica per l'ingegneria. Niente esonero di Informatica (non c'è),
# niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import mossa, testo_muto, tessera

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl


# ------------------------------------------------ C20 · un'immagine, come il C8
def c20():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo Poli</span>
  <div class="display" style="font-size:88px;margin-top:30px">Rifare un esercizio<br>sbagliato in {hl('4 mosse')}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px">
    {mossa(1, 'Trova il punto', 'il passaggio sbagliato', 'pin')}
    {mossa(2, 'Capisci perché', 'conto, regola o metodo?', 'help')}
    {mossa(3, 'Rifallo da zero', 'senza la soluzione', 'move')}
    {mossa(4, 'Riprova', 'dopo qualche giorno', 'calendar')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {icon('book', 50, HL, 2.4)}
    <div style="font-weight:800;font-size:36px">Tieni un quaderno degli errori</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
# 1 riprende un consiglio del post, 2 consiglio pratico sullo stesso tema, 3 invito a prenotare
STORIES = {
    'G20_story_1': lambda: carta('Buon San Nicola', f"Un esercizio<br>da rifare {hl('oggi')}",
                                 scheda("prendi un esercizio che ti è venuto sbagliato, trova il punto in cui si è rotto il ragionamento e rifallo da zero, senza la soluzione.", 56)
                                 + testo_muto("Le 4 mosse sono nel nuovo post.")
                                 + tessera(icon('move', 150, '#fff', 1.8), 80), size=112),
    'G20_story_2': lambda: carta('La regola dei due tentativi', f"Bloccato?<br>Riprova {hl('due volte')}",
                                 scheda("se ti fermi, riprova una seconda volta. Al secondo vuoto apri la soluzione solo fino al passaggio che ti manca, poi chiudila e vai avanti da solo.", 56)
                                 + tessera(icon('help', 150, '#fff', 1.8), 110), size=112),
    'G20_story_3': lambda: blu('Analisi 1 · Informatica', f"Lo stesso errore<br>torna {hl('sempre')}?",
                               "Prenota un tutor che l'esame l'ha già passato e capisci da dove nasce.", url_pill(1250), size=112),
}


def posts():
    return [("C20_errore", c20(), PW, PH)]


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
