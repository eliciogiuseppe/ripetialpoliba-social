# Post e stories del 4/1/2027 (C47, G47): Fisica 1 · Gli urti: la quantità di moto si conserva, l'energia cinetica non sempre.
# Secondo carosello della settimana 31/12–6/1 dopo C45 (Analisi 1), sulla terza materia prioritaria, come C42 il 30/12.
# Formato come C42. Non ripete C31 (lavoro ed energia): qui la quantità di moto e gli urti.
# Fisica ricontrollata due volte:
#   quantità di moto p = m v (vettore, verso della velocità, kg·m/s); impulso: F_media · Δt = Δp;
#   se la risultante delle forze esterne è nulla (o trascurabile nel breve tempo dell'urto) la quantità di moto totale si conserva:
#     m_A v_A + m_B v_B = m_A v_A′ + m_B v_B′ (urto in una dimensione, con i segni), nel piano componente per componente;
#   urto elastico: si conserva anche K; anelastico: K diminuisce; completamente anelastico (restano attaccati): la perdita è la massima.
#   Esempio: A 2 kg a 3 m/s, B 1 kg fermo.
#     prima: p = 2 · 3 + 1 · 0 = 6 kg·m/s; K = ½ · 2 · 3² = 9 J.
#     attaccati: (2 + 1) v′ = 6 → v′ = 2 m/s; K′ = ½ · 3 · 2² = 6 J → persi 3 J.
#     elastico frontale con B fermo: v_A′ = (m_A − m_B)/(m_A + m_B) · v_A = (1/3) · 3 = 1 m/s;
#                                    v_B′ = 2 m_A/(m_A + m_B) · v_A = (4/3) · 3 = 4 m/s;
#       controllo: p′ = 2 · 1 + 1 · 4 = 6 kg·m/s; K′ = ½ · 2 · 1² + ½ · 1 · 4² = 1 + 8 = 9 J.
#   Errore 1: con K conservata per i carrelli attaccati ½ · 3 · v² = 9 → v = √6 ≈ 2,45 m/s (sbagliato, è 2 m/s).
#   Errore 2: A a +3 m/s, B (1 kg) a −3 m/s, attaccati: v′ = (2 · 3 + 1 · (−3))/3 = 3/3 = 1 m/s; senza segno (6 + 3)/3 = 3 m/s.
#   Story 2: K dopo l'urto non può superare K prima (urti tra due corpi, niente esplosioni o molle che si sganciano).
# Niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota
from build_c19 import frac, ris, m
from build_c27 import segno, ROSSO
from build_c28 import freccia
from build_c31 import CSS, i_, eq, s_, g, testa, card_formula, errore, MEZZO
from build_c35 import calcolo, risf
from build_c42 import riga_g, riga_chi

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 7
F = "font-family:InterX,sans-serif"


def vd(lettera):
    """Velocità dopo l'urto: v con pedice e apice ′."""
    return f'<span>{i_("v")}<sub>{lettera}</sub>′</span>'


MA, MB = g('m', 'A'), g('m', 'B')
VA, VB = g('v', 'A'), g('v', 'B')
V1 = f'<span>{i_("v")}′</span>'
CONSERVA = m(MA, VA, s_('+'), MB, VB, eq(), MA, vd('A'), s_('+'), MB, vd('B'), size=54)


# ------------------------------------------------ disegni
def carrello(x, suolo, w, testo, fill, deco=False):
    h = 86
    y = suolo - 30 - h
    col = SKY if deco else INK
    dash = ' stroke-dasharray="18 12"' if deco else ''
    riemp = 'none' if deco else fill
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{riemp}" stroke="{col}" stroke-width="{7 if deco else 6}"{dash}/>']
    for fx in (.26, .74):
        out.append(f'<circle cx="{x + w * fx:.1f}" cy="{suolo - 16}" r="16" fill="{"none" if deco else INK}" stroke="{col}" stroke-width="{6 if deco else 0}"/>')
    if testo and not deco:
        out.append(f'<text x="{x + w / 2:.1f}" y="{y + h / 2:.1f}" text-anchor="middle" dominant-baseline="central" style="{F};font-weight:800;font-size:32px" fill="{INK}">{testo}</text>')
    return "".join(out)


