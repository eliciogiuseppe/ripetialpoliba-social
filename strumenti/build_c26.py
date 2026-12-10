# Post e stories del 13/12/2026 (C26, G26): Metodo Poli · Feste con l'appello dopo: un piano leggero.
# Vale per le materie prioritarie (Informatica per l'ingegneria, Analisi 1, Fisica 1).
# Niente date di appelli (non le conosciamo), niente esonero di Informatica (non c'è),
# niente prezzi, niente nomi di tutor, nessuna promessa sulla disponibilità dei tutor durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import mossa, elenco, testo_muto, tessera
from build_c22 import ic, mossa_x

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl


# ------------------------------------------------ C26 · un'immagine, come C8, C20 e C22
def c26():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo Poli · Feste con l'appello dopo</span>
  <div class="display" style="font-size:88px;margin-top:30px">Il piano leggero<br>per le {hl('feste')}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px">
    {mossa_x(1, 'Scegli i giorni', 'quelli di studio e quelli liberi', 'calendar')}
    {mossa_x(2, 'La mattina', 'si studia, sempre alla stessa ora', 'sun')}
    {mossa_x(3, 'Un obiettivo', 'al giorno, scelto la sera prima', 'pin')}
    {mossa_x(4, "Prova d'esame", 'a fine feste, con il tempo', 'pencil')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {ic('coffee', 50, HL, 2.4)}
    <div style="font-weight:800;font-size:36px">Nei giorni di festa stacca davvero</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il post, 2 una regola per non perdere il ritmo, 3 invito a prenotare
STORIES = {
    'G26_story_1': lambda: carta('Feste e appello', f"Un piano<br>{hl('leggero')}",
                                 elenco(['Scegli i giorni di studio', 'Studia la mattina', 'Un obiettivo al giorno', "Una prova d'esame a fine feste"],
                                        "Il piano completo è nel nuovo post. Nei giorni di festa stacca davvero."), size=124),
    'G26_story_2': lambda: carta('Per non perdere il ritmo', f"Dopo una pausa<br>riparti {hl('così')}",
                                 scheda("il primo giorno dopo una pausa inizia con 10 minuti a memoria: scrivi le formule e i passaggi dell'ultimo argomento, poi controlla. Solo dopo passi al nuovo.", 56)
                                 + tessera(icon('move', 150, '#fff', 1.8), 90), size=112),
    'G26_story_3': lambda: blu('Informatica · Analisi 1 · Fisica 1', f"Un argomento<br>non {hl('torna')}?",
                               "Chiariscilo prima delle feste con un tutor che l'esame l'ha già passato.", url_pill(1250), size=124),
}


def posts():
    return [("C26_feste", c26(), PW, PH)]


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
