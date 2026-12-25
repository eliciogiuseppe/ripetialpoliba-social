# Post e stories del 28/12/2026 (C40, G40): Informatica per l'ingegneria · Condizioni con e, o, non senza errori.
# Solo concetti validi per ogni corso di programmazione: pseudocodice come in C18, C27 e C33 (← assegna, = confronta),
# nessuna sintassi di un linguaggio preciso.
# Esempio unico: il voto è valido se è tra 18 e 30 compresi.
#   e:   voto ≥ 18 e voto ≤ 30   → 25: V e V = V · 31: V e F = F · 15: F e V = F
#   o:   voto < 18 o voto > 30   → 15: V o F = V · 31: F o V = V · 25: F o F = F
#   non: non (voto ≥ 18 e voto ≤ 30) = voto < 18 o voto > 30 (De Morgan; ≥ diventa <, ≤ diventa >)
# Errori: «scelta = 1 o 2» (2 da solo non è un confronto); e al posto di o (voto < 18 e voto > 30 non è mai vera).
# Niente esonero (Informatica non lo ha), niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c27 import segno, MONO, ROSSO, ROSSO_BG
from build_c33 import tabella

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
VERDE = "#067647"
CHIAVI = ("se", "scrivi")
OPERATORI = ("e", "o", "non")


def op(t):
    """Operatore logico evidenziato."""
    return f'<span style="background:{HL};color:{INK};padding:0 10px;border-radius:10px">{t}</span>'


