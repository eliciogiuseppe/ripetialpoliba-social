# Post e stories del 5/1/2027 (C48, G48): Informatica per l'ingegneria · Un ciclo dentro l'altro, i cicli annidati.
# Terzo carosello della settimana 31/12–6/1 dopo C45 (Analisi 1) e C47 (Fisica 1), sulla prima materia prioritaria.
# Formato come C40. Solo pseudocodice come in C18, C27, C33, C40 e C44 (← assegna, = confronta),
# nessuna sintassi di un linguaggio preciso. Non ripete C44 (un ciclo solo) né C38 (schemi): qui due cicli uno dentro l'altro.
# Tutto eseguito e ricontrollato due volte:
#   rettangolo: per i da 1 a 3 / per j da 1 a 4 / scrivi "*" / vai a capo → 3 righe da 4 asterischi, 3 × 4 = 12
#   triangolo:  per i da 1 a 4 / per j da 1 a i / scrivi "*" / vai a capo → 1, 2, 3, 4 asterischi, 1 + 2 + 3 + 4 = 10 (non 16)
#   coppie uguali in a = [4, 7, 4, 1], N = 4, indice da 0:
#     per i da 0 a N − 2 / per j da i + 1 a N − 1 → 3 + 2 + 1 = 6 confronti, c = 1 (a[0] e a[2])
#   Errore 1: «vai a capo» rientrato dentro il ciclo di j → 12 righe con un asterisco invece di 3 righe da 4.
#   Errore 2: i e j da 0 a N − 1 → 16 confronti, c = 6 (4 confronti di un elemento con se stesso + la coppia 0-2 contata due volte).
#   Story 2: a = [5, 5, 2] → coppie (0, 1), (0, 2), (1, 2), c = 1.
# Niente esonero (Informatica non lo ha), niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota, fai_cosi
from build_c27 import segno, MONO, ROSSO, ROSSO_BG

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
VERDE = "#067647"
CHIAVI = ("per", "se", "scrivi")


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def kw(t):
    """Pseudocodice: parole chiave in blu."""
    if t == "vai a capo":
        return f'<span style="color:{BLUE}">vai a capo</span>'
    p = t.split(" ", 1)
    if p[0] in CHIAVI:
        resto = esc(p[1]).replace(" allora", f' <span style="color:{BLUE}">allora</span>') if len(p) > 1 else ""
        return f'<span style="color:{BLUE}">{p[0]}</span> {resto}'
    return esc(t)


def mono(t, colore=INK):
    return f'<b style="font-family:{MONO};font-weight:700;color:{colore};white-space:nowrap">{t}</b>'


def pseudo(righe, top=30, size=31, pad="24px 38px", rosso=None, verde=None, passo=52, extra=""):
    """righe: (rientro, testo). rosso/verde: indice della riga da segnare."""
    corpo = ""
    for k, (ind, t) in enumerate(righe):
        st = ""
        if k == rosso:
            st = f"background:{ROSSO_BG};border-radius:10px;outline:3px solid {ROSSO};outline-offset:-3px;"
        elif k == verde:
            st = f"background:{SKY};border-radius:10px;"
        corpo += f'<div style="margin-left:{ind * passo}px;padding:0 10px;white-space:nowrap;{st}">{kw(t)}</div>'
    return f"""<div class="card" style="margin-top:{top}px;padding:{pad};{extra}">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.6;color:{INK};margin-left:-10px">{corpo}</div>
</div>"""


def uscita(righe, size=40, etichetta="ESCE COSÌ", extra="", colore=BLUE, coda=""):
    """Le righe di asterischi che il programma scrive."""
    corpo = "".join(f'<div style="white-space:nowrap">{" ".join("*" * n)}</div>' for n in righe)
    return f"""<div class="card" style="padding:24px 34px;{extra}">
  <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">{etichetta}</div>
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.15;color:{colore};margin-top:12px">{corpo}</div>{coda}
</div>"""


RETTANGOLO = [(0, "per i da 1 a 3:"), (1, "per j da 1 a 4:"), (2, 'scrivi "*"'), (1, "vai a capo")]
RETT_ERR = [(0, "per i da 1 a 3:"), (1, "per j da 1 a 4:"), (2, 'scrivi "*"'), (2, "vai a capo")]
TRIANGOLO = [(0, "per i da 1 a 4:"), (1, "per j da 1 a i:"), (2, 'scrivi "*"'), (1, "vai a capo")]
COPPIE = [(0, "c ← 0"), (0, "per i da 0 a N − 2:"), (1, "per j da i + 1 a N − 1:"),
          (2, "se a[i] = a[j] allora"), (3, "c ← c + 1")]


