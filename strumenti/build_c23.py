# Reel e stories del 9/12/2026 (C23, G23): Analisi 1 · Le derivate fondamentali in 20 secondi.
# Unico Reel della settimana, con la musica originale. Formule ricontrollate due volte
# (calendario: «formule da ricontrollare due volte»). Niente date, prezzi o nomi di tutor.
#
# Uso: python3 build_c23.py reel|stories|tutto
# Uscita: png/C23_reel.mp4, png/C23_reel_copertina.png (+ fermi immagine), png/G23_story_*.png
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
from build_g6_g12 import testo_muto
from build_c19 import MATH_CSS, frac, m, uguale, X

ROOT = pathlib.Path(__file__).resolve().parent
FPS = 30
W, H = 1080, 1920
SW, SH = S.W, S.H
hl = S.hl
OFFSET_MUSICA = "22"

EXTRA_CSS = f"""
.rb{{color:{BLUE};font-weight:700}}
.rb.giallo{{background:{HL};color:{INK};border-radius:.25em;padding:.12em .3em}}
.pr{{margin-left:-.12em}}
.pf{{margin-left:.07em;margin-right:.03em;font-weight:700}}
"""

N = '<i>n</i>'
A = '<i>a</i>'
F, G = '<i>f</i>', '<i>g</i>'
P = '<span class="pr">′</span>'            # apice dopo una parentesi
PF = '<span class="pf">′</span>'           # apice dopo f o g in corsivo (senza margine negativo)


def neg(fr):
    """segno meno centrato sulla linea di frazione"""
    return f'<span style="display:inline-flex;align-items:center;gap:.12em"><span>−</span>{fr}</span>'


def d(f, r, size=56, giallo=False):
    """(f)′ = r"""
    return m(f'<span>({f}){P}</span>', uguale(), f'<span class="rb{" giallo" if giallo else ""}">{r}</span>', size=size)


# ------------------------------------------------ le formule del Reel (ricontrollate due volte)
def tappe(size=64):
    radice = f'√(1 − {X}<sup>2</sup>)'
    return [
        ("Potenze", [
            d(f'{X}<sup>{N}</sup>', f'{N} {X}<sup>{N}−1</sup>', size),
            d(f'√{X}', frac('1', f'2√{X}'), size),
            d(f'1/{X}', neg(frac("1", f"{X}<sup>2</sup>")), size),
        ]),
        ("Esponenziali e log", [
            d(f'e<sup>{X}</sup>', f'e<sup>{X}</sup>', size, giallo=True),
            d(f'{A}<sup>{X}</sup>', f'{A}<sup>{X}</sup> ln {A}', size),
            d(f'ln {X}', frac('1', X), size),
        ]),
        ("Seno e coseno", [
            d(f'sin {X}', f'cos {X}', size),
            d(f'cos {X}', f'−sin {X}', size),
            d(f'tan {X}', f'{frac("1", f"cos<sup>2</sup>{X}")}<span style="margin:0 .26em;color:{INK};font-weight:600">=</span>1 + tan<sup>2</sup>{X}', size - 4),
        ]),
        ("Le inverse", [
            d(f'arctan {X}', frac('1', f'1 + {X}<sup>2</sup>'), size),
            d(f'arcsin {X}', frac('1', radice), size),
            d(f'arccos {X}', neg(frac("1", radice)), size),
        ]),
        ("Le regole", [
            ("PRODOTTO", d(f'{F} · {G}', f"{F}{PF}{G} + {F}{G}{PF}", size)),
            ("QUOZIENTE", d(f'{F} / {G}', frac(f"{F}{PF}{G} − {F}{G}{PF}", f'{G}<sup>2</sup>'), size)),
            ("CATENA", m(f'<span>[{F}({G}({X}))]{P}</span>', uguale(),
                         f'<span class="rb">{F}{PF}({G}({X})) · {G}{PF}({X})</span>', size=size - 4)),
        ]),
    ]


HOOK, TAPPA, END = 2.4, 3.0, 3.0


