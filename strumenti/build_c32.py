# Post e stories del 20/12/2026 (C32, G32): una lezione di Fisica 1, come funziona.
# Completa la serie di C17 (Informatica) e C24 (Analisi 1) con la terza materia prioritaria.
# Solo fatti verificati: prenotazione in 3 passaggi (materia, giorno e orario, email),
# chat diretta con il tutor dall'area personale anche per mandare file, lezioni individuali,
# online o in presenza (luogo scelto dal tutor), pagamento in contanti, lezione spostabile.
# Niente prezzi, niente nomi di tutor, niente date di esoneri o appelli, nessuna promessa
# sulla disponibilità dei tutor durante le feste.
# Story 2, consiglio pratico di Fisica 1 (ricontrollato due volte):
#   1 km/h = 1000 m / 3600 s = 1/3,6 m/s  →  72 km/h = 20 m/s;  1 m = 100 cm;  1 kg = 1000 g;  1 min = 60 s.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe, step
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, riga, modo, testo_muto, tessera
from build_c24 import testa
from build_c28 import scena

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
MATERIA = "Fisica 1"


def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-60px;bottom:40px;opacity:.95">{scena(w=900, deco=True)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Come funziona</span>
  <div class="display" style="font-size:112px;margin-top:40px">Una lezione<br>di {hl(MATERIA)}</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:860px">{MATERIA} su Ripeti al Poliba: cosa succede dalla prenotazione alla lezione, passo per passo.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_prenoti():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(1, 'Prenotazione')}
  <div class="display" style="font-size:96px;margin-top:48px">Prenoti in<br>{hl('3 passaggi')}</div>
  <div style="display:flex;flex-direction:column;gap:26px;margin-top:52px">
    {step(1, f'Scegli {MATERIA}')}
    {step(2, 'Scegli giorno e orario')}
    {step(3, 'Conferma con la tua email')}
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def s_chat():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(2, 'Prima della lezione')}
  <div class="display" style="font-size:96px;margin-top:48px">Manda l'esercizio<br>in {hl('chat')}</div>
  <div class="body" style="margin-top:44px;font-size:40px;color:#344054">Dalla tua area personale scrivi al tutor nella chat diretta. Puoi mandargli il testo dell'esercizio e i tuoi passaggi, anche come file.</div>
  {fai_cosi("aggiungi il tuo diagramma delle forze e segna dove ti sei bloccato: le forze, gli assi, l'energia. Si parte da lì.", 56)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_dove():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(3, 'Dove')}
  <div class="display" style="font-size:96px;margin-top:48px">Online o in<br>{hl('presenza')}</div>
  <div style="display:flex;gap:24px;margin-top:44px">
    {modo('laptop', 'Online', 'ti colleghi da dove vuoi')}
    {modo('pin', 'In presenza', 'il luogo lo sceglie il tutor')}
  </div>
  {fai_cosi("in tutti e due i casi tieni pronti il testo, i tuoi passaggi (anche quelli sbagliati), un foglio bianco e la calcolatrice.", 32)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_durante():
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(4, 'Durante la lezione')}
  <div class="display" style="font-size:96px;margin-top:48px">Solo tu<br>e il {hl('tutor')}</div>
  <div class="body" style="margin-top:44px;font-size:40px;color:#344054">Le lezioni sono individuali: le domande le fai tu, al tuo ritmo.</div>
  {fai_cosi("porta il programma del tuo docente e i suoi esercizi: così lavorate su quello che c'è nel tuo corso.", 56)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_pratico():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(5, 'Le cose pratiche')}
  <div class="display" style="font-size:96px;margin-top:48px">Tutto {hl('chiaro')}</div>
  <div class="card" style="margin-top:48px;padding:8px 44px">
    {riga('user', 'Lezioni individuali', pad=18)}
    {riga('cash', 'Pagamento in contanti', pad=18)}
    {riga('chat', 'Chat con il tutor', 'anche per mandare file', pad=18)}
    {riga('move', 'Lezione spostabile', 'dalla tua area personale', pad=18)}
    {riga('link', 'Prenoti dal link in bio', last=True, pad=18)}
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def c32():
    jobs = [("C32_lezione_1", cover()), ("C32_lezione_2", s_prenoti()), ("C32_lezione_3", s_chat()),
            ("C32_lezione_4", s_dove()), ("C32_lezione_5", s_durante()), ("C32_lezione_6", s_pratico())]
    jobs.append(("C32_lezione_7", cta_blu(f'7/{TOT}', MATERIA, f"Prenota la<br>tua {hl('lezione')}",
                                          f"Con un tutor di {MATERIA} che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          f"Mandalo a chi deve dare {MATERIA}")))
    return jobs


# ------------------------------------------------ stories
def conv(da, a, op, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;justify-content:space-between;padding:24px 0;{bordo}">
  <div style="font-weight:800;font-size:46px;color:{INK}">{da} <span style="color:{BLUE}">→</span> {a}</div>
  <div style="flex:none;background:{SKY};color:{BLUE};font-family:'InterD';font-weight:900;font-size:44px;padding:10px 28px;border-radius:20px">{op}</div>
</div>"""


def tabella_si():
    return f"""<div class="card" style="margin-top:48px;padding:10px 48px">
  {conv('km/h', 'm/s', '÷ 3,6')}
  {conv('cm', 'm', '÷ 100')}
  {conv('g', 'kg', '÷ 1000')}
  {conv('min', 's', '× 60', ultimo=True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G32_story_1': lambda: carta(f'Lezione di {MATERIA}', f"Manda<br>l'esercizio<br>in {hl('chat')}",
                                 testo_muto("Dalla tua area personale scrivi al tutor e mandagli il testo, i tuoi passaggi e il diagramma delle forze, anche come file.")
                                 + tessera(icon('chat', 150, '#fff', 1.8), 90), size=118),
    'G32_story_2': lambda: carta('Consiglio pratico', f"Prima tutto<br>nel {hl('SI')}",
                                 testo_muto("Prima di sostituire i numeri, porta ogni dato nelle unità del Sistema Internazionale. Ad esempio 72 km/h sono 20 m/s.")
                                 + tabella_si()
                                 + scheda("alla fine controlla l'unità del risultato: una velocità in m/s, una forza in N.", 40),
                                 size=116),
    'G32_story_3': lambda: blu(MATERIA, f"Prenota la<br>tua {hl('lezione')}",
                               "Lezioni individuali con un tutor che l'esame l'ha già passato.", url_pill(1250), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c32()]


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