def anelli(w=420):
    """Decorazione: un ciclo dentro l'altro."""
    return f"""<svg width="{w}" height="{w}" viewBox="0 0 420 420" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <path d="M210 30 A180 180 0 1 1 48 132" stroke="{SKY}" stroke-width="26"/>
  <path d="M22 96 L48 132 L92 118" stroke="{SKY}" stroke-width="26"/>
  <path d="M210 120 A90 90 0 1 1 132 165" stroke="{HL}" stroke-width="24"/>
  <path d="M112 136 L132 165 L166 160" stroke="{HL}" stroke-width="24"/>
</svg>"""


def risultato(etichetta, testo, colore=BLUE):
    return f"""<div style="flex:1;background:#fff;border-radius:30px;padding:22px 28px;box-shadow:0 10px 30px rgba(16,24,40,.08)">
  <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{colore}">{etichetta}</div>
  <div style="font-family:{MONO};font-weight:700;font-size:31px;line-height:1.3;color:{INK};margin-top:10px;white-space:nowrap">{testo}</div>
</div>"""


# ------------------------------------------------ slide
def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:40px;bottom:110px;transform:rotate(-8deg);opacity:.95">{anelli(400)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Informatica per l'ingegneria</span>
  <div class="display" style="font-size:110px;margin-top:40px">Un ciclo<br>dentro {hl("l'altro")}</div>
  <div class="display" style="font-size:60px;margin-top:24px;color:{BLUE}">i cicli annidati</div>
  <div class="body" style="margin-top:40px;color:{MUTED};max-width:600px">Quanti giri fanno, come confrontare le coppie e 2 errori da evitare. Valgono in qualsiasi linguaggio studi.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper")


def s_gira():
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Come gira</span>
  <div class="display" style="font-size:80px;margin-top:30px">Il ciclo interno<br>riparte da {hl('capo')}</div>
  <div class="body" style="margin-top:34px;font-size:36px;color:#344054">Un rettangolo di asterischi, 3 righe da 4:</div>
  <div style="display:flex;gap:24px;margin-top:30px;align-items:stretch">
    {pseudo(RETTANGOLO, 0, 35, "34px 36px", passo=56, extra="flex:1.45")}
    {uscita([4, 4, 4], 58, extra="flex:1;padding:32px 34px")}
  </div>
  {nota(f"A ogni giro di {mono('i', BLUE)}, il ciclo di {mono('j', BLUE)} rifà tutti i suoi giri, da 1 a 4. Poi si va a capo.", BLUE, 44).replace('font-size:31px', 'font-size:35px')}
  <div class="card" style="margin-top:34px;padding:26px 36px;font-weight:600;font-size:31px;line-height:1.45;color:#344054">{mono('scrivi', BLUE)} resta sulla stessa riga,<br>{mono('vai a capo', BLUE)} passa alla riga dopo.</div>
</div>"""
    return page(inner, PW, PH, "paper")


def s_giri():
    conto = lambda t: f'<div style="font-family:{MONO};font-weight:700;font-size:40px;color:{INK};white-space:nowrap">{t}</div>'
    etich = lambda t: f'<div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">{t}</div>'
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Quanti giri</span>
  <div class="display" style="font-size:80px;margin-top:30px">Moltiplica<br>o {hl('somma')}</div>
  <div class="card" style="margin-top:32px;padding:28px 38px">
    {etich("SE L'INTERNO FA SEMPRE GLI STESSI GIRI")}
    <div class="body" style="font-size:31px;color:#344054;margin-top:10px">Il rettangolo: 3 giri di {mono('i', BLUE)}, 4 giri di {mono('j', BLUE)} ogni volta.</div>
    <div style="margin-top:14px">{conto(f'3 × 4 = <span class="hl">12</span> asterischi')}</div>
  </div>
  <div class="card" style="margin-top:24px;padding:28px 38px">
    {etich("SE L'INTERNO DIPENDE DA i")}
    <div style="display:flex;gap:26px;align-items:center;margin-top:12px">
      <div style="flex:1.4;font-family:{MONO};font-weight:700;font-size:29px;line-height:1.6;color:{INK}">
        {"".join(f'<div style="padding-left:{ind * 46}px;white-space:nowrap">{kw(t)}</div>' for ind, t in TRIANGOLO)}
      </div>
      <div style="flex:1;font-family:{MONO};font-weight:700;font-size:38px;line-height:1.15;color:{BLUE};background:{PAPER};border-radius:24px;padding:16px 24px">
        {"".join(f'<div style="white-space:nowrap">{" ".join("*" * n)}</div>' for n in (1, 2, 3, 4))}
      </div>
    </div>
    <div style="margin-top:18px">{conto(f'1 + 2 + 3 + 4 = <span class="hl">10</span>')}</div>
    <div style="font-weight:700;font-size:29px;color:{ROSSO};margin-top:6px">non 4 × 4 = 16</div>
  </div>
  {nota(f"Contare i giri è un controllo veloce: se non tornano, guarda da dove parte e dove arriva il ciclo interno.", BLUE, 30).replace('font-size:31px', 'font-size:30px')}
</div>"""
    return page(inner, PW, PH, "paper")


