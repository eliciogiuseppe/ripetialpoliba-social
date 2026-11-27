# Post e stories dal 28/11 al 1/12/2026 (C13–C15, G13–G15). L'esonero è solo di Analisi 1 (27/11).: nuovo piano editoriale
# deciso il 27/11 sera. Materie prioritarie: Informatica per l'ingegneria, poi Analisi 1, poi Fisica 1.
# Il programma di Informatica per l'ingegneria cambia da docente a docente (anche il linguaggio):
# solo concetti validi per ogni corso di programmazione, niente sintassi di un linguaggio preciso.
# Solo fatti verificati sul sito: lezioni individuali, online o in presenza, pagamento in contanti.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe, step
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda, riga_stadio
from build_g6_g12 import (LENTE, nota, riga, fai_cosi, cta_blu, fumetto, lente_blocchi, lente_metodo,
                          lente_esercizio, elenco, testo_muto, tessera)

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl

CODICE = f'''<svg width="210" height="210" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M33 28 L13 50 L33 72" stroke="#fff" stroke-width="8"/>
<path d="M67 28 L87 50 L67 72" stroke="#fff" stroke-width="8"/>
<path d="M57 20 L43 80" stroke="{HL}" stroke-width="8"/></svg>'''

CICLO = f'''<svg width="210" height="210" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M78 50a28 28 0 1 1-8.2-19.8" stroke="#fff" stroke-width="8"/>
<path d="M72 14v17H55" stroke="#fff" stroke-width="8"/>
<circle cx="50" cy="50" r="7" fill="{HL}"/></svg>'''


# ------------------------------------------------ C13 · Informatica per l'ingegneria sotto la lente
def info_cover():
    inner = f"""{top_bar('1/6', 'blue')}
<div style="position:absolute;right:-60px;bottom:-90px;opacity:.14;transform:rotate(-8deg)">{LENTE.format(s=640)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-blue" style="align-self:flex-start">Materia sotto la lente</span>
  <div class="display" style="font-size:132px;margin-top:50px">{hl('Informatica')}</div>
  <div class="display" style="font-size:70px;margin-top:14px;color:rgba(255,255,255,.92)">per l'ingegneria</div>
  <div class="body" style="margin-top:56px;max-width:860px;color:rgba(255,255,255,.92)">Nel post:</div>
  <div style="margin-top:34px;display:flex;flex-direction:column;gap:18px;font-weight:800;font-size:42px;color:#fff">
    <div>→ Gli argomenti chiave</div><div>→ Dove ci si blocca</div><div>→ Come prepararla</div></div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe()}</div>"""
    return page(inner, PW, PH, "blue-grid")


def info_argomenti():
    argomenti = ["Rappresentazione dei dati", "Algoritmi e diagrammi di flusso", "Condizioni e cicli", "Array e funzioni"]
    righe = "".join(riga('book', a, last=(i == len(argomenti) - 1)) for i, a in enumerate(argomenti))
    inner = f"""{top_bar('2/6', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Gli argomenti chiave</span>
  <div class="display" style="font-size:96px;margin-top:36px">Cosa c'è in<br>{hl('Informatica')}</div>
  <div class="card" style="margin-top:44px;padding:8px 48px">{righe}</div>
  {nota("Programma e linguaggio cambiano da corso a corso: controlla quelli del tuo docente.")}
</div>"""
    return page(inner, PW, PH, "paper")


def c13():
    return [
        ("C13_informatica_1", info_cover()),
        ("C13_informatica_2", info_argomenti()),
        ("C13_informatica_3", lente_blocchi(["«Perché questo ciclo non finisce?»", "«Compila, ma il risultato è sbagliato.»", "«Da dove parto a scrivere?»"])),
        ("C13_informatica_4", lente_metodo(["Prima l'algoritmo a parole, poi il codice", "Scrivi codice ogni giorno, anche poco", "Prova i casi limite: zero, negativi, un solo elemento"])),
        ("C13_informatica_5", lente_esercizio("Segui il codice", "a mano",
                                              "Capire cosa fa un programma riga per riga è il modo più rapido per trovare gli errori.",
                                              "Prendi un esercizio svolto. Fai una tabella con una colonna per ogni variabile e aggiorna i valori a ogni riga. Poi confronta con l'esecuzione.")),
        ("C13_informatica_6", cta_blu('6/6', "Prima dell'appello", f"Informatica<br>non {hl('torna')}?",
                                      "Prenota un tutor che l'ha già passata. Lezioni individuali, online o in presenza.",
                                      "Mandalo a chi la deve dare")),
    ]


