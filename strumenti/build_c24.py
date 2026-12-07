# Post e stories del 10/12/2026 (C24, G24): una lezione di Analisi 1, come funziona.
# Stessi fatti verificati di C17: prenotazione in 3 passaggi (materia, giorno e orario, email),
# chat diretta con il tutor dall'area personale anche per mandare file, lezioni individuali,
# online o in presenza (luogo scelto dal tutor), pagamento in contanti, lezione spostabile.
# Niente prezzi, niente nomi di tutor, niente date di esoneri o appelli.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe, step
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import fai_cosi, cta_blu, riga, modo, testo_muto, tessera

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7


def grafico(size, colore, punti=HL, asse=None):
    asse = asse or colore
    return f'''<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M12 86 H92 M18 92 V10" stroke="{asse}" stroke-width="3.2"/>
<path d="M22 78 C34 20, 44 18, 52 46 S 70 84, 88 22" stroke="{colore}" stroke-width="5"/>
<circle cx="39" cy="31" r="5" fill="{punti}"/><circle cx="64" cy="66" r="5" fill="{punti}"/></svg>'''


def testa(i, pill):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:190px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-60px;bottom:-70px;opacity:.95;transform:rotate(-6deg)">{grafico(600, '#B9D3FB', SKY, '#C9DDFB')}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Come funziona</span>
  <div class="display" style="font-size:112px;margin-top:40px">Una lezione<br>di {hl('Analisi 1')}</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:860px">Analisi 1 su Ripeti al Poliba: cosa succede dalla prenotazione alla lezione, passo per passo.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_prenoti():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(1, 'Prenotazione')}
  <div class="display" style="font-size:96px;margin-top:48px">Prenoti in<br>{hl('3 passaggi')}</div>
  <div style="display:flex;flex-direction:column;gap:26px;margin-top:52px">
    {step(1, 'Scegli Analisi 1')}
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
  {fai_cosi("segna il passaggio in cui ti sei bloccato: un limite, una derivata, lo studio del segno. Si parte da lì.", 56)}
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
  {fai_cosi("in tutti e due i casi tieni pronti il testo, i tuoi passaggi (anche quelli sbagliati) e un foglio bianco.", 32)}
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


def c24():
    jobs = [("C24_lezione_1", cover()), ("C24_lezione_2", s_prenoti()), ("C24_lezione_3", s_chat()),
            ("C24_lezione_4", s_dove()), ("C24_lezione_5", s_durante()), ("C24_lezione_6", s_pratico())]
    jobs.append(("C24_lezione_7", cta_blu(f'7/{TOT}', "Analisi 1", f"Prenota la<br>tua {hl('lezione')}",
                                          "Con un tutor di Analisi 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          "Mandalo a chi deve dare Analisi 1")))
    return jobs


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G24_story_1': lambda: carta('Lezione di Analisi 1', f"Manda<br>l'esercizio<br>in {hl('chat')}",
                                 testo_muto("Dalla tua area personale scrivi al tutor e mandagli il testo e i tuoi passaggi, anche come file.")
                                 + tessera(icon('chat', 150, '#fff', 1.8), 90), size=118),
    'G24_story_2': lambda: carta('Consiglio pratico', f"Online o in<br>{hl('presenza')}",
                                 testo_muto("Online ti colleghi da dove vuoi. In presenza il luogo lo sceglie il tutor.")
                                 + scheda("in tutti e due i casi tieni pronti il testo dell'esercizio, i tuoi passaggi (anche quelli sbagliati) e un foglio bianco.", 56)
                                 + tessera(grafico(190, '#fff', HL, 'rgba(255,255,255,.55)'), 90),
                                 size=116),
    'G24_story_3': lambda: blu("Analisi 1", f"Prenota la<br>tua {hl('lezione')}",
                               "Lezioni individuali con un tutor che l'esame l'ha già passato.", url_pill(1250), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c24()]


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
