# Post e stories del 27/12/2026 (C39, G39): come funziona · cosa mandare al tutor in chat, materia per materia.
# Secondo post «come funziona» della settimana (il primo, a Natale, è diventato C37). Non ripete C17, C24,
# C32 e C29: qui si spiega solo il passo «prima della lezione», con cosa mandare per Informatica per
# l'ingegneria, Analisi 1 e Fisica 1. Riprende la riga 2 del foglio di C36 («cosa non torna»).
# Fatti verificati: chat diretta con il tutor dall'area personale, con allegati (immagini e PDF si aprono
# in anteprima: src/lib/allegatiChat.js del sito), lezioni individuali, online o in presenza (luogo scelto
# dal tutor), pagamento in contanti, lezione spostabile dall'area personale.
# Informatica: nessun linguaggio preciso. Niente prezzi, niente nomi di tutor, niente date di appelli,
# nessuna promessa sulla disponibilità dei tutor durante le feste.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe, step, check_row
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import fai_cosi, cta_blu, riga, elenco, testo_muto
from build_c24 import testa

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
MATERIE = "Informatica · Analisi 1 · Fisica 1"

CLIP = '<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.5 11.5 12.4 19.6a5 5 0 0 1-7.1-7.1l8.3-8.3a3.3 3.3 0 0 1 4.7 4.7l-8.3 8.3a1.7 1.7 0 0 1-2.4-2.4l7.6-7.6"/></svg>'


def bolle():
    """Decorazione astratta: due fumetti di chat, uno con un allegato."""
    return f"""<div style="position:relative;width:620px;height:520px">
  <div style="position:absolute;right:0;top:0;width:470px;height:190px;border-radius:56px 56px 14px 56px;background:#C9DDFB;transform:rotate(-5deg)">
    <div style="position:absolute;left:52px;top:52px;width:300px;height:26px;border-radius:13px;background:#fff;opacity:.9"></div>
    <div style="position:absolute;left:52px;top:104px;width:200px;height:26px;border-radius:13px;background:#fff;opacity:.7"></div>
  </div>
  <div style="position:absolute;right:120px;top:250px;width:430px;height:170px;border-radius:56px 56px 56px 14px;background:{SKY};transform:rotate(-5deg);display:flex;align-items:center;gap:30px;padding:0 46px">
    <div style="flex:none;width:96px;height:96px;border-radius:28px;background:#fff;display:flex;align-items:center;justify-content:center">{CLIP.format(s=54, c=BLUE)}</div>
    <div style="flex:1"><div style="width:220px;height:24px;border-radius:12px;background:#fff"></div><div style="width:140px;height:24px;border-radius:12px;background:#fff;opacity:.7;margin-top:18px"></div></div>
  </div>
</div>"""


def passo(n, testo):
    return f"""<div class="card" style="padding:28px 40px;display:flex;align-items:center;gap:32px">
  <div class="display" style="width:90px;height:90px;border-radius:28px;background:{BLUE};color:#fff;display:flex;align-items:center;justify-content:center;font-size:58px;flex:none">{n}</div>
  <div style="font-weight:800;font-size:42px;color:{INK};line-height:1.15">{testo}</div>
</div>"""


def spunta(testo, last=False):
    bordo = "" if last else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:26px;padding:16px 0;{bordo}">
  <div style="width:56px;height:56px;border-radius:50%;background:{HL};display:flex;align-items:center;justify-content:center;flex:none">{CHECK.format(s=32, c=INK)}</div>
  <div style="font-weight:700;font-size:36px;color:{INK};line-height:1.2">{testo}</div>
</div>"""


def fai(testo, top=24):
    return f"""<div class="card" style="margin-top:{top}px;padding:32px 44px 36px">
  <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">FAI COSÌ</span>
  <div style="font-weight:700;font-size:36px;line-height:1.3;color:{INK};margin-top:18px">{testo}</div>
</div>"""


def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:20px;bottom:40px;opacity:.95">{bolle()}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Come funziona</span>
  <div class="display" style="font-size:108px;margin-top:40px">Cosa mandare<br>al tutor in {hl('chat')}</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:860px">Prima della lezione, materia per materia: Informatica per l'ingegneria, Analisi 1 e Fisica 1.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_regola():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Per ogni materia')}
  <div class="display" style="font-size:96px;margin-top:40px">Mandagli<br>{hl('3 cose')}</div>
  <div style="display:flex;flex-direction:column;gap:18px;margin-top:40px">
    {passo(1, "Il testo dell'esercizio")}
    {passo(2, 'I tuoi passaggi, anche quelli sbagliati')}
    {passo(3, 'Il punto preciso dove ti blocchi')}
  </div>
  <div class="body" style="margin-top:30px;font-size:34px;color:{MUTED}">Dalla tua area personale, nella chat diretta con il tutor. Anche come file: una foto del foglio o un PDF.</div>
</div>"""
    return page(inner, PW, PH, "paper")