def s_coppie():
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esercizio tipico</span>
  <div class="display" style="font-size:80px;margin-top:30px">Le coppie: j parte<br>da {hl('i + 1')}</div>
  <div class="body" style="margin-top:26px;font-size:32px;color:#344054">Quante coppie di elementi uguali ci sono in {mono('a = [4, 7, 4, 1]')}? Confronta ogni elemento solo con quelli che vengono dopo:</div>
  {pseudo(COPPIE, 26, 31, "24px 38px", verde=2)}
  <div style="display:flex;gap:20px;margin-top:24px">
    {risultato('RISULTATO', 'c = 1: a[0] e a[2]')}
    {risultato('CONFRONTI', '3 + 2 + 1 = 6')}
  </div>
  {nota(f"L'indice qui parte da 0. Se nel tuo corso parte da 1, {mono('i', MUTED)} va da 1 a N − 1 e {mono('j', MUTED)} da i + 1 a N.", MUTED, 24).replace('font-size:31px', 'font-size:27px')}
</div>"""
    return page(inner, PW, PH, "paper")


def colonna(ok, righe, out, size=27, coda=""):
    titolo = "GIUSTO" if ok else "SBAGLIATO"
    col = VERDE if ok else ROSSO
    return f"""<div style="flex:1;display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;align-items:center;gap:16px">{segno(ok, 46)}<span style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{col}">{titolo}</span></div>
  {pseudo(righe, 0, size, "20px 26px", rosso=None if ok else 3, verde=3 if ok else None, passo=40)}
  {out}
</div>"""


def s_err1():
    sbagliata = uscita([1, 1, 1], 34, "ESCE COSÌ", colore=ROSSO,
                       coda=f'<div style="font-family:{MONO};font-weight:700;font-size:30px;color:{ROSSO};line-height:1.1">⋮</div><div style="font-weight:700;font-size:26px;color:{ROSSO};margin-top:6px">12 righe da 1</div>')
    giusta = uscita([4, 4, 4], 34, "ESCE COSÌ",
                    coda=f'<div style="font-weight:700;font-size:26px;color:{VERDE};margin-top:12px">3 righe da 4</div>')
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Errore 1</span>
  <div class="display" style="font-size:80px;margin-top:30px">Un rientro<br>di {hl('troppo')}</div>
  <div class="body" style="margin-top:22px;font-size:32px;color:#344054">{mono('vai a capo')} dentro il ciclo di {mono('j', BLUE)}: a capo dopo ogni asterisco.</div>
  <div style="display:flex;gap:24px;margin-top:24px">
    {colonna(False, RETT_ERR, sbagliata)}
    {colonna(True, RETTANGOLO, giusta)}
  </div>
  <div style="margin-top:26px;display:flex;gap:20px;align-items:flex-start">
    <span style="flex:none;background:{HL};color:{INK};font-weight:800;font-size:22px;letter-spacing:.14em;padding:10px 20px;border-radius:999px;margin-top:2px">FAI COSÌ</span>
    <div style="font-weight:700;font-size:29px;line-height:1.38;color:{INK}">Il rientro, o la parentesi, dice in quale ciclo sta un'istruzione: succede a ogni {mono('j', BLUE)} o a ogni {mono('i', BLUE)}?</div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper")


def s_err2():
    def blocco(ok, righe, esito):
        col = VERDE if ok else ROSSO
        return f"""<div class="card" style="padding:22px 34px;display:flex;align-items:center;gap:26px">
  {segno(ok, 54)}
  <div style="flex:1;font-family:{MONO};font-weight:700;font-size:29px;line-height:1.55;color:{INK}">
    {"".join(f'<div style="padding-left:{ind * 44}px;white-space:nowrap">{kw(t)}</div>' for ind, t in righe)}
  </div>
  <div style="text-align:right;font-family:{MONO};font-weight:700;font-size:28px;line-height:1.35;color:{col};white-space:nowrap">{esito}</div>