def kw(t):
    """Pseudocodice: parole chiave in blu, operatori logici evidenziati."""
    out = []
    in_stringa = False
    for i, p in enumerate(t.split(" ")):
        if p.startswith('"') or in_stringa:
            in_stringa = not p.endswith('"') or (p == '"' and not in_stringa)
            out.append(p.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        elif i == 0 and p in CHIAVI or p == "allora":
            out.append(f'<span style="color:{BLUE}">{p}</span>')
        elif p in OPERATORI:
            out.append(op(p))
        else:
            out.append(p.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return " ".join(out)


def mono(t, colore=INK):
    return f'<b style="font-family:{MONO};font-weight:700;color:{colore}">{t}</b>'


def pseudo(righe, top=30, size=32, pad="28px 40px"):
    corpo = "".join(f'<div style="padding-left:{ind * 56}px;white-space:nowrap">{kw(t)}</div>' for ind, t in righe)
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.6;color:{INK}">{corpo}</div>
</div>"""


def confronto(righe, top=30, size=32, pad="12px 36px"):
    """Righe di pseudocodice con ✗ / ✓ a sinistra."""
    corpo = ""
    for i, (ok, t) in enumerate(righe):
        bordo = "" if i == len(righe) - 1 else "border-bottom:2px solid #EEF2F6;"
        corpo += f"""<div style="display:flex;align-items:center;gap:26px;padding:18px 0;{bordo}">
  {segno(ok, 54)}
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;color:{INK};white-space:nowrap">{kw(t)}</div></div>"""
    return f'<div class="card" style="margin-top:{top}px;padding:{pad}">{corpo}</div>'


V, F = ('vero', 'vero'), ('falso', 'falso')


def rombo(w=520):
    """Il blocco di decisione del diagramma di flusso, come decorazione."""
    return f"""<svg width="{w}" height="{int(w * .86)}" viewBox="0 0 520 448" xmlns="http://www.w3.org/2000/svg" font-family="InterX,sans-serif" font-weight="800">
  <path d="M260 20 L470 190 L260 360 L50 190 Z" fill="#fff" stroke="{SKY}" stroke-width="12" stroke-linejoin="round"/>
  <text x="260" y="208" text-anchor="middle" font-size="54" fill="{BLUE}">?</text>
  <path d="M470 190 H510" stroke="{SKY}" stroke-width="12" stroke-linecap="round"/>
  <path d="M260 360 V430" stroke="{SKY}" stroke-width="12" stroke-linecap="round"/>
  <text x="488" y="160" text-anchor="middle" font-size="38" fill="{VERDE}">V</text>
  <text x="300" y="420" text-anchor="middle" font-size="38" fill="{ROSSO}">F</text>
</svg>"""


# ------------------------------------------------ slide
def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:50px;bottom:120px;transform:rotate(-8deg);opacity:.95">{rombo(400)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:106px;margin-top:40px">Condizioni con<br>{hl('e, o, non')}</div>
  <div class="display" style="font-size:60px;margin-top:24px;color:{BLUE}">senza errori</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:640px">Le 3 parole che decidono quando il tuo {mono('se', BLUE)} scatta. Valgono in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def testa_op(parola, n):
    etichetta = {1: 'Prima parola', 2: 'Seconda parola', 3: 'Terza parola'}[n]
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{etichetta}</span>
    <div class="display" style="font-size:150px;color:{BLUE};line-height:.8">0{n}</div>
  </div>"""


def s_e():
    tab = tabella(["voto", "voto ≥ 18", "voto ≤ 30", "tutto"],
                  [[('v', '25'), V, V, V],
                   [('v', '31'), V, F, F],
                   [('v', '15'), F, V, F]],
                  [0.8, 1.2, 1.2, 1], 30, 70, 26)
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:190px;display:flex;flex-direction:column">
  {testa_op('e', 1)}
  <div class="display" style="font-size:80px;margin-top:26px">Con {op('e')} servono<br>{hl('tutte e due')}</div>
  <div class="body" style="margin-top:28px;font-size:32px;color:#344054">La condizione è vera solo se sono vere entrambe le parti. Il voto è valido se è tra 18 e 30:</div>
  {pseudo([(0, 'se voto ≥ 18 e voto ≤ 30 allora'), (1, 'scrivi "voto valido"')], 26, 31, "24px 38px")}
  {tab}
  {nota(f"Basta un falso e tutta la condizione è falsa.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_o():
    tab = tabella(["voto", "voto < 18", "voto > 30", "tutto"],
                  [[('v', '15'), V, F, V],
                   [('v', '31'), F, V, V],
                   [('v', '25'), F, F, F]],
                  [0.8, 1.2, 1.2, 1], 30, 70, 26)
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:190px;display:flex;flex-direction:column">
  {testa_op('o', 2)}
  <div class="display" style="font-size:80px;margin-top:26px">Con {op('o')} ne basta<br>{hl('una')}</div>
  <div class="body" style="margin-top:28px;font-size:32px;color:#344054">La condizione è vera se almeno una parte è vera, anche se lo sono tutte e due. Il voto non è valido se:</div>
  {pseudo([(0, 'se voto < 18 o voto > 30 allora'), (1, 'scrivi "voto non valido"')], 26, 31, "24px 38px")}
  {tab}
  {nota(f"È falsa solo se sono false tutte e due.", BLUE, 24)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_non():
    def regola(sx, dx, last=False):
        bordo = "" if last else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;justify-content:space-between;padding:18px 0;{bordo};font-family:{MONO};font-weight:700;font-size:31px;color:{INK};white-space:nowrap">
  <span>{sx}</span><span style="color:{MUTED}">diventa</span><span>{dx}</span></div>"""

    def chip(t):
        return f'<div style="flex:1;background:#fff;border-radius:24px;padding:18px 0;text-align:center;box-shadow:0 10px 30px rgba(16,24,40,.08);font-family:{MONO};font-weight:700;font-size:30px;color:{INK};white-space:nowrap">{t}</div>'

    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:190px;display:flex;flex-direction:column">
  {testa_op('non', 3)}
  <div class="display" style="font-size:80px;margin-top:26px">Per negare,<br>rovescia {hl('tutto')}</div>
  <div class="body" style="margin-top:28px;font-size:32px;color:#344054">{op('non')} rende falso il vero e vero il falso. Se neghi due condizioni unite, il {op('non')} va su ogni pezzo e la {op('e')} diventa {op('o')} (e viceversa):</div>
  <div class="card" style="margin-top:26px;padding:6px 40px">
    {regola(f"non (A {op('e')} B)", f"non A {op('o')} non B")}
    {regola(f"non (A {op('o')} B)", f"non A {op('e')} non B", True)}
  </div>
  <div style="display:flex;gap:18px;margin-top:22px">{chip('≥ → &lt;')}{chip('≤ → &gt;')}{chip('= → ≠')}</div>
  <div class="card" style="margin-top:22px;padding:22px 38px;font-family:{MONO};font-weight:700;font-size:30px;line-height:1.6;color:{INK};white-space:nowrap">
    <div>{op('non')} (voto ≥ 18 {op('e')} voto ≤ 30)</div>
    <div style="color:{MUTED}">= voto &lt; 18 {op('o')} voto &gt; 30</div>
  </div>
  {nota("È la condizione della slide 3: il voto non valido.", BLUE, 20)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_err1():
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Errore 1</span>
  <div class="display" style="font-size:84px;margin-top:30px">Ogni pezzo è<br>un {hl('confronto')}</div>
  <div class="body" style="margin-top:24px;font-size:33px;color:#344054">Il menu accetta la scelta 1 o la scelta 2:</div>
  {confronto([(False, 'se scelta = 1 o 2 allora'), (True, 'se scelta = 1 o scelta = 2 allora')], 26, 31)}
  <div class="body" style="margin-top:30px;font-size:33px;color:#344054">{op('o')} unisce due condizioni. Ma {mono('2')} da solo non è un confronto: la condizione non controlla quello che pensi.</div>
  {fai_cosi(f"Ai due lati di ogni {op('e')} e di ogni {op('o')} ci vuole una condizione completa: variabile, confronto, valore.", 34).replace('font-size:41px', 'font-size:35px')}
</div>"""
    return page(inner, PW, PH, "paper")


def s_err2():
    tab = tabella(["voto", f"con e", f"con o"],
                  [[('v', '15'), ('x', 'falso'), ('k', 'vero')],
                   [('v', '31'), ('x', 'falso'), ('k', 'vero')],
                   [('v', '25'), ('v', 'falso'), ('k', 'falso')]],
                  [0.8, 1.2, 1.2], 30, 68, 24)
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Errore 2</span>
  <div class="display" style="font-size:80px;margin-top:30px">{op('e')} al posto di {op('o')}:<br>mai {hl('vera')}</div>
  {confronto([(False, 'se voto < 18 e voto > 30 allora'), (True, 'se voto < 18 o voto > 30 allora')], 26, 31)}
  <div class="body" style="margin-top:26px;font-size:32px;color:#344054">Nessun voto è minore di 18 e maggiore di 30 insieme: con {op('e')} il {mono('se', BLUE)} non scatta mai e i voti sbagliati passano.</div>
  {tab}
  {nota("Prova un valore dentro, uno fuori e quelli sul bordo: 18 e 30.", MUTED, 22).replace('font-size:31px', 'font-size:30px')}
</div>"""
    return page(inner, PW, PH, "paper")


def c40():
    jobs = [("C40_logica_1", cover()), ("C40_logica_2", s_e()), ("C40_logica_3", s_o()),
            ("C40_logica_4", s_non()), ("C40_logica_5", s_err1()), ("C40_logica_6", s_err2())]
    jobs.append(("C40_logica_7", cta_blu(f'7/{TOT}', "Informatica per l'ingegneria", f"La condizione<br>non {hl('torna')}?",
                                          "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          "Mandalo a chi deve dare Informatica")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def due_carte():
    def carta_op(parola, testo, es):
        return f"""<div class="card" style="padding:40px 46px;display:flex;gap:36px;align-items:center">
  <div style="flex:none;width:150px;text-align:center;font-family:{MONO};font-weight:700;font-size:64px">{op(parola)}</div>
  <div><div style="font-weight:800;font-size:46px;line-height:1.2;color:{INK}">{testo}</div>
  <div style="font-family:{MONO};font-weight:700;font-size:30px;color:{MUTED};margin-top:12px;white-space:nowrap">{es}</div></div>
</div>"""
    return f"""<div style="margin-top:56px;display:flex;flex-direction:column;gap:30px">
  {carta_op('e', 'Vere tutte e due', 'voto ≥ 18 e voto ≤ 30')}
  {carta_op('o', 'Ne basta una vera', 'voto &lt; 18 o voto &gt; 30')}
</div>"""


def bordo_card():
    def riga(ok, cond, esito, last=False):
        b = "" if last else "border-bottom:2px solid #EEF2F6;"
        col = VERDE if ok else ROSSO
        return f"""<div style="display:flex;align-items:center;gap:28px;padding:26px 0;{b}">
  {segno(ok, 62)}
  <div style="flex:1;font-family:{MONO};font-weight:700;font-size:38px;color:{INK};white-space:nowrap">{kw(cond)}</div>
  <div style="font-family:{MONO};font-weight:700;font-size:36px;color:{col}">{esito}</div></div>"""
    return f"""<div class="card" style="margin-top:50px;padding:14px 46px">
  <div style="font-weight:800;font-size:26px;letter-spacing:.14em;color:{MUTED};padding-top:18px">CON VOTO = 18</div>
  {riga(False, 'voto > 18', 'falso')}
  {riga(True, 'voto ≥ 18', 'vero', True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G40_story_1': lambda: carta('Dal nuovo post', f"Tutte e due o<br>ne basta {hl('una')}?",
                                 due_carte() + testo_muto(f"Per negare si rovescia tutto: la {op('e')} diventa {op('o')} e la {op('o')} diventa {op('e')}. Gli esempi sono nel nuovo post.", 56), size=104),
    'G40_story_2': lambda: carta('Consiglio pratico', f"Prova il<br>{hl('bordo')}",
                                 testo_muto("Il voto va da 18 a 30, compresi. Prova la condizione proprio con 18:", 44)
                                 + bordo_card()
                                 + testo_muto("Con &gt; il 18 resta fuori. Prima di consegnare prova i valori sul bordo: qui 18 e 30.", 50), size=116),
    'G40_story_3': lambda: blu("Informatica per l'ingegneria", f"Bloccato su<br>una {hl('condizione')}?",
                               "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=112),
}


def posts():
    return [(n, h, PW, PH) for n, h in c40()]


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
