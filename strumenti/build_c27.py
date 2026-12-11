# Post e stories del 14/12/2026 (C27, G27): Informatica per l'ingegneria · Array e funzioni, gli errori tipici.
# Solo concetti validi per ogni corso di programmazione: pseudocodice, nessuna sintassi di un linguaggio preciso.
# L'indice può partire da 0 o da 1 a seconda del linguaggio: lo diciamo sempre.
# Niente esonero (Informatica non lo ha), niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota
from build_c21 import badge

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
MONO = "'DejaVu Sans Mono',monospace"
ROSSO, ROSSO_BG = "#B42318", "#FEE4E2"


def testa(i, pill):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:170px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def segno(ok, d=58):
    bg, col, t = (SKY, BLUE, '✓') if ok else (ROSSO_BG, ROSSO, '✗')
    return f'<div style="flex:none;width:{d}px;height:{d}px;border-radius:18px;background:{bg};color:{col};display:flex;align-items:center;justify-content:center;font-family:InterX,sans-serif;font-weight:900;font-size:{int(d * .58)}px">{t}</div>'


def codice(t):
    """Pseudocodice: le parole chiave in blu."""
    chiavi = ("per", "se", "funzione", "restituisci", "scrivi", "finché")
    parti = t.split(" ", 1)
    if parti[0] in chiavi:
        return f'<span style="color:{BLUE}">{parti[0]}</span>' + (f" {parti[1]}" if len(parti) > 1 else "")
    return t


def confronto(righe, top=30, size=34, pad="14px 40px"):
    """Righe di pseudocodice affiancate a ✗ / ✓."""
    corpo = ""
    for i, (ok, t) in enumerate(righe):
        bordo = "" if i == len(righe) - 1 else "border-bottom:2px solid #EEF2F6;"
        corpo += f"""<div style="display:flex;align-items:center;gap:28px;padding:18px 0;{bordo}">
  {segno(ok)}
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;color:{INK};white-space:nowrap">{codice(t)}</div></div>"""
    return f'<div class="card" style="margin-top:{top}px;padding:{pad}">{corpo}</div>'


def array_svg(valori, fuori=False, evidenzia=None, cella=120, w=None):
    """Celle dell'array con gli indici sotto; se fuori=True una cella tratteggiata oltre la fine."""
    n = len(valori) + (1 if fuori else 0)
    gap = 12
    larg = w or n * cella + (n - 1) * gap
    h = cella + 78
    f = "font-family:InterX,sans-serif"
    out = [f'<svg width="{larg}" height="{h}" viewBox="0 0 {larg} {h}" xmlns="http://www.w3.org/2000/svg">']
    for i in range(n):
        x = i * (cella + gap)
        if i < len(valori):
            on = evidenzia == i
            fill, stroke, col = (HL, INK, INK) if on else ('#fff', BLUE, INK)
            out.append(f'<rect x="{x + 2}" y="2" width="{cella - 4}" height="{cella - 4}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="4"/>')
            out.append(f'<text x="{x + cella / 2}" y="{cella / 2 + 2}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:800;font-size:{int(cella * .42)}px" fill="{col}">{valori[i]}</text>')
            out.append(f'<text x="{x + cella / 2}" y="{cella + 42}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:800;font-size:{int(cella * .3)}px" fill="{BLUE}">{i}</text>')
        else:
            out.append(f'<rect x="{x + 2}" y="2" width="{cella - 4}" height="{cella - 4}" rx="18" fill="{ROSSO_BG}" stroke="{ROSSO}" stroke-width="4" stroke-dasharray="12 9"/>')
            out.append(f'<text x="{x + cella / 2}" y="{cella / 2 + 2}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:800;font-size:{int(cella * .42)}px" fill="{ROSSO}">?</text>')
            out.append(f'<text x="{x + cella / 2}" y="{cella + 42}" text-anchor="middle" dominant-baseline="central" style="{f};font-weight:800;font-size:{int(cella * .3)}px" fill="{ROSSO}">{i}</text>')
    out.append('</svg>')
    return "".join(out)