def reel_html():
    tp = tappe()
    n = len(tp)
    blocchi = ""
    for i, (titolo, righe) in enumerate(tp):
        r = ""
        for k, riga in enumerate(righe):
            etichetta = ""
            if isinstance(riga, tuple):
                etichetta = f'<div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{MUTED};margin-bottom:22px">{riga[0]}</div>'
                riga = riga[1]
            bordo = "" if k == len(righe) - 1 else "border-bottom:2px solid #EEF2F6;"
            r += f'<div class="rg" style="padding:40px 0 48px;{bordo}">{etichetta}{riga}</div>'
        blocchi += f"""<div class="stage" id="st{i}" style="position:absolute;left:80px;right:120px;top:560px;opacity:0">
  <div class="lab" style="font-family:'InterD';font-weight:900;font-size:92px;letter-spacing:-0.03em;color:{HL};line-height:1">{titolo}</div>
  <div class="card" style="margin-top:44px;padding:6px 48px">{r}</div>
</div>"""
    dots = "".join(f'<div id="dt{i}" style="flex:1;height:14px;border-radius:7px;background:rgba(255,255,255,.22)"></div>' for i in range(n))
    total = HOOK + TAPPA * n + END
    return total, n, f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><style>{base_css()}
{MATH_CSS}
{EXTRA_CSS}
.gridbg{{background-image:linear-gradient(rgba(255,255,255,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.05) 2px,transparent 2px);background-size:54px 54px}}
</style></head><body>
<div class="frame night" style="width:{W}px;height:{H}px">
  <div class="gridbg" style="position:absolute;inset:0"></div>
  <div style="position:absolute;left:80px;right:120px;top:250px;display:flex;align-items:center;gap:18px;color:#fff">{symbol_cap(bg=BLUE, size=60)}<span style="font-weight:800;font-size:30px">Ripeti al Poliba</span>
    <span id="timer" style="margin-left:auto;font-family:'InterD';font-weight:900;font-size:40px;color:{HL};background:rgba(255,216,77,.14);padding:10px 26px;border-radius:999px;font-variant-numeric:tabular-nums">0:20</span></div>
  <div id="hook" style="position:absolute;left:80px;right:120px;top:540px">
    <span class="pill on-night">Analisi 1</span>
    <div class="display" style="font-size:118px;margin-top:44px;color:#fff">Le derivate<br>fondamentali<br>in {hl('20 secondi')}</div>
    <div class="body" style="margin-top:44px;font-size:46px;color:rgba(255,255,255,.9)">Fermalo dove ti serve.</div>
  </div>
  <div id="dots" style="position:absolute;left:80px;right:120px;top:450px;display:flex;gap:16px;opacity:0">{dots}</div>
  {blocchi}
  <div id="end" style="position:absolute;left:80px;right:120px;top:520px;opacity:0">
    <span class="pill on-night">Analisi 1</span>
    <div class="display" style="font-size:112px;margin-top:44px;color:#fff">Salvalo per il<br>prossimo<br>{hl('esercizio')}</div>
    <div class="body" style="margin-top:36px;font-size:44px;color:rgba(255,255,255,.92)">E mandalo a chi deve dare Analisi 1.</div>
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
      const q=ease((lt-0.15-0.22*k)/0.35);
      r.style.opacity=lt>=0?q:0;
      r.style.transform=`translateX(${{(1-q)*40}}px)`;
    }});
    document.getElementById('dt'+i).style.background=(t>=s)?'{HL}':'rgba(255,255,255,.22)';
  }}
  const rest=Math.max(0,Math.ceil(20*(1-Math.max(0,t-HOOK)/(TOT-HOOK))));
  document.getElementById('timer').textContent='0:'+String(rest).padStart(2,'0');
  const end=document.getElementById('end'), eIn=ease((t-endStart)/0.5);
  end.style.opacity=t>=endStart?eIn:0;
  end.style.transform=`translateY(${{(1-eIn)*60}}px)`;
}}
function overflow(){{
  // elementi che escono dall'area sicura (80 px a sinistra, 120 px a destra)
  const out=[];
  document.querySelectorAll('.m,.display,.card').forEach(e=>{{
    const r=e.getBoundingClientRect();
    if(r.width && (r.right>{W}-110 || r.left<70)) out.push(e.className+' '+Math.round(r.left)+'-'+Math.round(r.right));
  }});
  return out;
}}
setT(0);
</script></body></html>"""


async def frames(doc, total, out, n):
    hp = ROOT / "html" / "C23_reel.html"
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
            await pg.screenshot(path=str(ROOT / "png" / f"C23_reel_{f}.png"))
        if out is None:
            await b.close()
            return 0
        k_tot = int(total * FPS)
        for k in range(k_tot):
            await pg.evaluate(f"setT({k / FPS})")
            await pg.screenshot(path=str(out / f"f_{k:04d}.png"), type="png")
        await b.close()
    return k_tot


def reel(solo_fermi=False):
    total, n, doc = reel_html()
    if solo_fermi:
        asyncio.run(frames(doc, total, None, n))
        return
    with tempfile.TemporaryDirectory() as dd:
        out = pathlib.Path(dd)
        k = asyncio.run(frames(doc, total, out, n))
        subprocess.run([
            "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(out / "f_%04d.png"),
            "-ss", OFFSET_MUSICA, "-t", f"{total:.2f}", "-i", str(ROOT / "musica" / "lofi-norm.flac"),
            "-filter_complex", f"[1:a]afade=t=in:st=0:d=0.5,afade=t=out:st={total - 1.0:.2f}:d=1.0[a]",
            "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
            str(ROOT / "png" / "C23_reel.mp4"),
        ], check=True)
    print("C23 frames", k, "secondi", round(total, 2))


# ------------------------------------------------ stories (1080x1920)
# 1 riprende il Reel, 2 consiglio pratico (la regola della catena), 3 invito a prenotare
def story(pill, titolo, corpo, size):
    return carta(pill, titolo, corpo, size).replace('</style>', MATH_CSS + EXTRA_CSS + '</style>', 1)


def box_righe(righe, top=56):
    r = "".join(f'<div style="padding:30px 0 36px;{"" if i == len(righe) - 1 else "border-bottom:2px solid #EEF2F6;"}">{x}</div>'
                for i, x in enumerate(righe))
    return f'<div class="card" style="margin-top:{top}px;padding:8px 48px">{r}</div>'


def esempio(contenuto, top=30):
    return f"""<div class="card" style="margin-top:{top}px;padding:30px 48px 40px">
  <div style="font-weight:800;font-size:24px;letter-spacing:.14em;color:{MUTED}">ESEMPIO</div>
  <div style="margin-top:24px">{contenuto}</div></div>"""


STORIES = {
    'G23_story_1': lambda: story('Nuovo Reel', f"Le derivate<br>in 20 {hl('secondi')}",
                                 box_righe([d(f'sin {X}', f'cos {X}', 64), d(f'e<sup>{X}</sup>', f'e<sup>{X}</sup>', 64, giallo=True),
                                            d(f'ln {X}', frac('1', X), 64)])
                                 + testo_muto("Fermalo dove ti serve: le altre, con prodotto, quoziente e catena, sono nel nuovo Reel."), 112),
    'G23_story_2': lambda: story('Regola della catena', f"In una {hl('riga')}",
                                 box_righe([m(f'<span>[{F}({G}({X}))]{P}</span>', uguale(),
                                              f'<span class="rb">{F}{PF}({G}({X})) · {G}{PF}({X})</span>', size=54)], top=50)
                                 + esempio(d(f'sin {X}<sup>2</sup>', f'cos({X}<sup>2</sup>) · 2{X}', 58))
                                 + scheda("deriva la funzione esterna lasciando com'è quella interna, poi moltiplica per la derivata di quella interna.", 30), 116),
    'G23_story_3': lambda: blu('Analisi 1', f"Le derivate<br>non {hl('tornano')}?",
                               "Prenota un tutor che l'esame l'ha già passato.", url_pill(1180), size=128),
}


if __name__ == '__main__':
    cosa = sys.argv[1] if len(sys.argv) > 1 else 'tutto'
    if cosa == 'fermi':
        reel(solo_fermi=True)
    if cosa in ('tutto', 'reel'):
        reel()
    if cosa in ('tutto', 'stories'):
        render([(k, f(), SW, SH) for k, f in STORIES.items()])
    print('ok')
