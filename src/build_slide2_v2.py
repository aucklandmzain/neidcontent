"""Build slide 2 v2 (NEID) — "Langsung naikin level SSR", 1080x1350, magazine method.
No AI imagery. Real in-game screenshots only.
- HERO (right, full-height photo print): assets-uploaded/slide-02-synchro-device.jpg
  (922x2048), shown whole, white frame, caption "Synchro Device".
- Secondary (bottom-left, landscape crop of the Upgrade popup):
  assets-uploaded/slide-02-ssr-mentok-level.jpg, caption "Layar Upgrade".
- Layout differs from slide 1: headline top-left beside a giant blue "1"
  (mistake number), body in the left column, Synchro print on the right.
- Palette drawn from the Synchro screen: deep blue #044D91 family on
  paper #FFFDF8, ink #23211F. No gradient, no glow, no soft shadows.
- Logo: original logo/logo-neid.png, D counter transparent — no coloured
  shape behind the logo text row (same placement as slide 1).
- Text on image is verbatim from draft-7-kesalahan-pemula.md (humanizer).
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
<div class="a dela" data-t="angka" style="left:56px;top:196px;font-size:190px;line-height:1;color:#044D91;z-index:2">1</div>
<div class="a dela" data-t="judul" style="left:196px;top:212px;width:380px;font-size:46px;line-height:1.12;color:#23211F;z-index:2">Langsung<br>naikin level<br><span style="color:#044D91">SSR</span></div>
<div class="a" data-hias style="left:196px;top:392px;width:64px;height:8px;background:#044D91;z-index:2"></div>
<div class="a" data-t="isi" style="left:56px;top:425px;width:504px;font-size:27px;line-height:1.5;color:#23211F;z-index:2">
<p>SSR butuh kembarannya buat naik level. Kalau nggak dapat, levelnya mentok di situ-situ aja.</p>
<p style="margin-top:18px">Naikin 5 SR dulu sampai level 160, SR gampang dapat kembarannya. SSR kesayanganmu masukin ke Synchro Device, nanti levelnya ikut naik sendiri.</p>
</div>
<div class="a" data-t="strip" style="left:56px;top:762px;transform:rotate(-2deg);background:#044D91;color:#fff;font-weight:700;font-size:20px;padding:13px 18px;white-space:nowrap;z-index:4">Synchro kebuka setelah Chapter 4 Stage 15.</div>
<div class="a" data-t="cetak2" style="left:56px;top:860px;width:504px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:480px;height:260px;background-image:url('assets-uploaded/slide-02-ssr-mentok-level.jpg');background-size:cover;background-position:50% 35%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Layar Upgrade</div>
</div>
<div class="a" data-t="cetak" style="left:600px;top:200px;width:424px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:400px;height:888px;background-image:url('assets-uploaded/slide-02-synchro-device.jpg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Synchro Device</div>
</div>
<div class="a" data-t="kredit" style="left:56px;top:1272px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-2-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-2-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-2-v2.png")
        await b.close()

asyncio.run(main())