</div>"""
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Errore 2</span>
  <div class="display" style="font-size:80px;margin-top:30px">Ogni coppia<br>contata {hl('due volte')}</div>
  <div class="body" style="margin-top:24px;font-size:32px;color:#344054">Stesso array, {mono('a = [4, 7, 4, 1]')}, ma con {mono('j', BLUE)} che parte da 0:</div>
  <div style="display:flex;flex-direction:column;gap:20px;margin-top:26px">
    {blocco(False, [(0, "per i da 0 a N − 1:"), (1, "per j da 0 a N − 1:")], "16 confronti<br>c = 6")}
    {blocco(True, [(0, "per i da 0 a N − 2:"), (1, "per j da i + 1 a N − 1:")], "6 confronti<br>c = 1")}
  </div>
  <div class="body" style="margin-top:28px;font-size:31px;color:#344054">Confronti ogni elemento con se stesso, e {mono('a[i] = a[i]')} è sempre vero: 4 volte. La coppia {mono('a[0]')}, {mono('a[2]')} la conti anche come {mono('a[2]')}, {mono('a[0]')}: 4 + 2 = 6.</div>
  {nota("Prova a mano con 3 elementi: le coppie giuste sono solo <span style='white-space:nowrap'>(0, 1)</span>, <span style='white-space:nowrap'>(0, 2)</span> e <span style='white-space:nowrap'>(1, 2)</span>.", BLUE, 30).replace('font-size:31px', 'font-size:31px')}
</div>"""
    return page(inner, PW, PH, "paper")


def c48():
    jobs = [("C48_annidati_1", cover()), ("C48_annidati_2", s_gira()), ("C48_annidati_3", s_giri()),
            ("C48_annidati_4", s_coppie()), ("C48_annidati_5", s_err1()), ("C48_annidati_6", s_err2())]
    jobs.append(("C48_annidati_7", cta_blu(f'7/{TOT}', "Informatica per l'ingegneria", f"I cicli non<br>{hl('tornano')}?",
                                           "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                           "Mandalo a chi deve dare Informatica")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def due_carte():
    def carta_giri(segno_t, testo, es):
        return f"""<div class="card" style="padding:40px 46px;display:flex;gap:36px;align-items:center">
  <div style="flex:none;width:120px;height:120px;border-radius:32px;background:{HL};display:flex;align-items:center;justify-content:center;font-family:'InterD';font-weight:900;font-size:76px;color:{INK}">{segno_t}</div>
  <div><div style="font-weight:800;font-size:44px;line-height:1.2;color:{INK}">{testo}</div>
  <div style="font-family:{MONO};font-weight:700;font-size:34px;color:{BLUE};margin-top:12px;white-space:nowrap">{es}</div></div>
</div>"""
    return f"""<div style="margin-top:56px;display:flex;flex-direction:column;gap:30px">
  {carta_giri('×', "L'interno fa sempre<br>gli stessi giri", '3 × 4 = 12')}
  {carta_giri('+', "L'interno<br>dipende da i", '1 + 2 + 3 + 4 = 10')}
</div>"""


def coppie_card():
    def riga(coppia, conf, ok, last=False):
        b = "" if last else "border-bottom:2px solid #EEF2F6;"
        col = VERDE if ok else MUTED
        esito = "uguali: c + 1" if ok else "diversi"
        return f"""<div style="display:flex;align-items:center;gap:30px;padding:24px 0;{b}">
  <div style="flex:none;width:170px;font-family:{MONO};font-weight:700;font-size:40px;color:{BLUE};white-space:nowrap">{coppia}</div>
  <div style="flex:1;font-family:{MONO};font-weight:700;font-size:38px;color:{INK};white-space:nowrap">{conf}</div>
  <div style="font-weight:700;font-size:32px;color:{col}">{esito}</div></div>"""
    return f"""<div class="card" style="margin-top:46px;padding:14px 46px">
  <div style="font-weight:800;font-size:26px;letter-spacing:.14em;color:{MUTED};padding-top:18px">LE COPPIE (i, j)</div>
  {riga('(0, 1)', '5 = 5', True)}
  {riga('(0, 2)', '5 ≠ 2', False)}
  {riga('(1, 2)', '5 ≠ 2', False, True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G48_story_1': lambda: carta('Dal nuovo post', f"Quanti giri fa<br>il ciclo {hl('interno')}?",
                                 due_carte() + testo_muto("L'esempio delle coppie e 2 errori da evitare sono nel nuovo post.", 56), size=100),
    'G48_story_2': lambda: carta('Consiglio pratico', f"Scrivi le<br>{hl('coppie')}",
                                 testo_muto(f"Prima di consegnare, esegui i due cicli a mano con un array di 3 elementi: {mono('a = [5, 5, 2]')}", 44)
                                 + coppie_card()
                                 + scheda(f"se nella lista compare (0, 0) o (1, 0), {mono('j')} parte dal posto sbagliato.", 44), size=116),
    'G48_story_3': lambda: blu("Informatica per l'ingegneria", f"Due cicli,<br>un {hl('dubbio')}?",
                               "Prenota un tutor di Informatica che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c48()]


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