def vel(x0, y, lung, testo, col=BLUE, verso=1):
    """Freccia della velocità sopra un carrello, con il valore scritto sopra."""
    x1 = x0 + verso * lung
    return (freccia(x0, y, x1, y, col, 8, 26)
            + f'<text x="{(x0 + x1) / 2:.1f}" y="{y - 34}" text-anchor="middle" dominant-baseline="central" style="{F};font-weight:800;font-size:32px" fill="{col}">{testo}</text>')


def fermo(xc, y):
    return f'<text x="{xc:.1f}" y="{y - 20}" text-anchor="middle" dominant-baseline="central" style="{F};font-weight:700;font-size:30px" fill="{MUTED}">fermo</text>'


def binario(VW, suolo):
    return f'<line x1="10" y1="{suolo}" x2="{VW - 10}" y2="{suolo}" stroke="#A8B8D8" stroke-width="5" stroke-linecap="round"/>'


def scena(stato, w=820, VW=920, VH=230, VY=15):
    """stato: 'prima' (A a 3 m/s, B fermo), 'attaccati' (insieme a 2 m/s), 'elastico' (A a 1 m/s, B a 4 m/s).
    Frecce in scala: 50 px per 1 m/s."""
    suolo = VH - 14
    yv = suolo - 30 - 86 - 30
    out = [f'<svg width="{w}" height="{w * (VH - VY) / VW:.0f}" viewBox="0 {VY} {VW} {VH - VY}" style="flex:none" xmlns="http://www.w3.org/2000/svg">', binario(VW, suolo)]
    if stato == 'prima':
        out.append(carrello(40, suolo, 200, 'A · 2 kg', SKY))
        out.append(vel(140, yv, 150, '3 m/s'))
        out.append(carrello(600, suolo, 170, 'B · 1 kg', HL))
        out.append(fermo(685, yv))
    elif stato == 'attaccati':
        out.append(carrello(300, suolo, 200, 'A · 2 kg', SKY))
        out.append(carrello(500, suolo, 170, 'B · 1 kg', HL))
        out.append(vel(500, yv, 100, '2 m/s'))
    else:
        out.append(carrello(150, suolo, 200, 'A · 2 kg', SKY))
        out.append(vel(250, yv, 50, '1 m/s'))
        out.append(carrello(560, suolo, 170, 'B · 1 kg', HL))
        out.append(vel(645, yv, 200, '4 m/s'))
    out.append('</svg>')
    return "".join(out)


def deco_carrelli(w=640, VW=700, VH=260):
    suolo = VH - 20
    return (f'<svg width="{w}" height="{w * VH / VW:.0f}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">'
            + carrello(30, suolo, 250, '', '', True) + carrello(420, suolo, 210, '', '', True)
            + freccia(110, 60, 330, 60, SKY, 8, 30) + '</svg>')


def riquadro_scene(*righe, w=640):
    """Card con una o più scene, ognuna con la sua etichetta (PRIMA, DOPO)."""
    parti = ""
    for k, (etich, st) in enumerate(righe):
        bordo = "border-top:2px solid #EEF2F6;" if k else ""
        parti += f"""<div style="{bordo}padding:12px 0 6px">
  <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{BLUE}">{etich}</div>
  <div style="display:flex;justify-content:center;margin-top:4px">{scena(st, w=w)}</div></div>"""
    return f'<div class="card" style="margin-top:20px;padding:10px 40px 10px">{parti}</div>'


