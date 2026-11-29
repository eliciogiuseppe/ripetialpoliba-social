# Post e stories del 2/12/2026 (C16, G16): Metodo Poli · Come usare i vecchi testi d'esame.
# Esempi su Informatica per l'ingegneria e Analisi 1 (materie prioritarie dal 27/11).
# Informatica: solo concetti validi per ogni corso, niente sintassi di un linguaggio preciso.
# Nessuna data di appelli o esoneri, nessun dato inventato.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, elenco, tessera

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl

FOGLIO = f'''<svg width="200" height="200" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M26 10 H62 L78 26 V90 H26 Z" stroke="#fff" stroke-width="6"/>
<path d="M62 10 V26 H78" stroke="#fff" stroke-width="6"/>
<path d="M36 42 H68" stroke="{HL}" stroke-width="7"/>
<path d="M36 57 H68 M36 72 H56" stroke="#fff" stroke-width="6"/></svg>'''

CRONO = f'''<svg width="200" height="200" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<circle cx="50" cy="56" r="32" stroke="#fff" stroke-width="7"/>
<path d="M42 12 H58 M50 12 V24" stroke="#fff" stroke-width="7"/>
<path d="M50 56 L64 42" stroke="{HL}" stroke-width="7"/>
<circle cx="50" cy="56" r="5" fill="{HL}"/></svg>'''

PASSI = [
    ("Quando iniziare", "Sfogliali", "all'inizio",
     "Ti mostrano che tipo di esercizi ti aspettano e quali argomenti tornano più spesso.",
     "Prima di studiare guarda due o tre testi e segna gli argomenti che si ripetono. Sono la tua mappa."),
    ("Come usarli", "Risolvili senza", "la soluzione",
     "Leggere una soluzione sembra facile. Rifarla da solo è un'altra cosa.",
     "Copri la soluzione e prova fino in fondo. Guardala solo dopo e segna il passaggio in cui ti eri fermato."),
    ("Prima dell'appello", "Con il", "cronometro",
     "All'esame il tempo è poco: allenati anche a gestire quello.",
     "Quando conosci gli argomenti, fai un testo intero nel tempo della prova, senza appunti e senza telefono."),
    ("Esempio · Informatica", "Prima", "l'algoritmo",
     "Un esercizio di programmazione si sblocca dalla logica, non dalla sintassi.",
     "Scrivi l'algoritmo a parole o con un diagramma di flusso. Poi il codice, e provalo con i casi limite."),
    ("Esempio · Analisi 1", "Dividi gli esercizi", "per tipo",
     "Riconoscere il tipo di esercizio ti fa partire subito, senza perdere tempo.",
     "Raggruppa gli esercizi dei testi: limiti, studi di funzione, integrali. Per ogni tipo scrivi la scaletta dei passaggi."),
]


def cover():
    inner = f"""{top_bar('1/7', 'paper')}
<div style="position:absolute;right:-40px;bottom:-70px;opacity:.9;transform:rotate(-8deg)">
  <svg width="560" height="560" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M26 10 H62 L78 26 V90 H26 Z" stroke="{SKY}" stroke-width="3.2"/><path d="M62 10 V26 H78" stroke="{SKY}" stroke-width="3.2"/>
  <path d="M36 42 H68 M36 57 H68 M36 72 H56" stroke="{SKY}" stroke-width="3.2"/></svg></div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Metodo Poli</span>
  <div class="display" style="font-size:108px;margin-top:40px">Come usare<br>i vecchi<br>{hl("testi d'esame")}</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:820px">Leggerli non basta. Ecco come allenarti davvero, con esempi su Informatica e Analisi 1.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def passo(i):
    pill, pre, key, perche, cosa = PASSI[i]
    inner = f"""{top_bar(f'{i + 2}/7', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  <div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{i + 1}</div>
  </div>
  <div class="display" style="font-size:96px;margin-top:48px">{pre}<br>{hl(key)}</div>
  <div class="body" style="margin-top:44px;font-size:40px;color:#344054">{perche}</div>
  {fai_cosi(cosa, 60)}
</div>"""
    return page(inner, PW, PH, "paper")


def c16():
    jobs = [("C16_testi_1", cover())]
    jobs += [(f"C16_testi_{i + 2}", passo(i)) for i in range(5)]
    jobs.append(("C16_testi_7", cta_blu('7/7', "Prima dell'appello", f"Un esercizio<br>non {hl('torna')}?",
                                        "Rifallo con un tutor che quell'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                        "Mandalo a chi è in sessione con te")))
    return jobs


STORIES = {
    'G16_story_1': lambda: carta("Vecchi testi d'esame", "Sfogliali<br>" + hl("all'inizio"),
                                 scheda("prima di studiare guarda due o tre testi e segna gli argomenti che si ripetono. Sono la tua mappa.", 56)
                                 + tessera(FOGLIO, 90), size=116),
    'G16_story_2': lambda: carta('Prova cronometrata', f"Allenati con<br>il {hl('cronometro')}",
                                 elenco(['Un testo intero, nel tempo della prova', 'Senza appunti e senza telefono', 'Poi correggi e segna dove hai perso tempo'],
                                        "Gli altri consigli sono nel nuovo post: salvalo.") + tessera(CRONO, 70), size=112),
    'G16_story_3': lambda: blu("Vecchi testi d'esame", f"Un esercizio<br>non {hl('torna')}?",
                               "Prenota un tutor che quell'esame l'ha già passato.", url_pill(1180), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c16()]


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