def scheda_array(svg, didascalia, etichetta, top=34, pad="34px 40px 30px"):
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
  <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{MUTED}">{etichetta}</div>
  <div style="margin-top:22px;display:flex;justify-content:center">{svg}</div>
  <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:14px">{didascalia}</div>
</div>"""


FUNZIONE = [
    (0, "funzione somma(a, N)", None),
    (1, "s ← 0", None),
    (1, "per i da 0 a N − 1:", None),
    (2, "s ← s + a[i]", None),
    (1, "scrivi s", False),
    (1, "restituisci s", True),
]


def funzione_card(top=34, size=34, pad="30px 40px"):
    righe = ""
    for ind, t, ok in FUNZIONE:
        stile = f"text-decoration:line-through;text-decoration-color:{ROSSO};text-decoration-thickness:4px;color:{MUTED}" if ok is False else ""
        marca = segno(ok, 50) if ok is not None else '<div style="flex:none;width:50px"></div>'
        testo = codice(t) if ok is not False else t
        righe += f"""<div style="display:flex;align-items:center;justify-content:space-between;gap:20px;min-height:62px">
  <div style="padding-left:{ind * 56}px;white-space:nowrap;{stile}">{testo}</div>{marca}</div>"""
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad}">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.5;color:{INK}">{righe}</div>
</div>"""


# ------------------------------------------------ slide
def cover():
    deco = array_svg(['', '', '', ''], fuori=True, cella=150).replace(f'fill="#fff" stroke="{BLUE}"', f'fill="none" stroke="{SKY}"')
    deco = deco.replace(f'fill="{BLUE}">', f'fill="{SKY}">').replace(f'fill="{ROSSO_BG}" stroke="{ROSSO}"', f'fill="none" stroke="{SKY}"').replace(f'fill="{ROSSO}">', f'fill="{SKY}">')
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-40px;bottom:120px;transform:rotate(-8deg);opacity:.95">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:112px;margin-top:40px">Array e<br>{hl('funzioni')}</div>
  <div class="display" style="font-size:68px;margin-top:22px;color:{BLUE}">gli errori tipici</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:800px">4 errori che costano punti e il controllo da fare prima di consegnare. Valgono in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_indice():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Errore 1 di 4')}
  <div class="display" style="font-size:84px;margin-top:28px">L'indice fuori<br>dall'{hl('array')}</div>
  {scheda_array(array_svg([7, 3, 9, 4, 6], fuori=True, cella=108), "Con N = 5 elementi gli indici vanno da 0 a 4: la cella 5 non esiste.", "UN ARRAY DI 5 ELEMENTI", 28, "28px 40px 26px").replace('font-size:30px;line-height:1.38', 'font-size:29px;line-height:1.36')}
  {confronto([(False, "per i da 0 a N"), (True, "per i da 0 a N − 1")], 22, 33, "6px 40px")}
  {nota("Se nel tuo linguaggio l'indice parte da 1, vanno da 1 a N. Controlla sempre il primo e l'ultimo giro.", MUTED, 22).replace('font-size:31px', 'font-size:29px')}
</div>"""
    return page(inner, PW, PH, "paper")


def s_valore():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Errore 2 di 4')}
  <div class="display" style="font-size:84px;margin-top:36px">Confondere indice<br>e {hl('valore')}</div>
  {scheda_array(array_svg([7, 3, 9, 4], evidenzia=2, cella=126), f'<b style="font-family:{MONO};color:{BLUE}">i = 2</b> è la posizione, <b style="font-family:{MONO};color:{INK}">a[i] = 9</b> è il valore che c\'è dentro.', "UN ARRAY DI 4 ELEMENTI")}
  {confronto([(False, "se i > max allora"), (True, "se a[i] > max allora")], 26)}
  {nota("Chiediti ogni volta: mi serve la posizione (i) o il valore (a[i])?", BLUE, 26)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_restituisci():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Errore 3 di 4')}
  <div class="display" style="font-size:84px;margin-top:36px">La funzione che<br>non {hl('restituisce')}</div>
  {funzione_card(34, 34)}
  {nota("Scrivere a schermo non è restituire: chi chiama la funzione non riceve niente.", INK, 30)}
  {nota("Se dentro c'è un se, ogni strada deve arrivare a un restituisci.", MUTED, 14)}
</div>"""
    return page(inner, PW, PH, "paper")


