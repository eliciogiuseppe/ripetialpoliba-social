# Post e stories del 3/1/2027 (C46, G46): come funziona · La simulazione d'esame, come chiederla.
# Domenica: post "come funziona" della settimana 31/12–6/1 (un'immagine come C11, C26 e C29),
# dopo C43 (metodo), C44 (Informatica) e C45 (Analisi 1). Riprende C43: i rossi sono diventati verdi?
# Mettiti alla prova.
# Solo fatti verificati nel codice del sito (src/app/page.js, 10/12/2026):
#   - in home c'è il riquadro «Assistenza e Servizi Extra» con il pulsante «Scrivi all'assistenza»;
#   - «Puoi chiedere anche simulazioni d'esame, revisione tesi e laboratori pratici»;
#   - scrivi il messaggio (es. «vorrei una simulazione d'esame per Analisi 1») e si apre una chat
#     diretta con l'amministratore: la risposta arriva in chat, nell'area personale;
#   - senza account bastano nome ed email: le credenziali provvisorie arrivano per email.
# Non si dice come si svolge la simulazione, quanto dura, chi la fa né quanto costa: non lo sappiamo.
# Niente date di appelli, niente prezzi, niente nomi di tutor, nessuna promessa sulla disponibilità.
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


# ------------------------------------------------ C46 · un'immagine, come C29
def c46():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Come funziona · Servizi extra</span>
  <div class="display" style="font-size:84px;line-height:1.1;margin-top:28px">Una simulazione<br>d'{hl('esame')}? Chiedila</div>
  <div style="font-weight:600;font-size:31px;line-height:1.35;color:{MUTED};margin-top:18px">I tuoi rossi sono verdi? <b style="color:{INK}">Mettiti alla prova</b>.</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:30px">
    {mossa_x(1, 'Dalla home', "«Scrivi all'assistenza»", 'link')}
    {mossa_x(2, 'Nella richiesta', 'materia e argomenti', 'pencil')}
    {mossa_x(3, 'Si apre una chat', "con l'amministratore", 'chat')}
    {mossa_x(4, 'La risposta', 'nella tua area personale', 'user')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {ic('cap', 50, HL, 2.4)}
    <div style="font-weight:800;font-size:36px">Senza account? Bastano nome ed email</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il post, 2 consiglio pratico sulla simulazione, 3 invito a prenotare
STORIES = {
    'G46_story_1': lambda: carta('Dal nuovo post', f"Una simulazione<br>d'{hl('esame')}",
                                 elenco(["Dalla home: «Scrivi all'assistenza»",
                                         'Scrivi la materia e gli argomenti da provare',
                                         "Si apre una chat con l'amministratore"],
                                        'Tutti i passaggi sono nel nuovo post.')
                                 + tessera(icon('chat', 150, '#fff', 1.8), 90), size=112),
    'G46_story_2': lambda: carta('Consiglio pratico', f"Trattala come<br>l'esame {hl('vero')}",
                                 scheda("tempo fissato, niente appunti e telefono lontano. Alla fine segna il punto preciso in cui ti sei bloccato: è da lì che riparti.", 56)
                                 + tessera(ic('pencil', 150, '#fff', 1.8), 90), size=116),
    'G46_story_3': lambda: blu('Informatica · Analisi 1 · Fisica 1', f"Un dubbio prima<br>della {hl('prova')}?",
                               "Chiariscilo con un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                               url_pill(1330), size=112),
}


def posts():
    return [("C46_simulazione", c46(), PW, PH)]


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
