"""Build slide 1 cover FINAL v3 (NEID), 1080x1350, magazine method.
Changes from FINAL v2 (per Alan 2026-12-09 21:00 WIB):
- REVERT the white-filled D: logo back to the ORIGINAL
  logo/logo-neid.png from Alan's ZIP. Its D counter is TRANSPARENT
  (alpha 0, stored RGB dark (53,49,47) but alpha 0, so it composites
  as whatever is behind it) with a thick black outline — that is
  correct by design. logo-neid-d-fixed.png is NOT used.
- The real problem was the SLIDE layout, not the logo: in v2 the
  yellow disc (left 18, top 140, 300x300) overlapped the logo's
  "N.E.I.D" text row (slide y 138.5-158.4, D x 165.1-176.7), so the
  transparent D counter showed the yellow disc through it and read
  wrong. Fix: move the disc DOWN to top 195 (left unchanged at 18).
  Gap: 36.6px below the text-row bottom (158.4), 25px below the logo
  bottom (170). Disc bottom 495, strip at 532 (37px gap). Headline
  stays at top 172 — disc still sits behind the "7" (z-index 0 vs 2).
  No other element moved. No AI generation. Official art only.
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
<div class="a" data-hias style="left:18px;top:195px;width:300px;height:300px;border-radius:50%;background:#F2B705;z-index:0"></div>
<div class="a dela" data-t="judul" style="left:56px;top:172px;width:968px;font-size:104px;line-height:1.04;color:#23211F;white-space:nowrap;z-index:2">7 KESALAHAN<br>PEMULA<br>DI NIKKE</div>
<div class="a" data-t="strip" data-g="strip" style="left:56px;top:532px;transform:rotate(-2deg);background:#E85D1A;color:#fff;font-weight:700;font-size:27px;padding:15px 22px;white-space:nowrap;z-index:4">Akun seret di minggu pertama itu sering bukan soal hoki.</div>
<div class="a" data-t="cetak" data-g="tumpuk" style="left:56px;top:624px;width:988px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:964px;height:577px;background-image:url('assets/nikke-keyart-igdb.jpg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Rapi, Anis, dan Neon</div>
</div>
<div class="a" data-t="stempel" data-g="tumpuk" style="left:872px;top:566px;width:168px;height:168px;border-radius:50%;background:#E85D1A;color:#fff;transform:rotate(8deg);z-index:5;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.05;text-align:center">
<span style="font-weight:900;font-size:18px">UNTUK</span><span class="dela" style="font-size:26px;margin:4px 0 6px">PEMULA</span><span style="font-weight:900;font-size:18px">2026</span></div>
<div class="a" data-t="kredit" style="left:56px;top:1272px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Art: GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite - via IGDB</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-1-cover-final-v3.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-1-cover-final-v3.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-1-cover-final-v3.png")
        await b.close()

asyncio.run(main())
