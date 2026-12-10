"""Build slide 6 v2 (NEID) — "Naikin semua skill sampai tinggi", 1080x1350, magazine method.
Code only, no AI imagery. Real in-game screenshots from assets-uploaded/.

Layout (different from slide 1):
- Logo row top-left, same as slide 1 (logo 150px, merek text at left 222 top 87).
- Big Dela "5" in white on a teal disc, headline in Dela to its right.
- Skill Manual I/II/III strip shown whole across the top, under the headline.
- Body text left column, Skill Upgrade print (white frame, caption) right.
- Round stamp "TAHAN DI LEVEL 4" bottom-left under the body text.
- Simulation Room screenshot OMITTED: no clean space left once the strip,
  print, body and stamp are in; adding it would clutter or cover UI.

Palette drawn from the skill screen: header blue #0C72DE, teal #0F8B9D
(Manual I card), paper #FFFDF8, ink #23211F. No gradient, no glow, no shadow.
"""
import sys, asyncio
sys.path.insert(0, "/home/hatch/workspace/seiyuufanbaseid/tools/majalah")
from dasar import CEK

OUT = "/home/hatch/workspace/nikke-carousel"
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Dela';src:url('assets/fonts/DelaGothicOne-Regular.ttf')}
@font-face{font-family:'Maru';font-weight:400;src:url('assets/fonts/ZenMaruGothic-Regular.ttf')}
@font-face{font-family:'Maru';font-weight:700;src:url('assets/fonts/ZenMaruGothic-Bold.ttf')}
@font-face{font-family:'Maru';font-weight:900;src:url('assets/fonts/ZenMaruGothic-Black.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#111}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Maru',sans-serif;font-weight:500;color:#23211F;background:#FFFDF8}
.a{position:absolute}
.dela{font-family:'Dela',sans-serif;font-weight:400}
</style></head><body><div class="s">
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:56px;top:20px;width:150px;height:150px;z-index:30">
<div class="a" data-t="merek" style="left:222px;top:87px;font-weight:700;font-size:20px;color:#23211F;white-space:nowrap;z-index:30">NIKKE EDEN INDONESIA (NEID)</div>
<div class="a" data-hias style="left:40px;top:195px;width:200px;height:200px;border-radius:50%;background:#0F8B9D;z-index:0"></div>
<div class="a dela" data-t="nomor" style="left:56px;top:198px;width:168px;font-size:150px;line-height:1;color:#fff;text-align:center;z-index:2">5</div>
<div class="a dela" data-t="judul" style="left:250px;top:228px;width:774px;font-size:54px;line-height:1.12;color:#23211F;z-index:2">Naikin semua skill<br>sampai tinggi</div>
<img class="a" data-t="strip-manual" src="assets-uploaded/slide-06-icon-manual.png" style="left:56px;top:395px;width:968px;height:207px;z-index:3">
<div class="a" data-t="isi" style="left:56px;top:640px;width:460px;font-size:27px;line-height:1.5;color:#23211F;z-index:2">
<p>Manual skill itu langka, dan makin tinggi levelnya makin boros. Setelah level 4, biayanya naik tajam.</p>
<p style="margin-top:22px">Naikin skill squad utama sampai level 4 dulu, terus berhenti. Simpan sisanya sampai kamu udah tau squad tetapmu siapa aja.</p>
</div>
<div class="a" data-t="cetak" style="left:576px;top:615px;width:448px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:424px;height:550px;background-image:url('assets-uploaded/slide-06-layar-skill.jpg');background-size:cover;background-position:50% 39%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Skill Upgrade</div>
</div>
<div class="a" data-t="stempel" style="left:56px;top:1030px;width:175px;height:175px;border-radius:50%;background:#0F8B9D;color:#fff;transform:rotate(-6deg);z-index:5;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.1;text-align:center">
<span style="font-weight:900;font-size:19px">TAHAN DI</span><span class="dela" style="font-size:29px;margin:6px 0 2px">LEVEL 4</span></div>
<div class="a" data-t="kredit" style="left:56px;top:1272px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-6-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-6-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-6-v2.png")
        await b.close()

asyncio.run(main())
