# Reel e stories del 26/12/2026 (C38, G38): Informatica per l'ingegneria · 5 schemi che tornano in ogni esercizio, in 20 secondi.
# Santo Stefano: tono leggero (solo nella caption). Unico Reel della settimana, legato alla prima materia prioritaria,
# con la musica originale. Solo pseudocodice come in C18, C27 e C33, nessuna sintassi di un linguaggio preciso.
# Schemi: somma, conteggio, massimo, ricerca, scambio di due variabili, ognuno con l'errore tipico.
# Pseudocodice ricontrollato due volte. Niente esonero (Informatica non lo ha), niente date, prezzi o nomi di tutor.
#
# Uso: python3 build_c38.py fermi|reel|stories|tutto
# Uscita: png/C38_reel.mp4, png/C38_reel_copertina.png (+ fermi immagine), png/G38_story_*.png
import asyncio
import pathlib
import subprocess
import sys
import tempfile
from playwright.async_api import async_playwright
from brand import *
from render import render
import build_stories as S
from build_stories_g2_g4 import blu, carta, url_pill, scheda
from build_g6_g12 import elenco, testo_muto
from build_c27 import segno, MONO

ROOT = pathlib.Path(__file__).resolve().parent
FPS = 30
W, H = 1080, 1920
SW, SH = S.W, S.H
hl = S.hl
OFFSET_MUSICA = "35"
MENO = "−"


def k(t):
    """parola chiave del pseudocodice, in blu"""
    return f'<span style="color:{BLUE}">{t}</span>'


PER = f"{k('per ogni')} x {k('di')} a:"


def se(cond):
    return f"{k('se')} {cond} {k('allora')}"


# ------------------------------------------------ i 5 schemi (ricontrollati due volte)
# (titolo, a cosa serve, righe (rientro, testo), errore tipico)
SCHEMI = [
    ("La somma", "Somma gli elementi di a", [
        (0, "s ← 0"),
        (0, PER),
        (1, "s ← s + x"),
    ], "s ← 0 va prima del ciclo: dentro, si azzera a ogni giro."),
    ("Il conteggio", "Conta gli elementi positivi", [
        (0, "c ← 0"),
        (0, PER),
        (1, se("x > 0")),
        (2, "c ← c + 1"),
    ], "Per contare aggiungi 1, non x."),
    ("Il massimo", "Trova l'elemento più grande", [
        (0, "m ← primo elemento di a"),
        (0, PER),
        (1, se("x > m")),
        (2, "m ← x"),
    ], "Parti dal primo elemento, non da 0: i valori potrebbero essere tutti negativi."),
    ("La ricerca", "Il valore k è in a?", [
        (0, "trovato ← falso"),
        (0, PER),
        (1, se("x = k")),
        (2, "trovato ← vero"),
    ], f"Niente «<span style=\"color:{HL}\">altrimenti</span> trovato ← falso»: conterebbe solo l'ultimo elemento."),
    ("Lo scambio", "Scambia i valori di x e y", [
        (0, "t ← x"),
        (0, "x ← y"),
        (0, "y ← t"),
    ], "Senza t, dopo x ← y il vecchio valore di x è perso."),
]


def avviso(d=58):
    """errore tipico: «!» giallo (la ✗ rossa sembrerebbe bocciare il consiglio)"""
    return f'<div style="flex:none;width:{d}px;height:{d}px;border-radius:18px;background:{HL};color:{INK};display:flex;align-items:center;justify-content:center;font-family:InterX,sans-serif;font-weight:900;font-size:{int(d * .62)}px">!</div>'


def codice_card(righe, size=54, pad="34px 48px"):
    corpo = "".join(f'<div class="rg" style="padding-left:{ind * 60}px;white-space:nowrap">{t}</div>' for ind, t in righe)
    return f"""<div class="card" style="padding:{pad}">
  <div style="font-family:{MONO};font-weight:700;font-size:{size}px;line-height:1.6;color:{INK}">{corpo}</div>
</div>"""


HOOK, TAPPA, END = 2.4, 3.2, 3.0


def reel_html():
    n = len(SCHEMI)
    blocchi = ""
    for i, (titolo, sotto, righe, errore) in enumerate(SCHEMI):
        blocchi += f"""<div class="stage" id="st{i}" style="position:absolute;left:80px;right:120px;top:540px;opacity:0">
  <div class="lab" style="font-family:'InterD';font-weight:900;font-size:92px;letter-spacing:-0.03em;color:{HL};line-height:1">{titolo}</div>
  <div class="sub" style="font-weight:700;font-size:40px;color:rgba(255,255,255,.88);margin-top:22px">{sotto}</div>
  <div style="margin-top:40px">{codice_card(righe)}</div>
  <div class="err" style="display:flex;align-items:flex-start;gap:24px;margin-top:36px">
    {avviso(58)}
    <div style="font-weight:700;font-size:40px;line-height:1.3;color:#fff">{errore}</div>
  </div>
</div>"""
    dots = "".join(f'<div id="dt{i}" style="flex:1;height:14px;border-radius:7px;background:rgba(255,255,255,.22)"></div>' for i in range(n))
    total = HOOK + TAPPA * n + END
    return total, n, f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><style>{base_css()}
