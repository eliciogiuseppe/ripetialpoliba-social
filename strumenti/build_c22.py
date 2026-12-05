# Post e stories dell'8/12/2026 (C22, G22): Ponte dell'Immacolata · mezza giornata di Analisi 1.
# Festivo: tono leggero. Riprende i post della settimana (C19 limiti notevoli, C21 studio di funzione,
# C16 vecchi testi d'esame). Niente date di esoneri o appelli, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import mossa, elenco, tessera

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl

# icone in più, nello stesso tratto di brand.icon
EXTRA = {
    "pencil": '<path d="M4 20l1.2-4.6L16.6 4a2.1 2.1 0 0 1 3 3L8.2 18.4z"/><path d="M14.5 6.1l3 3"/><path d="M4 20l4.2-1.6"/>',
    "coffee": '<path d="M4 9h12v5.5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 10.5h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M8 3.5c0 1 .8 1.5.8 2.5M11.5 3.5c0 1 .8 1.5.8 2.5"/>',
    "sun": '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/>',
}


def ic(name, size=56, color="#fff", sw=2.2):
    if name in EXTRA:
        return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{EXTRA[name]}</svg>'
    return icon(name, size, color, sw)


def mossa_x(n, titolo, sub, nome):
    # come mossa(), ma accetta anche le icone di EXTRA
    return mossa(n, titolo, sub, 'book').replace(icon('book', 56, BLUE, 2.1), ic(nome, 56, BLUE, 2.1))


# ------------------------------------------------ C22 · un'immagine, come C8 e C20
def c22():
    inner = f"""{top_bar(None, 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Ponte dell'Immacolata</span>
  <div class="display" style="font-size:88px;margin-top:30px">Mezza giornata<br>di {hl('Analisi 1')}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:40px">
    {mossa_x(1, 'A memoria', 'limiti e derivate, poi controlla', 'book')}
    {mossa_x(2, 'Un esercizio', 'intero, da un vecchio testo d\'esame', 'pencil')}
    {mossa_x(3, 'Una pausa vera', 'lontano dal telefono', 'coffee')}
    {mossa_x(4, 'Segna i dubbi', 'da chiarire in settimana', 'pin')}
  </div>
  <div style="margin-top:24px;display:flex;align-items:center;gap:22px;background:{BLUE};color:#fff;border-radius:30px;padding:24px 36px">
    {ic('sun', 50, HL, 2.4)}
    <div style="font-weight:800;font-size:36px">Il pomeriggio? Goditi il ponte</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G22_story_1': lambda: carta("Ponte dell'Immacolata", f"Mezza giornata<br>di {hl('ripasso')}",
                                 elenco(['Limiti e derivate a memoria', 'Un esercizio intero', 'Una pausa vera', 'Segna i dubbi'],
                                        "Il piano di Analisi 1 è nel nuovo post. Il pomeriggio è tuo."), size=108),
    'G22_story_2': lambda: carta('La pausa giusta', f"Stacca<br>{hl('davvero')}",
                                 scheda("finito l'esercizio, stacca per qualche minuto lontano dal telefono: in piedi, due passi o un bicchiere d'acqua. Poi correggi con la testa più libera.", 56)
                                 + tessera(ic('coffee', 150, '#fff', 1.8), 90), size=124),
    'G22_story_3': lambda: blu('Domani si riparte', f"Dubbi di<br>{hl('Analisi 1')}?",
                               "Prenota per questa settimana un tutor che l'esame l'ha già passato.", url_pill(1250), size=124),
}


def posts():
    return [("C22_ponte", c22(), PW, PH)]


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