def s_perso():
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(4, 'Errore 4 di 4')}
  <div class="display" style="font-size:84px;margin-top:36px">Il risultato<br>che si {hl('perde')}</div>
  <div class="body" style="margin-top:34px;font-size:36px;color:#344054">Chiami la funzione, ma il valore restituito non lo salvi da nessuna parte.</div>
  {confronto([(False, "somma(voti, N)"), (True, "totale ← somma(voti, N)")], 30)}
  <div class="card" style="margin-top:30px;padding:36px 44px">
    <span style="display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">OCCHIO</span>
    <div style="font-weight:700;font-size:34px;line-height:1.34;color:{INK};margin-top:20px">Le variabili create dentro la funzione, come <span style="font-family:{MONO}">s</span>, fuori non esistono. Il risultato esce solo con restituisci.</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


CONTROLLO = [
    ("Gli indici", "Il primo e l'ultimo giro restano dentro l'array?"),
    ("Posizione o valore", "Dove serve il valore hai scritto a[i], non i?"),
    ("Le funzioni", "Ogni strada arriva a un restituisci?"),
    ("Le chiamate", "Il valore restituito è salvato in una variabile?"),
    ("I casi limite", "Hai provato con un array di un solo elemento?"),
]


def s_controllo():
    righe = ""
    for i, (t, d) in enumerate(CONTROLLO, 1):
        bordo = "" if i == len(CONTROLLO) else "border-bottom:2px solid #EEF2F6;"
        righe += f"""<div style="display:flex;align-items:center;gap:28px;padding:20px 0;{bordo}">
  {badge(i, 68, 36)}
  <div><div style="font-weight:800;font-size:34px;color:{INK}">{t}</div>
  <div style="font-weight:600;font-size:29px;line-height:1.35;color:#344054;margin-top:4px">{d}</div></div></div>"""
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Prima di consegnare</span>
  <div class="display" style="font-size:88px;margin-top:32px">Il controllo<br>in 5 {hl('domande')}</div>
  <div class="card" style="margin-top:36px;padding:6px 44px">{righe}</div>
  {nota("La sintassi cambia da corso a corso, questi controlli no.", MUTED, 28)}
</div>"""
    return page(inner, PW, PH, "paper")


def c27():
    jobs = [("C27_array_1", cover()), ("C27_array_2", s_indice()), ("C27_array_3", s_valore()),
            ("C27_array_4", s_restituisci()), ("C27_array_5", s_perso()), ("C27_array_6", s_controllo())]
    jobs.append(("C27_array_7", cta_blu(f'7/{TOT}', "Informatica per l'ingegneria", f"Il codice<br>non {hl('torna')}?",
                                        "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                        "Mandalo a chi deve dare Informatica")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story_array():
    return scheda_array(array_svg([7, 3, 9, 4, 6], fuori=True, cella=126),
                        "Con 5 elementi gli indici vanno da 0 a 4.", "UN ARRAY DI 5 ELEMENTI", 56, "40px 44px 36px").replace('font-size:30px;line-height:1.38', 'font-size:36px;line-height:1.38')


STORIES = {
    'G27_story_1': lambda: carta('Errore tipico', f"L'indice fuori<br>dall'{hl('array')}",
                                 story_array()
                                 + scheda("se l'indice parte da 0, l'ultimo è N − 1. Controlla sempre il primo e l'ultimo giro del ciclo.", 36), size=108),
    'G27_story_2': lambda: carta('Errore tipico', f"La funzione<br>che non<br>{hl('restituisce')}",
                                 funzione_card(56, 38, "40px 44px")
                                 + testo_muto("Scrivere a schermo non è restituire. Gli altri errori sono nel nuovo post.", 44), size=108),
    'G27_story_3': lambda: blu("Informatica per l'ingegneria", f"Array e funzioni<br>non {hl('tornano')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=104),
}


def posts():
    return [(n, h, PW, PH) for n, h in c27()]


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
