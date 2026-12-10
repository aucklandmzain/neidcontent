"""Build slide 7 v2 (NEID) — "Habisin gems di banner biasa tanpa rencana", 1080x1350.
Magazine method, code only, NO AI imagery. Real in-game assets only.

Layout (different from slide 1):
- Logo row top-left (same as slide 1): logo 150px at (56,20), merek text (222,87).
  No coloured shape behind the logo row (logo D counter is transparent).
- Headline top, Dela, 2 lines.
- Middle row: gems pin (big circle, left) + big Dela "6" + Ordinary Recruit
  banner as the hero photo print (white frame, caption "Ordinary Recruit", right).
- Body text bottom (verbatim from draft, humanizer version).
- Bottom strip: rotated "40 PULL = WISHLIST KEBUKA" strip (left) + Mileage Shop
  as a small horizontal print (right).
- Wishlist screenshot OMITTED: at any size that fits the remaining space it
  would be unreadable (676x833 UI screen needs >=250px width); the 40-pull
  strip carries the Wishlist point instead.
- Credit line at the bottom.

Palette: paper #FFFDF8, ink #23211F, gem blue #044D91 (family), one pink
accent #E85D8A. No purple-blue gradient, no glow, no soft shadows.
"""
import sys, asyncio
sys.path.insert(0, "/home/hatch/workspace/seiyuufanbaseid/tools/majalah")
from dasar import CEK

OUT = "/home/hatch/workspace/nikke-carousel"
HTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:'Dela';src:url('assets/fonts/DelaGothicOne-Regular.ttf')}
@font-face{font-family:'Maru';font-weight:400;src:url('assets/fonts/ZenMaruGothic-Regular.ttf')}
@font-face{font-family:'Maru';font-weight:500;src:url('assets/fonts/ZenMaruGothic-Medium.ttf')}
@font-face{font-family:'Maru';font-weight:700;src:url('assets/fonts/ZenMaruGothic-Bold.ttf')}
@font-face{font-family:'Maru';font-weight:900;src:url('assets/fonts/ZenMaruGothic-Black.ttf')}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden;background:#111}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'Maru',sans-serif;font-weight:500;color:#23211F;background:#FFFDF8}
.a{position:absolute}
.dela{font-family:'Dela',sans-serif;font-weight:400}
.pin{position:absolute;border-radius:50%;background-color:#fff;background-size:cover;background-repeat:no-repeat;border:7px solid #fff;outline:3px solid #23211F}
.cetak{position:absolute;background:#fff;padding:12px 12px 0 12px;outline:2px solid rgba(35,33,31,.16)}
.cetak .f{background-size:cover;background-repeat:no-repeat}
.cetak .k{font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F}
</style></head><body><div class="s">
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:56px;top:20px;width:150px;height:150px;z-index:30">
<div class="a" data-t="merek" style="left:222px;top:87px;font-weight:700;font-size:20px;color:#23211F;white-space:nowrap;z-index:30">NIKKE EDEN INDONESIA (NEID)</div>
<div class="a dela" data-t="judul" style="left:56px;top:198px;width:968px;font-size:58px;line-height:1.08;color:#23211F;z-index:2">Habisin gems di banner<br>biasa tanpa rencana</div>
<div class="pin" data-t="pin-gems" style="left:56px;top:430px;width:300px;height:300px;background-image:url('assets-uploaded/slide-07-icon-gems.png');background-size:78% 78%;background-position:50% 50%;z-index:3"></div>
<div class="a dela" data-hias style="left:395px;top:480px;font-size:220px;line-height:1;color:#044D91;z-index:1">6</div>
<div class="cetak" data-t="cetak-banner" style="left:565px;top:400px;width:459px;z-index:3">
<div class="f" style="width:435px;height:460px;background-image:url('assets-uploaded/slide-07-banner-reguler.png');background-position:50% 50%"></div>
<div class="k">Ordinary Recruit</div>
</div>
<div class="a" data-t="isi1" style="left:56px;top:936px;width:968px;font-size:30px;line-height:1.45;color:#23211F;z-index:2">Gems gampang habis kalau dipakai tiap ada banner. Padahal banner itu beda-beda, ada yang limited, ada yang biasa.</div>
<div class="a" data-t="isi2" style="left:56px;top:1044px;width:968px;font-size:30px;line-height:1.45;color:#23211F;z-index:2">Pahami dulu bannernya, sama sistem mileage dan Wishlist. Wishlist kebuka setelah kamu pull 40 kali di banner reguler.</div>
<div class="a" data-t="strip" style="left:56px;top:1160px;transform:rotate(-2deg);background:#E85D8A;color:#fff;font-weight:700;font-size:30px;padding:14px 24px;white-space:nowrap;z-index:4">40 PULL = WISHLIST KEBUKA</div>
<div class="cetak" data-t="cetak-mileage" style="left:640px;top:1150px;width:384px;z-index:3">
<div class="f" style="width:360px;height:134px;background-image:url('assets-uploaded/slide-07-mileage.png');background-position:50% 50%"></div>
</div>
<div class="a" data-t="kredit" style="left:56px;top:1312px;width:968px;font-size:14.5px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-7-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-7-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-7-v2.png")
        await b.close()

asyncio.run(main())
