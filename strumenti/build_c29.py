# Post e stories del 16/12/2026 (C29, G29): Prenota prima delle feste.
# Post "come funziona" per le materie prioritarie (Informatica per l'ingegneria, Analisi 1, Fisica 1).
# Solo fatti verificati: prenoti in 3 passaggi (materia, giorno e orario, email), chat con il tutor
# anche per i file, online o in presenza (luogo scelto dal tutor), lezione individuale, contanti,
# lezione spostabile. Nessuna promessa sulla disponibilità dei tutor durante le feste (da verificare
# con il titolare): si parla solo di prenotare adesso, prima che inizino.
# Niente date di appelli, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import elenco, tessera
from build_c22 import ic, mossa_x

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl


# ------------------------------------------------ C29 · un'immagine, come C11 e C26
def c29():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica · Analisi 1 · Fisica 1</span>
  <div class="display" style="font-size:88px;margin-top:30px">Prenota {hl('prima')}<br>delle feste</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px">
    {mossa_x(1, 'In 3 passaggi', 'materia, giorno e orario, email', 'calendar')}
    {mossa_x(2, 'I tuoi dubbi', 'in chat al tutor, anche come file', 'chat')}
    {mossa_x(3, 'Online', 'o in presenza, nel luogo scelto dal tutor', 'laptop')}
    {mossa_x(4, 'In contanti', 'paghi così, e la lezione si può spostare', 'cash')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {ic('user', 50, HL, 2.4)}
    <div style="font-weight:800;font-size:36px">Lezione individuale, solo per te</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
# 1 perché prenotare adesso (riprende il post), 2 consiglio pratico: preparare la lezione, 3 invito a prenotare
STORIES = {
    'G29_story_1': lambda: carta('Prima delle feste', f"Perché<br>{hl('adesso')}?",
                                 elenco(['Il dubbio lo chiarisci ora', 'Alle feste studi con un piano', 'Nei giorni liberi stacchi davvero'],
                                        "Come si prenota te lo spiega il nuovo post."), size=124),
    'G29_story_2': lambda: carta('Consiglio pratico', f"Prepara la<br>{hl('lezione')}",
                                 scheda("prima della lezione scrivi al tutor in chat l'esercizio, i tuoi passaggi (anche quelli sbagliati) e il punto in cui ti blocchi. Puoi mandarli anche come file.", 56)
                                 + tessera(icon('chat', 150, '#fff', 1.8), 90), size=116),
    'G29_story_3': lambda: blu('Informatica · Analisi 1 · Fisica 1', f"Prenota {hl('prima')}<br>delle feste",
                               "Lezioni individuali, online o in presenza, con un tutor che l'esame l'ha già passato.", url_pill(1250), size=120),
}


def posts():
    return [("C29_prima_feste", c29(), PW, PH)]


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