# ------------------------------------------------ C14 · Esonero fatto. E adesso?
def eso_cover():
    inner = f"""{top_bar('1/6', 'blue')}
<div style="position:absolute;right:-70px;bottom:-80px;opacity:.13;transform:rotate(-10deg)">{icon('calendar', 640, '#FFFFFF', 1.6)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-blue" style="align-self:flex-start">Esonero di Analisi 1</span>
  <div class="display" style="font-size:132px;margin-top:50px">Esonero fatto.<br>E {hl('adesso')}?</div>
  <div class="body" style="margin-top:56px;max-width:860px;color:rgba(255,255,255,.92)">Mentre aspetti il voto, ecco come usare questi giorni.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe()}</div>"""
    return page(inner, PW, PH, "blue-grid")


def eso_passo(n, pill, pre, key, perche, cosa, etichetta="FAI COSÌ"):
    inner = f"""{top_bar(f'{n}/6', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  <div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{n - 1}</div>
  </div>
  <div class="display" style="font-size:96px;margin-top:48px">{pre}<br>{hl(key)}</div>
  <div class="body" style="margin-top:44px;font-size:40px;color:#344054">{perche}</div>
  {fai_cosi(cosa, 60, etichetta)}
</div>"""
    return page(inner, PW, PH, "paper")


def c14():
    return [
        ("C14_esonero_1", eso_cover()),
        ("C14_esonero_2", eso_passo(2, 'Subito', 'Scrivi dove ti', 'sei bloccato',
                                    "Tra qualche giorno non te lo ricorderai più.",
                                    "Annota quali esercizi c'erano e in quale passaggio ti sei fermato. È la tua lista di ripasso.")),
        ("C14_esonero_3", eso_passo(3, 'Se è andato bene', 'Non', 'mollare adesso',
                                    "Quello che hai capito per l'esonero ti serve anche dopo.",
                                    "Ripassa ogni tanto quello che sai già, così non lo perdi, e porta avanti il resto del programma.")),
        ("C14_esonero_4", eso_passo(4, 'Se non è andato come volevi', 'Non è un', 'verdetto',
                                    "Un esonero storto ti dice dove lavorare. L'appello è un'altra occasione.",
                                    "Riparti dai punti in cui ti sei bloccato e fai esercizi solo su quelli, finché ti vengono da soli.")),
        ("C14_esonero_5", eso_passo(5, 'Quando esce il voto', 'Guarda la', 'correzione',
                                    "Capire l'errore vale più del voto.",
                                    "Se c'è la visione della prova, vai. Segna ogni errore e rifai quell'esercizio a casa.")),
        ("C14_esonero_6", cta_blu('6/6', 'Esonero di Analisi 1', f"Riparti con<br>un {hl('tutor')}",
                                  "Prenota una lezione con chi Analisi 1 l'ha già passata. Individuale, online o in presenza.",
                                  "Mandalo a chi ha fatto l'esonero con te")),
    ]


# ------------------------------------------------ C15 · Informatica: 5 errori che costano punti
ERRORI_INFO = [
    ("Scrivere codice", "troppo presto", "Se non hai chiaro cosa deve fare il programma, il codice si complica a ogni riga.",
     "Prima descrivi l'algoritmo a parole o con un diagramma di flusso. Poi traducilo in codice."),
    ("Il ciclo che sbaglia", "di uno", "È l'errore più comune: un giro in più o uno in meno.",
     "Controlla il primo e l'ultimo giro del ciclo: l'indice parte e arriva dove deve?"),
    ("Variabili", "non inizializzate", "Somme e contatori devono partire da un valore preciso.",
     "Prima del ciclo scrivi sempre il valore di partenza: 0 per una somma, 1 per un prodotto."),
    ("Confondere", "= e ==", "Uno assegna un valore, l'altro confronta due valori.",
     "Nelle condizioni rileggi ogni uguale: stai confrontando o stai assegnando?"),
    ("Non provare i", "casi limite", "Un programma che funziona con l'esempio della traccia può sbagliare con altri dati.",
     "Provalo con zero, con numeri negativi e con un solo elemento, prima di consegnare."),
]