def materia(pag, i, nome, titolo_html, voci, consiglio):
    righe = "".join(spunta(v, last=(k == len(voci) - 1)) for k, v in enumerate(voci))
    inner = f"""{top_bar(f'{pag}/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:190px;display:flex;flex-direction:column">
  {testa(i, nome)}
  <div class="display" style="font-size:84px;margin-top:32px">{titolo_html}</div>
  <div class="card" style="margin-top:30px;padding:6px 44px 8px">
    <div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{BLUE};padding-top:24px">MANDA IN CHAT</div>
    {righe}
  </div>
  {fai(consiglio)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_informatica():
    return materia(3, 2, 'Informatica', f"Il codice<br>non {hl('torna')}?",
                   ["La traccia dell'esercizio", 'Il tuo codice o diagramma di flusso',
                    'Un dato di prova: cosa ti aspetti, cosa esce'],
                   "segna la riga in cui il risultato smette di tornare: la tabella delle variabili ti aiuta a trovarla.")


def s_analisi():
    return materia(4, 3, 'Analisi 1', f"L'esercizio<br>non {hl('esce')}?",
                   ["Il testo dell'esercizio", 'I tuoi passaggi, riga per riga', 'La soluzione del libro, se c\'è'],
                   "cerchia il passaggio dove ti fermi e scrivi la domanda precisa: «Per parti: quale funzione derivo?»")


def s_fisica():
    return materia(5, 4, 'Fisica 1', f"Le forze non<br>{hl('tornano')}?",
                   ['Il testo del problema', 'Il tuo diagramma delle forze', 'I dati già nel Sistema Internazionale'],
                   "scrivi dove ti fermi: le forze, gli assi o l'energia. La lezione parte da lì.")


def s_pratico():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:210px;display:flex;flex-direction:column">
  {testa(5, 'Poi la lezione')}
  <div class="display" style="font-size:96px;margin-top:48px">Si parte dal<br>tuo {hl('dubbio')}</div>
  <div class="card" style="margin-top:48px;padding:8px 44px">
    {riga('user', 'Lezioni individuali', pad=18)}
    {riga('pin', 'Online o in presenza', 'il luogo lo sceglie il tutor', pad=18)}
    {riga('cash', 'Pagamento in contanti', pad=18)}
    {riga('move', 'Lezione spostabile', 'dalla tua area personale', pad=18)}
    {riga('link', 'Prenoti dal link in bio', last=True, pad=18)}
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def c39():
    jobs = [("C39_chat_1", cover()), ("C39_chat_2", s_regola()), ("C39_chat_3", s_informatica()),
            ("C39_chat_4", s_analisi()), ("C39_chat_5", s_fisica()), ("C39_chat_6", s_pratico())]
    jobs.append(("C39_chat_7", cta_blu(f'7/{TOT}', MATERIE, f"Prenota la<br>tua {hl('lezione')}",
                                       "Con un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                       "Mandalo a chi ha un appello dopo le feste")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il post, 2 consiglio pratico, 3 invito a prenotare
STORIES = {
    'G39_story_1': lambda: carta('Prima della lezione', f"3 cose da<br>mandare in {hl('chat')}",
                                 elenco(["Il testo dell'esercizio", 'I tuoi passaggi, anche quelli sbagliati', 'Il punto preciso dove ti blocchi'],
                                        "Cosa aggiungere materia per materia? È tutto nel nuovo post.", top=50), size=118),
    'G39_story_2': lambda: carta('Consiglio pratico', f"Una foto che<br>si {hl('legge')}",
                                 elenco(['Un foglio per foto', 'Foglio dritto, con tanta luce', 'Passaggi numerati', 'Il dubbio scritto accanto'], top=50)
                                 + testo_muto("Se il tutor la legge al primo colpo, la lezione parte subito dal tuo dubbio.", 50), size=118),
    'G39_story_3': lambda: blu(MATERIE, f"Prenota la<br>tua {hl('lezione')}",
                               "Lezioni individuali con un tutor che l'esame l'ha già passato.", url_pill(1250), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c39()]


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
