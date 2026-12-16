# Post e stories del 19/12/2026 (C31, G31): Fisica 1 · Forze o energia? Quando conviene la conservazione.
# Segue C28 (il diagramma delle forze), recuperato il 18/12.
# Fisica ricontrollata due volte:
#   lavoro di una forza costante su uno spostamento rettilineo: L = F s cos θ (θ tra forza e spostamento);
#   teorema dell'energia cinetica (punto materiale): L_tot = ΔK, con K = ½ m v²;
#   energia potenziale: peso U = m g h (h = quota), molla U = ½ k x² (x = deformazione);
#   se lavorano solo forze conservative: K_i + U_i = K_f + U_f;
#   con l'attrito: E_f = E_i + L_a, con L_a = − F_a d < 0 (d = strada percorsa, F_a costante);
#   scivolo senza attrito, partenza da fermo: m g h = ½ m v²  →  v = √(2 g h);
#   h = 5 m, g ≈ 9,81 m/s²: v = √98,1 ≈ 9,9 m/s.
# Niente date, niente prezzi, niente nomi di tutor.
from brand import *
from render import render
import build_posts as P
from build_posts import top_bar, swipe
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import cta_blu, testo_muto, nota
from build_c19 import frac, ris, m
from build_c27 import segno, ROSSO, ROSSO_BG
from build_c30 import rad, CSS as C30_CSS
from build_c28 import freccia, etichetta

PW, PH = P.W, P.H          # post 1080x1350
SW, SH = S.W, S.H          # story 1080x1920
hl = P.hl
TOT = 8
F = "font-family:InterX,sans-serif"
CSS = C30_CSS + """
.m sub{font-size:.6em;line-height:0;position:relative;top:.32em;vertical-align:baseline}
"""


def i_(t):
    return f'<i>{t}</i>'


def sub(t):
    return f'<sub>{t}</sub>'


def eq():
    return '<span>=</span>'


def s_(t):
    return f'<span>{t}</span>'


MEZZO = frac('1', '2')
V2 = f"<span>{i_('v')}<sup>2</sup></span>"


def g(var, pedice):
    """Lettera con pedice, in un solo blocco (il contenitore .m separa i figli)."""
    return f'<span>{i_(var)}{sub(pedice)}</span>'