def info_err_cover():
    inner = f"""{top_bar('1/7', 'paper')}
<div class="display" style="position:absolute;right:40px;bottom:-60px;font-size:760px;color:transparent;-webkit-text-stroke:6px {SKY};line-height:1">5</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:116px;margin-top:40px">5 errori che<br>costano {hl('punti')}</div>
  <div class="body" style="margin-top:40px;color:{MUTED}">Valgono in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def info_err(i):
    pre, key, why, fix = ERRORI_INFO[i]
    inner = f"""{top_bar(f'{i + 2}/7', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  <div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">Errore {i + 1} di 5</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{i + 1}</div>
  </div>
  <div class="display" style="font-size:96px;margin-top:48px">{pre}<br>{hl(key)}</div>
  <div class="body" style="margin-top:44px;font-size:40px;color:#344054">{why}</div>
  {fai_cosi(fix, 64)}
</div>"""
    return page(inner, PW, PH, "paper")


def c15():
    jobs = [("C15_errori_1", info_err_cover())]
    jobs += [(f"C15_errori_{i + 2}", info_err(i)) for i in range(5)]
    jobs.append(("C15_errori_7", cta_blu('7/7', "Prima dell'appello", f"Il codice<br>non {hl('torna')}?",
                                         "Prenota un tutor di Informatica che l'esame l'ha già passato.",
                                         "Mandalo a chi la deve dare")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
STORIES = {
    # 28/11 · C13 Informatica
    'G13_story_1': lambda: carta('Materia sotto la lente', f"Informatica:<br>il codice<br>a {hl('mano')}", testo_muto("Segui le variabili riga per riga: è così che trovi gli errori. Nel nuovo post trovi come prepararla.") + tessera(CODICE), size=112),
    'G13_story_2': lambda: carta('Errore tipico', f"Il ciclo che<br>{hl('non finisce')}", scheda("controlla che dentro il ciclo qualcosa cambi la condizione, così prima o poi diventa falsa.", 56) + tessera(CICLO, 90), size=116),
    'G13_story_3': lambda: blu("Prima dell'appello", f"Informatica<br>non {hl('torna')}?", "Prenota un tutor che l'ha già passata.", url_pill(1180), size=124),
    # 30/11 · C14 Esonero
    'G14_story_1': lambda: carta('Esonero fatto?', f"Scrivi dove ti<br>sei {hl('bloccato')}", scheda("annota quali esercizi c'erano e in quale passaggio ti sei fermato, finché te lo ricordi. È la tua lista di ripasso.", 56) + tessera(icon('book', 150, '#fff', 1.8), 90), size=108),
    'G14_story_2': lambda: carta('Mentre aspetti il voto', f"Tre cose<br>da {hl('fare')}", elenco(['Rifai gli esercizi in cui ti sei bloccato', 'Porta avanti il resto del programma', "Se c'è la visione della prova, vai"], "Il resto è nel nuovo post."), size=116),
    'G14_story_3': lambda: blu('Esonero di Analisi 1', f"Riparti con<br>un {hl('tutor')}", "Prenota un tutor che Analisi 1 l'ha già passata.", url_pill(1180), size=124),
    # 1/12 · C15 Informatica, 5 errori
    'G15_story_1': lambda: carta('Errore n. 2', f"Il ciclo sbaglia<br>di {hl('uno')}", scheda("controlla il primo e l'ultimo giro: l'indice parte e arriva dove deve?", 56) + tessera(CICLO, 90), size=112),
    'G15_story_2': lambda: carta('Prima di consegnare', f"Il controllo<br>{hl('finale')}", elenco(['Variabili inizializzate', "Cicli controllati al primo e all'ultimo giro", 'Provato con zero, negativi e un solo elemento'], "Gli altri errori sono nel nuovo post."), size=116),
    'G15_story_3': lambda: blu('Informatica per l\'ingegneria', f"Il codice<br>non {hl('torna')}?", "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c13() + c14() + c15()]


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
