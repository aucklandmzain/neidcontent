"""Build slide 5 v2 (NEID) — "Upgrade gear awal sampai mentok", 1080x1350.
Magazine method, same as slide 1 cover final v3. Code only, no AI imagery.

Layout (different composition from slide 1):
- Logo top-left 150px + "NIKKE EDEN INDONESIA (NEID)" text (same as slide 1).
  No coloured shape behind the logo text row (logo D counter is transparent).
- Big red Dela "4" left, headline right of it, top.
- Red disc (#C1121F) left with the Tier 8 helm as a LARGE pin (300px).
  Source is only 128px, so 300px is the cap (~2.3x upscale, soft but
  acceptable); do NOT enlarge past ~320px or it pixelates badly.
- Tier 8 body gear shown at native 128px beside the disc (1:1, crisp).
- Upgrade Equipment screenshot as a vertical photo print (white frame,
  caption "Upgrade Equipment") on the right, full height, UI uncovered.
- Rectangular red stamp "TAHAN DI LEVEL 3" overlapping the print's
  top-left corner (same data-g as the print, like slide 1's stamp).
- Body text bottom-left, credit line at the bottom.
Palette: red gear #C1121F family, paper #FFFDF8, ink #23211F.
No gradient, no glow, no soft shadows.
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
<div class="a dela" data-t="nomor" style="left:56px;top:180px;font-size:170px;line-height:1;color:#C1121F;z-index:2">4</div>
<div class="a dela" data-t="judul" style="left:210px;top:205px;width:814px;font-size:56px;line-height:1.1;color:#23211F;z-index:2">Upgrade gear awal<br>sampai mentok</div>
<div class="a" data-hias style="left:36px;top:400px;width:360px;height:360px;border-radius:50%;background:#C1121F;z-index:0"></div>
<div class="a" data-t="pin-helm" data-g="pin" style="left:59px;top:423px;width:314px;height:314px;border-radius:50%;border:7px solid #fff;outline:3px solid #23211F;z-index:3"><img src="assets-uploaded/slide-05-helm-tier-8.png" style="display:block;width:300px;height:300px"></div>
<div class="a" data-t="pin-gear" data-g="pin" style="left:330px;top:648px;width:138px;height:138px;border-radius:50%;border:5px solid #fff;outline:2px solid #23211F;background:#FFFDF8;z-index:4"><img src="assets-uploaded/slide-05-gear-tier-8.png" style="display:block;width:128px;height:128px"></div>
<div class="a" data-t="cetak" data-g="tumpuk" style="left:660px;top:400px;width:354px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:330px;height:733px;background-image:url('assets-uploaded/slide-05-upgrade-gear.jpg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Upgrade Equipment</div>
</div>
<div class="a" data-t="stempel" data-g="tumpuk" style="left:452px;top:368px;transform:rotate(-6deg);background:#C1121F;color:#fff;font-weight:900;font-size:22px;letter-spacing:.04em;padding:13px 20px;white-space:nowrap;z-index:7">TAHAN DI LEVEL 3</div>
<div class="a" data-t="isi" style="left:56px;top:820px;width:580px;font-size:28px;line-height:1.5;color:#23211F;z-index:2">
<p>Gear di awal cepat keganti pas kamu jalanin story. Bahan upgrade-nya juga langka.</p>
<p style="margin-top:16px">Tahan dulu di level 3. Simpan bahannya buat gear Tier 8 ke atas. Kalau mau isi, helm dulu, soalnya nambah Attack paling kerasa.</p>
</div>
<div class="a" data-t="kredit" style="left:56px;top:1272px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-5-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-5-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-5-v2.png")
        await b.close()

asyncio.run(main())