# ------------------------------------------------ disegno dello scivolo
def scivolo(w=820, deco=False, h_quota=True, palla_su=True, palla_giu=True, freccia_v=True):
    """Scivolo curvo che parte in alto a sinistra e finisce in piano a destra."""
    VW, VH = 900, 440
    top, suolo = 80, 400
    tr_fill, tr_stroke = ('none', SKY) if deco else (SKY, BLUE)
    out = [f'<svg width="{w}" height="{w * VH / VW:.0f}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">']
    curva = f"M110,{top} C330,{top} 380,{suolo} 600,{suolo} L860,{suolo}"
    out.append(f'<path d="{curva} L860,{suolo + 30} L110,{suolo + 30} Z" fill="{tr_fill}" stroke="none"/>')
    out.append(f'<path d="M110,{top} L110,{suolo + 30}" stroke="{tr_stroke}" stroke-width="6" stroke-linecap="round"/>')
    out.append(f'<path d="{curva}" fill="none" stroke="{tr_stroke}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    out.append(f'<line x1="20" y1="{suolo + 30}" x2="{VW - 20}" y2="{suolo + 30}" stroke="{tr_stroke if deco else "#A8B8D8"}" stroke-width="5" stroke-linecap="round"/>')
    r = 26
    if palla_su:
        out.append(f'<circle cx="150" cy="{top - r - 3}" r="{r}" fill="{"none" if deco else HL}" stroke="{tr_stroke if deco else INK}" stroke-width="6"/>')
    if palla_giu and not deco:
        out.append(f'<circle cx="700" cy="{suolo - r - 3}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="6"/>')
        if freccia_v:
            out.append(freccia(735, suolo - r - 3, 850, suolo - r - 3, BLUE, 8, 26))
            out.append(etichetta(800, suolo - r - 50, 'v', BLUE, 42))
    if h_quota and not deco:
        x = 58
        out.append(f'<line x1="{x - 18}" y1="{top}" x2="{x + 18}" y2="{top}" stroke="{INK}" stroke-width="4"/>')
        out.append(f'<line x1="{x - 18}" y1="{suolo}" x2="{x + 18}" y2="{suolo}" stroke="{INK}" stroke-width="4"/>')
        out.append(freccia(x, top + (suolo - top) / 2, x, top + 4, INK, 4, 18))
        out.append(freccia(x, top + (suolo - top) / 2, x, suolo - 4, INK, 4, 18))
        out.append(f'<rect x="{x - 26}" y="{top + (suolo - top) / 2 - 30}" width="52" height="60" fill="#fff"/>')
        out.append(etichetta(x, top + (suolo - top) / 2, 'h', INK, 44))
        out.append(f'<line x1="{x + 18}" y1="{suolo}" x2="600" y2="{suolo}" stroke="{MUTED}" stroke-width="3" stroke-dasharray="8 9"/>')
    out.append('</svg>')
    return "".join(out)


# ------------------------------------------------ pezzi delle slide
def testa(i, pill, size=150):
    return f"""<div style="display:flex;align-items:flex-end;justify-content:space-between">
    <span class="pill on-paper">{pill}</span>
    <div class="display" style="font-size:{size}px;color:{BLUE};line-height:.8">0{i}</div>
  </div>"""


def card_formula(html, sotto=None, top=34, pad="34px 40px"):
    s = f'<div style="font-weight:600;font-size:28px;line-height:1.38;color:{MUTED};margin-top:22px;text-align:center">{sotto}</div>' if sotto else ""
    return f'<div class="card" style="margin-top:{top}px;padding:{pad};display:flex;flex-direction:column;align-items:center">{html}{s}</div>'


def riga_caso(chip, titolo, testo, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    return f"""<div style="display:flex;align-items:center;gap:26px;padding:20px 0;{bordo}">
  <div style="flex:none;width:170px;text-align:center;background:{SKY};color:{BLUE};border-radius:22px;padding:16px 0;font-family:InterX;font-weight:800;font-size:31px">{chip}</div>
  <div><div style="font-weight:800;font-size:33px;color:{INK}">{titolo}</div>
  <div style="font-weight:600;font-size:27px;line-height:1.32;color:#344054;margin-top:2px">{testo}</div></div></div>"""


def strada(t, tipo):
    bg, col = (SKY, BLUE) if tipo == 'e' else (HL, INK)
    return f'<span style="flex:none;display:inline-block;background:{bg};color:{col};font-weight:800;font-size:25px;letter-spacing:.06em;padding:10px 20px;border-radius:999px;text-transform:uppercase">{t}</span>'


def riga_domanda(domanda, chip, tipo, nota_=None, ultimo=False):
    bordo = "" if ultimo else "border-bottom:2px solid #EEF2F6;"
    n = f'<div style="font-weight:600;font-size:26px;line-height:1.3;color:{MUTED};margin-top:6px">{nota_}</div>' if nota_ else ""
    return f"""<div style="display:flex;align-items:center;justify-content:space-between;gap:24px;padding:22px 0;{bordo}">
  <div><div style="font-weight:800;font-size:32px;line-height:1.25;color:{INK}">{domanda}</div>{n}</div>
  {strada(chip, tipo)}</div>"""


def errore(n, titolo, spiega):
    return f"""<div class="card" style="margin-top:24px;padding:28px 44px 30px">
  <div style="display:flex;align-items:center;gap:20px">
    <span style="flex:none;display:inline-block;background:{HL};color:{INK};font-weight:800;font-size:24px;letter-spacing:.14em;padding:10px 22px;border-radius:999px">ERRORE {n}</span>
    <span style="font-weight:800;font-size:33px;color:{INK}">{titolo}</span>
  </div>
  <div style="font-weight:600;font-size:29px;line-height:1.38;color:#344054;margin-top:18px">{spiega}</div>
</div>"""


# formule ricorrenti
L_FORMULA = m(i_('L'), eq(), i_('F'), i_('s'), s_('cos'), i_('θ'), size=60)
K_FORMULA = m(i_('K'), eq(), MEZZO, i_('m'), V2, size=60)
TEOREMA = m(g('L', 'tot'), eq(), f"<span>Δ{i_('K')}</span>", eq(), g('K', 'f'), s_('−'), g('K', 'i'), size=46)
CONSERVA = m(g('K', 'i'), s_('+'), g('U', 'i'), eq(), g('K', 'f'), s_('+'), g('U', 'f'), size=50)
ATTRITO = m(g('E', 'f'), eq(), g('E', 'i'), s_('+'), g('L', 'a'), size=50)


# ------------------------------------------------ slide
def cover():
    deco = scivolo(w=860, deco=True)
    inner = f"""{top_bar(f'1/{TOT}', 'paper')}
<div style="position:absolute;right:-90px;bottom:20px;opacity:.95">{deco}</div>
<div style="position:absolute;left:80px;right:80px;top:220px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Fisica 1</span>
  <div class="display" style="font-size:118px;margin-top:40px">Forze o<br>{hl('energia')}?</div>
  <div class="display" style="font-size:62px;margin-top:26px;color:{BLUE}">Quando conviene<br>la conservazione</div>
  <div class="body" style="margin-top:36px;color:{MUTED};max-width:820px">Lavoro, energia cinetica e potenziale e l'esempio dello scivolo.</div>
</div>
<div style="position:absolute;left:80px;bottom:110px">{swipe(BLUE, '#fff')}</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_lavoro():
    casi = (riga_caso('θ &lt; 90°', f"{i_('L')} &gt; 0: la forza aiuta il moto", "come il peso di un corpo che scende")
            + riga_caso('θ = 90°', f"{i_('L')} = 0", "come la normale su una superficie ferma")
            + riga_caso('θ &gt; 90°', f"{i_('L')} &lt; 0: la forza frena", "come l'attrito su un piano fermo", True))
    inner = f"""{top_bar(f'2/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(1, 'Le basi')}
  <div class="display" style="font-size:86px;margin-top:30px">Il {hl('lavoro')}</div>
  {card_formula(L_FORMULA, f"forza costante e spostamento rettilineo,<br>con {i_('θ')} l'angolo tra forza e spostamento", 30, "34px 40px 30px")}
  <div class="card" style="margin-top:24px;padding:6px 40px">{casi}</div>
  {nota("Si misura in joule: 1 J = 1 N · 1 m.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_cinetica():
    inner = f"""{top_bar(f'3/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(2, 'Le basi')}
  <div class="display" style="font-size:86px;margin-top:30px">L'energia {hl('cinetica')}</div>
  {card_formula(K_FORMULA, "l'energia di un corpo in movimento", 30)}
  <div class="card" style="margin-top:24px;padding:34px 44px 34px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{BLUE}">IL TEOREMA DELL'ENERGIA CINETICA</div>
    <div style="margin-top:24px;display:flex;justify-content:center">{TEOREMA}</div>
    <div style="font-weight:600;font-size:30px;line-height:1.38;color:#344054;margin-top:24px">Il lavoro di tutte le forze, sommato, è uguale alla variazione di energia cinetica.</div>
  </div>
  {nota("Per un punto materiale vale sempre, anche con l'attrito: basta mettere nel conto il lavoro di ogni forza.", MUTED, 28)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_conservazione():
    pot = (f"""<div style="display:flex;gap:22px;margin-top:24px">
  <div class="card" style="flex:1;padding:26px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">
    <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">PESO</div>
    {m(i_('U'), eq(), i_('m'), i_('g'), i_('h'), size=44)}
    <div style="font-weight:600;font-size:25px;color:{MUTED}">{i_('h')} = quota</div></div>
  <div class="card" style="flex:1;padding:26px 20px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px">
    <div style="font-weight:800;font-size:22px;letter-spacing:.14em;color:{MUTED}">MOLLA</div>
    {m(i_('U'), eq(), MEZZO, i_('k'), f"<span>{i_('x')}<sup>2</sup></span>", size=44)}
    <div style="font-weight:600;font-size:25px;color:{MUTED}">{i_('x')} = deformazione</div></div>
</div>""")
    inner = f"""{top_bar(f'4/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(3, 'Le basi')}
  <div class="display" style="font-size:86px;margin-top:30px">La {hl('conservazione')}</div>
  {pot}
  <div class="card" style="margin-top:24px;padding:28px 44px 30px">
    <div style="font-weight:800;font-size:23px;letter-spacing:.14em;color:{BLUE}">SE LAVORANO SOLO PESO E MOLLE</div>
    <div style="margin-top:22px;display:flex;justify-content:center">{CONSERVA}</div>
    <div style="border-top:2px solid #EEF2F6;margin-top:28px;padding-top:24px;font-weight:800;font-size:23px;letter-spacing:.14em;color:{ROSSO}">SE C'È ATTRITO</div>
    <div style="margin-top:22px;display:flex;justify-content:center">{ATTRITO}</div>
    <div style="font-weight:600;font-size:27px;line-height:1.35;color:{MUTED};margin-top:18px;text-align:center">{i_('E')} = {i_('K')} + {i_('U')} è l'energia meccanica, {i_('L')}{sub('a')} è negativo</div>
  </div>
  {nota("Lo zero delle quote lo scegli tu: contano solo le differenze.", MUTED, 26)}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_scelta():
    righe = (riga_domanda("Chiede una velocità o un'altezza?", 'Energia', 'e')
             + riga_domanda("Il percorso è curvo, come<br>uno scivolo o un pendolo?", 'Energia', 'e', "senza attrito contano solo le quote")
             + riga_domanda("Chiede il tempo<br>o l'accelerazione?", 'Forze', 'f')
             + riga_domanda("Chiede una forza, come<br>la tensione o la normale?", 'Forze', 'f', None, True))
    inner = f"""{top_bar(f'5/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  {testa(4, 'La scelta')}
  <div class="display" style="font-size:86px;margin-top:30px">Forze o {hl('energia')}?</div>
  <div class="body" style="margin-top:18px;font-size:34px;color:#344054">Prima di partire, chiediti cosa vuole il testo.</div>
  <div class="card" style="margin-top:28px;padding:4px 40px">{righe}</div>
  {nota("Spesso servono tutte e due: l'energia per la velocità, Newton per la forza in quel punto.", MUTED, 26).replace('font-size:31px', 'font-size:29px')}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_esempio():
    passaggio1 = m(s_('0'), s_('+'), i_('m'), i_('g'), i_('h'), eq(), MEZZO, i_('m'), V2, s_('+'), s_('0'), size=42)
    passaggio2 = m(ris(f"{i_('v')} = " + rad(f"2 {i_('g')} {i_('h')}")), size=44)
    inner = f"""{top_bar(f'6/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Esempio</span>
  <div class="display" style="font-size:84px;margin-top:30px">Lo {hl('scivolo')}</div>
  <div class="body" style="margin-top:18px;font-size:31px;line-height:1.36;color:#344054">Un corpo parte da fermo da un'altezza {i_('h')} e scende lungo uno scivolo senza attrito. Con che velocità arriva in fondo?</div>
  <div class="card" style="margin-top:24px;padding:26px 30px 8px;display:flex;justify-content:center">{scivolo(w=680)}</div>
  <div class="card" style="margin-top:22px;padding:26px 40px 28px;display:flex;flex-direction:column;align-items:center;gap:22px">
    {passaggio1}
    {passaggio2}
    <div style="font-weight:600;font-size:27px;line-height:1.35;color:{MUTED};text-align:center">La massa si semplifica e la forma dello scivolo non conta.<br><span style="white-space:nowrap">Con {i_('h')} = 5 m: {i_('v')} ≈ 9,9 m/s.</span></div>
  </div>
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def s_errori():
    inner = f"""{top_bar(f'7/{TOT}', 'paper')}
<div style="position:absolute;left:80px;right:80px;top:200px;display:flex;flex-direction:column">
  <span class="pill on-paper" style="align-self:flex-start">Occhio</span>
  <div class="display" style="font-size:84px;margin-top:30px">3 errori che<br>costano {hl('punti')}</div>
  {errore(1, "Conservare con l'attrito", f"Con l'attrito l'energia meccanica diminuisce: scrivi <span style='white-space:nowrap'>{i_('E')}{sub('f')} = {i_('E')}{sub('i')} + {i_('L')}{sub('a')}</span>, con {i_('L')}{sub('a')} negativo.")}
  {errore(2, f"{i_('h')} = lunghezza dello scivolo", f"In {i_('m')} {i_('g')} {i_('h')} conta il dislivello, cioè la differenza di quota, non la strada percorsa.")}
  {errore(3, "Il tempo con l'energia", "Il bilancio dà velocità e quote, non quanto ci mette il corpo: per il tempo servono le forze e le leggi del moto.")}
</div>"""
    return page(inner, PW, PH, "paper", CSS)


def c31():
    jobs = [("C31_energia_1", cover()), ("C31_energia_2", s_lavoro()), ("C31_energia_3", s_cinetica()),
            ("C31_energia_4", s_conservazione()), ("C31_energia_5", s_scelta()), ("C31_energia_6", s_esempio()),
            ("C31_energia_7", s_errori())]
    jobs.append(("C31_energia_8", cta_blu(f'8/{TOT}', 'Fisica 1', f"Gli esercizi<br>non {hl('tornano')}?",
                                          "Prenota un tutor di Fisica 1 che l'esame l'ha già passato. Lezioni individuali, online o in presenza.",
                                          "Mandalo a chi deve dare Fisica 1").replace('font-size:118px', 'font-size:112px')))
    return jobs


# ------------------------------------------------ stories (1080x1920)
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', CSS + '</style>', 1)


def story_velocita():
    return f"""<div class="card" style="margin-top:56px;padding:30px 40px 34px;display:flex;flex-direction:column;align-items:center;gap:26px">
  {scivolo(w=760)}
  {m(i_('m'), i_('g'), i_('h'), eq(), MEZZO, i_('m'), V2, size=54)}
  {m(ris(f"{i_('v')} = " + rad(f"2 {i_('g')} {i_('h')}")), size=56)}
</div>"""


def story_attrito():
    return f"""<div class="card" style="margin-top:56px;padding:40px 44px 40px;display:flex;flex-direction:column;align-items:center;gap:28px">
  {m(g('E', 'f'), eq(), g('E', 'i'), s_('+'), g('L', 'a'), size=66)}
  {m(g('L', 'a'), eq(), s_('−'), g('F', 'a'), i_('d'), size=58)}
  <div style="font-weight:600;font-size:36px;line-height:1.36;color:{MUTED};text-align:center">con {i_('d')} la strada percorsa:<br>il lavoro dell'attrito è negativo</div>
</div>"""


STORIES = {
    'G31_story_1': lambda: story('Forze o energia?', f"Chiede una<br>{hl('velocità')}?",
                                 testo_muto("Se il testo chiede una velocità o un'altezza, e non il tempo, prova con l'energia.", 44)
                                 + story_velocita()
                                 + testo_muto("Le altre domande sono nel nuovo post.", 40), 112),
    'G31_story_2': lambda: story('Errore tipico', f"C'è {hl('attrito')}?",
                                 testo_muto("Allora l'energia meccanica non si conserva: diminuisce.", 44)
                                 + story_attrito()
                                 + scheda(f"per l'attrito conta la strada percorsa {i_('d')}, per il peso solo il dislivello {i_('h')}.", 40), 116),
    'G31_story_3': lambda: blu('Fisica 1', f"Gli esercizi<br>non {hl('tornano')}?",
                               "Prenota un tutor di Fisica 1 che l'esame l'ha già passato.", url_pill(1180), size=124),
}


def posts():
    return [(n, h, PW, PH) for n, h in c31()]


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