# ------------------------------------------------ slide
def cover():
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:50px;bottom:70px;opacity:.95">{deco_carrelli(w=600)}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Fisica 1</span>
  <div class="display" style="font-size:130px;margin-top:40px">Gli {hl('urti')}</div>
  <div class="display" style="font-size:62px;margin-top:30px;color:{BLUE}">La quantità di moto<br>si conserva, l'energia<br>non sempre</div>
  <div class="body" style="margin-top:36px;color:{MUTED};max-width:640px">La quantità di moto, i tipi di urto, l'esempio dei due carrelli e 3 errori da evitare.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_quantita():
    righe = (riga_g(m(i_('p'), size=40), 'È un vettore', 'ha la direzione e il verso della velocità', chip_w=250)
             + riga_g(f"<span>{i_('F')}</span><span>Δ{i_('t')}</span><span>=</span><span>Δ{i_('p')}</span>", "L'impulso",
                      'la forza media per il tempo in cui agisce cambia la quantità di moto', chip_w=250)
             + riga_g(f"<span>Σ</span>{g('F', 'est')}<span>=</span><span>0</span>", 'Si conserva',
                      'se la risultante delle forze esterne è nulla', True, chip_w=250))
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">La quantità di {hl('moto')}</div>
  <div class="body" style="margin-top:18px;font-size:33px;line-height:1.36;color:#344054">È la grandezza che comanda negli urti: la massa per la velocità.</div>
  {card_formula(m(i_('p'), eq(), i_('m'), i_('v'), size=84), "Si misura in kg·m/s.", top=26, pad="30px 40px")}
  <div class="card" style="margin-top:22px;padding:4px 36px">{righe}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_conserva():
    tipi = (riga_chi("<b>Elastico</b>: nessuna deformazione permanente", "si conserva")
            + riga_chi("<b>Anelastico</b>: una parte va in deformazione e calore", "diminuisce")
            + riga_chi("<b>Completamente anelastico</b>: restano attaccati", "cala di più", True))
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Il metodo')}
  <div class="display" style="font-size:86px;margin-top:30px">Nell'urto si {hl('conserva')}</div>
  <div class="body" style="margin-top:18px;font-size:32px;line-height:1.36;color:#344054">L'urto dura pochissimo: peso e attrito, in quel tempo, contano poco. La quantità di moto totale prima è uguale a quella dopo:</div>
  {card_formula(CONSERVA, "Con ′ le velocità dopo l'urto. Vale in ogni urto, con i segni.", top=24, pad="32px 30px")}
  <div style="margin-top:30px;font-weight:800;font-size:24px;letter-spacing:.14em;color:{BLUE}">L'ENERGIA CINETICA INVECE DIPENDE DALL'URTO</div>
  <div class="card" style="margin-top:14px;padding:4px 40px">{tipi}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_attaccati():
    righe = (calcolo('PRIMA', m(i_('p'), eq(), s_('2 · 3 + 1 · 0'), eq(), ris('6 kg·m/s'), size=36))
             + calcolo('DOPO, INSIEME', m(s_('(2 + 1)'), V1, eq(), s_('6'), s_('→'), ris(f"{V1} = 2 m/s", True), size=36))
             + calcolo(f"L'ENERGIA CINETICA · ½ {i_('m')} {i_('v')}²", m(s_('9 J'), s_('→'), s_('6 J'), ris('persi 3 J'), size=36))
             .replace('border-bottom:2px solid #EEF2F6', 'border-bottom:none'))
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esempio</span>
  <div class="display" style="font-size:84px;margin-top:26px">Restano {hl('attaccati')}</div>
  <div class="body" style="margin-top:14px;font-size:30px;line-height:1.36;color:#344054">A corre a 3 m/s e urta B, fermo. Si agganciano e ripartono insieme: a che velocità? Attrito trascurabile.</div>
  {riquadro_scene(('PRIMA', 'prima'), ('DOPO', 'attaccati'))}
  <div class="card" style="margin-top:18px;padding:6px 40px 6px">{righe}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_elastico():
    fa = m(vd('A'), eq(), frac(f"{MA} − {MB}", f"{MA} + {MB}"), VA, eq(), frac('1', '3'), s_('· 3'), eq(), ris('1 m/s'), size=34)
    fb = m(vd('B'), eq(), frac(f"2 {MA}", f"{MA} + {MB}"), VA, eq(), frac('4', '3'), s_('· 3'), eq(), ris('4 m/s', True), size=34)
    formule = (calcolo('IL CARRELLO A', fa) + calcolo('IL CARRELLO B', fb).replace('border-bottom:2px solid #EEF2F6', 'border-bottom:none'))
    controllo = (calcolo('IL CONTROLLO · QUANTITÀ DI MOTO', m(s_('2 · 1 + 1 · 4'), eq(), ris('6 kg·m/s'), s_('✓'), size=34))
                 + calcolo('IL CONTROLLO · ENERGIA CINETICA', m(s_('½ · 2 · 1² + ½ · 1 · 4²'), eq(), s_('1 J + 8 J'), eq(), ris('9 J'), s_('✓'), size=34))
                 .replace('border-bottom:2px solid #EEF2F6', 'border-bottom:none'))
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esempio</span>
  <div class="display" style="font-size:84px;margin-top:26px">Se l'urto è {hl('elastico')}</div>
  <div class="body" style="margin-top:14px;font-size:30px;line-height:1.36;color:#344054">Stessi carrelli, ma si separano: si conservano quantità di moto ed energia. Con B fermo, in un urto frontale:</div>
  <div class="card" style="margin-top:18px;padding:2px 40px 2px">{formule}</div>
  {riquadro_scene(('DOPO', 'elastico'), w=540).replace('margin-top:20px', 'margin-top:16px')}
  <div class="card" style="margin-top:16px;padding:2px 40px 2px">{controllo}</div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:30px">3 errori che<br>costano {hl('punti')}</div>
  {errore(1, "L'energia in ogni urto", "Se i carrelli restano attaccati, l'energia cinetica cala: usarla dà <span style='white-space:nowrap'>√6 ≈ 2,45 m/s</span> invece di 2 m/s. Negli urti parti dalla quantità di moto.")}
  {errore(2, "I segni dimenticati", f"Scegli un verso positivo: chi va nell'altro verso ha velocità negativa. A a +3 m/s e B a −3 m/s, attaccati: <span style='white-space:nowrap'>{i_('v')}′ = (6 − 3) / 3 = 1 m/s</span>, non 3 m/s.")}
  {errore(3, "I moduli sommati", "Nel piano la quantità di moto si conserva come vettore: scrivi un'equazione per l'asse x e una per l'asse y.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c47():
    jobs = [("C47_urti_1", cover()), ("C47_urti_2", s_quantita()), ("C47_urti_3", s_conserva()),
            ("C47_urti_4", s_attaccati()), ("C47_urti_5", s_elastico()), ("C47_urti_6", s_errori())]
    jobs.append(("C47_urti_7", cta_blu(f'7/{TOT}', 'Fisica 1', f"Un urto<br>non {hl('torna')}?",
                                       "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                       "Mandalo a chi deve dare Fisica 1")))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def riga_s(ok, titolo, sotto, esito, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:30px;padding:30px 0;{bordo}">
  {segno(ok, 76)}
  <div style="flex:1"><div style="font-weight:800;font-size:40px;line-height:1.2;color:{INK}">{titolo}</div>
  <div style="font-weight:600;font-size:32px;color:{MUTED};margin-top:8px">{sotto}</div></div>
  <div style="font-weight:800;font-size:34px;text-align:right;color:{BLUE if ok else ROSSO}">{esito}</div></div>"""


def story_conserva():
    return f"""<div class="card" style="margin-top:50px;padding:10px 46px">
  {riga_s(True, 'Quantità di moto', 'in ogni urto', 'si conserva')}
  {riga_s(True, 'Energia cinetica', 'urto elastico', 'si conserva')}
  {riga_s(False, 'Energia cinetica', 'restano attaccati', 'cala', True)}
</div>"""


def story_controllo():
    def riga(etich, valore, esito, col, ultimo=False):
        bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
        return f"""<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;padding:28px 0;{bordo}">
  <div style="font-weight:700;font-size:38px;color:{INK}">{etich}</div>
  <div style="display:flex;align-items:center;gap:22px"><span style="font-family:InterX;font-weight:800;font-size:44px;color:{INK}">{valore}</span>
  <span style="font-weight:800;font-size:32px;color:{col}">{esito}</span></div></div>"""
    return f"""<div class="card" style="margin-top:44px;padding:10px 46px">
  {riga('Prima', '9 J', '', MUTED)}
  {riga('Attaccati', '6 J', '✓ cala', BLUE)}
  {riga('Elastico', '9 J', '✓ uguale', BLUE)}
  {riga('Ti viene di più?', '> 9 J', '✗ errore', ROSSO, True)}
</div>"""


# 1 riprende il post, 2 consiglio pratico sulla stessa materia, 3 invito a prenotare
STORIES = {
    'G47_story_1': lambda: story('Dal nuovo post', f"Urti: cosa<br>si {hl('conserva')}",
                                 story_conserva()
                                 + testo_muto("Negli urti parti sempre dalla quantità di moto. L'esempio dei due carrelli e 3 errori da evitare sono nel nuovo post.", 44), 116),
    'G47_story_2': lambda: story('Consiglio pratico', f"Il controllo<br>dell'{hl('energia')}",
                                 testo_muto("Finito l'esercizio, calcola l'energia cinetica prima e dopo l'urto. Per i carrelli del post:", 40)
                                 + story_controllo()
                                 + scheda("se dopo l'urto l'energia è più grande di prima, ricontrolla i segni. Vale per gli urti, non per le esplosioni.", 40), 116),
    'G47_story_3': lambda: blu('Fisica 1', f"Un urto<br>non {hl('torna')}?",
                               "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=120),
}


def posts():
    return [(n, h, PW, PH) for n, h in c47()]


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