.gridbg{{background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:54px 54px}}
</style></head><body>
<div class="frame night" style="width:{W}px;height:{H}px">
  <div class="gridbg" style="position:absolute;inset:0"></div>
  <div style="position:absolute;left:80px;right:120px;top:250px;display:flex;align-items:center;gap:18px;color:#fff">{symbol_cap(bg=BLUE, size=60)}<span style="font-weight:800;font-size:30px">Ripeti al Poliba</span>
    <span id="timer" style="margin-left:auto;font-family:'InterD';font-weight:900;font-size:40px;color:{HL};background:rgba(255,216,77,.14);padding:10px 26px;border-radius:999px;font-variant-numeric:tabular-nums">0:20</span></div>
  <div id="hook" style="position:absolute;left:80px;right:120px;top:520px">
    <span class="pill on-night">Informatica per l'ingegneria</span>
    <div class="display" style="font-size:104px;margin-top:44px;color:#fff">5 schemi che<br>tornano in ogni<br>{hl('esercizio')}</div>
    <div class="body" style="margin-top:44px;font-size:44px;color:rgba(255,255,255,.9)">In 20 secondi. Fermalo dove ti serve.</div>
    <div style="margin-top:22px;font-weight:700;font-size:34px;color:{HL}">In pseudocodice: valgono in ogni linguaggio.</div>
  </div>
  <div id="dots" style="position:absolute;left:80px;right:120px;top:450px;display:flex;gap:16px;opacity:0">{dots}</div>
  {blocchi}
  <div id="end" style="position:absolute;left:80px;right:120px;top:520px;opacity:0">
    <span class="pill on-night">Informatica per l'ingegneria</span>
    <div class="display" style="font-size:112px;margin-top:44px;color:#fff">Salvalo per il<br>prossimo<br>{hl('esercizio')}</div>
    <div class="body" style="margin-top:36px;font-size:44px;color:rgba(255,255,255,.92)">E mandalo a chi deve dare Informatica per l'ingegneria.</div>
    <div class="card" style="margin-top:60px;padding:36px 44px;display:flex;align-items:center;gap:30px">
      {symbol_cap(bg=BLUE, size=110)}
      <div><div style="font-family:'InterD';font-weight:900;font-size:56px;color:{INK};letter-spacing:-0.02em">Ripeti al Poliba</div>
      <div style="font-weight:700;font-size:32px;color:{BLUE};margin-top:8px">prenota su ripetialpoliba.it · link in bio</div></div>
    </div>
  </div>
</div>
<script>
const HOOK={HOOK}, STAGE={TAPPA}, NT={n}, TOT={total};
const ease=x=>1-Math.pow(1-Math.min(Math.max(x,0),1),3);
const clamp=x=>Math.min(Math.max(x,0),1);
function setT(t){{
  const hook=document.getElementById('hook');
  const hIn=ease(t/0.5), hOut=clamp((t-(HOOK-0.3))/0.3);
  hook.style.opacity=Math.min(hIn,1-hOut);
  hook.style.transform=`translateY(${{(1-hIn)*60 - hOut*40}}px)`;
  const endStart=HOOK+STAGE*NT;
  document.getElementById('dots').style.opacity=(t>=HOOK-0.1 && t<endStart)?1:0;
  for(let i=0;i<NT;i++){{
    const s=HOOK+i*STAGE, lt=t-s, el=document.getElementById('st'+i);
    const inn=ease(lt/0.35), out=clamp((lt-(STAGE-0.25))/0.25);
    el.style.opacity=(lt>=0 && lt<STAGE)?Math.min(inn,1-out):0;
    el.querySelector('.lab').style.transform=`translateY(${{(1-inn)*50}}px)`;
    el.querySelectorAll('.rg').forEach((r,k)=>{{
      const q=ease((lt-0.15-0.16*k)/0.3);
      r.style.opacity=lt>=0?q:0;
      r.style.transform=`translateX(${{(1-q)*40}}px)`;
    }});
    const e=el.querySelector('.err'), qe=ease((lt-0.9)/0.35);
    e.style.opacity=lt>=0?qe:0;
    e.style.transform=`translateY(${{(1-qe)*30}}px)`;
    document.getElementById('dt'+i).style.background=(t>=s)?'{HL}':'rgba(255,255,255,.22)';
  }}
  const rest=Math.max(0,Math.ceil(20*(1-Math.max(0,t-HOOK)/(TOT-HOOK))));
  document.getElementById('timer').textContent='0:'+String(rest).padStart(2,'0');
  const end=document.getElementById('end'), eIn=ease((t-endStart)/0.5);
  end.style.opacity=t>=endStart?eIn:0;
  end.style.transform=`translateY(${{(1-eIn)*60}}px)`;
}}
function overflow(){{
  // elementi che escono dall'area sicura (80 px a sinistra, 120 px a destra) o finiscono sotto i 1500 px
  const out=[];
  document.querySelectorAll('.display,.card,.err,.rg').forEach(e=>{{
    const r=e.getBoundingClientRect();
    if(!r.width) return;
    if(r.right>{W}-110 || r.left<70 || r.bottom>1500) out.push(e.className+' '+Math.round(r.left)+'-'+Math.round(r.right)+' bottom '+Math.round(r.bottom));
  }});
  return out;
}}
setT(0);
</script></body></html>"""


async def frames(doc, total, out, n):
    hp = ROOT / "html" / "C38_reel.html"
    hp.write_text(doc, encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(device_scale_factor=1, viewport={"width": W, "height": H})
        await pg.goto(hp.as_uri())
        await pg.evaluate("document.fonts.ready")
        fermi = [("copertina", 1.4)] + [(f"tappa{i + 1}", HOOK + i * TAPPA + 1.8) for i in range(n)] + [("fine", total - 0.4)]
        for f, t in fermi:
            await pg.evaluate(f"setT({t})")
            fuori = await pg.evaluate("overflow()")
            if fuori:
                print("FUORI AREA", f, fuori)
            await pg.screenshot(path=str(ROOT / "png" / f"C38_reel_{f}.png"))
        if out is None:
            await b.close()
            return 0
        k_tot = int(total * FPS)
        for i in range(k_tot):
            await pg.evaluate(f"setT({i / FPS})")
            await pg.screenshot(path=str(out / f"f_{i:04d}.png"), type="png")
        await b.close()
    return k_tot


def reel(solo_fermi=False):
    total, n, doc = reel_html()
    if solo_fermi:
        asyncio.run(frames(doc, total, None, n))
        return
    with tempfile.TemporaryDirectory() as dd:
        out = pathlib.Path(dd)
        kk = asyncio.run(frames(doc, total, out, n))
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(out / "f_%04d.png"),
            "-ss", OFFSET_MUSICA, "-t", f"{total:.2f}", "-i", str(ROOT / "musica" / "lofi-norm.flac"),
            "-filter_complex", f"[1:a]afade=t=in:st=0:d=0.5,afade=t=out:st={total - 1.0:.2f}:d=1.0[a]",
            "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
            str(ROOT / "png" / "C38_reel.mp4"),
        ], check=True)
    print("C38 frames", kk, "secondi", round(total, 2))


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il Reel, 2 consiglio pratico (il massimo con valori tutti negativi), 3 invito a prenotare
def prova(ok, inizio, risultato, top):
    return f"""<div style="display:flex;align-items:center;gap:26px;margin-top:{top}px">
  {segno(ok, 62)}
  <div style="font-family:{MONO};font-weight:700;font-size:44px;color:{INK};white-space:nowrap">{inizio}</div>
  <div style="margin-left:auto;font-weight:800;font-size:40px;color:{BLUE if ok else '#B42318'};white-space:nowrap">→ {risultato}</div>
</div>"""


def massimo_card():
    return f"""<div class="card" style="margin-top:50px;padding:34px 44px 40px">
  <div style="font-weight:800;font-size:27px;letter-spacing:.14em;color:{BLUE}">PROVA CON a = [{MENO}3, {MENO}8, {MENO}1]</div>
  {prova(False, 'm ← 0', 'm = 0', 28)}
  {prova(True, 'm ← ' + MENO + '3', f'm = {MENO}1', 26)}
  <div style="font-weight:600;font-size:32px;line-height:1.35;color:{MUTED};margin-top:28px">Partendo da 0 il risultato non è nemmeno un elemento di a. Partendo dal primo elemento è giusto.</div>
</div>"""


STORIES = {
    'G38_story_1': lambda: carta('Nuovo Reel', f"5 schemi in<br>20 {hl('secondi')}",
                                 elenco(['La somma', 'Il conteggio', 'Il massimo', 'La ricerca', 'Lo scambio'],
                                        "Fermalo dove ti serve: lo pseudocodice di ognuno, con l'errore tipico, è nel nuovo Reel."), size=124),
    'G38_story_2': lambda: carta('Consiglio pratico', f"Il massimo parte<br>dal {hl('primo')}",
                                 massimo_card()
                                 + scheda("prova l'algoritmo anche con valori tutti negativi.", 30), size=108),
    'G38_story_3': lambda: blu("Informatica per l'ingegneria", f"Il codice non<br>{hl('torna')}?",
                               "Prenota un tutor che l'esame l'ha già passato. Lezioni individuali, online o in presenza.", url_pill(1300), size=124),
}


if __name__ == '__main__':
    cosa = sys.argv[1] if len(sys.argv) > 1 else 'tutto'
    if cosa == 'fermi':
        reel(solo_fermi=True)
    if cosa in ('tutto', 'reel'):
        reel()
    if cosa in ('tutto', 'stories'):
        render([(k_, f(), SW, SH) for k_, f in STORIES.items()])
    print('ok')
