"""Build slide 8 v2 — Kesalahan 7: Semua pertarungan dibiarin auto (NEID), 1080x1350, magazine method.
v2 replaces the text-only v1 (slide-8.png/.html untouched) with the two real
in-game screenshots as upright side-by-side photo prints — the hero of the slide.
No AI image generation. No media tools used.

Assets (verified real in-game files, nikke-carousel/assets-uploaded/):
- slide-08-auto-battle.jpeg (590x1280): AUTO button top-left, damage counter,
  Marian's back mid-frame. Crop window ~2-62% (background-position 50% 5%)
  keeps the AUTO button, damage, timer and enemies in frame plus Marian's
  head/shoulders; the bottom squad row is cropped out (not the point of
  this print). (v1 render used 50% 0% and sliced her head at the frame
  bottom; 5% fixes that.)
- slide-08-cover.jpeg (590x1280): characters crouched behind cover, COVERED
  labels on the bottom squad row. Crop window ~34-94% (background-position
  50% 85%) keeps both faces, the rifle, the COVERED labels and most of the
  bottom portraits; the top AUTO/damage bar is cropped out (the other print
  already shows it). (v1 render used 50% 78% and sliced the bottom
  portraits at eye level; 85% fixes that.)
- slide-08-tombol-full-burst.png (186x347): OMITTED. It is a cropped
  Burst-chain UI (Burst I/II/III markers over portraits), not a standalone
  Full Burst button. No clean spot for it: the layout is already full
  (headline + two prints + strip + body + credit), and every candidate
  placement would either cover screenshot faces/UI, collide with the
  strip/body, or shrink the hero prints. Not labelled as a button anywhere.

Palette: paper #FFFDF8, ink #23211F, dusty battlefield brown #6B5B4A (strip),
orange accent #E85D1A (big 7 + rule). No purple-blue gradient, no glow,
no soft shadows. Logo: ONLY logo/logo-neid.png; no coloured shape behind
the logo text row (logo bottom 170; nearest colour is the orange rule at 352).
Composition (different from slide 1): headline top with big "7" at right,
two upright prints in the middle, brown strip, body text bottom, credit line.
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
.cetak{position:absolute;background:#fff;padding:12px 12px 0 12px;outline:2px solid rgba(35,33,31,.16)}
.cetak .f{background-size:cover;background-repeat:no-repeat}
.cetak .k{font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F}
</style></head><body><div class="s">
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:56px;top:20px;width:150px;height:150px;z-index:30">
<div class="a" data-t="merek" style="left:222px;top:87px;font-weight:700;font-size:20px;color:#23211F;white-space:nowrap;z-index:30">NIKKE EDEN INDONESIA (NEID)</div>
<div class="a dela" data-t="judul" style="left:56px;top:196px;width:800px;font-size:62px;line-height:1.1;color:#23211F;z-index:2">Semua pertarungan<br>dibiarin auto</div>
<div class="a dela" data-t="angka" style="left:872px;top:190px;width:152px;font-size:180px;line-height:1;color:#E85D1A;z-index:2">7</div>
<div class="a" data-hias style="left:56px;top:352px;width:120px;height:8px;background:#E85D1A;z-index:2"></div>
<div class="cetak" data-t="cetak1" style="left:56px;top:396px;width:472px;z-index:3">
<div class="f" style="width:448px;height:580px;background-image:url('assets-uploaded/slide-08-auto-battle.jpeg');background-position:50% 5%"></div>
<div class="k">Auto nyala</div>
</div>
<div class="cetak" data-t="cetak2" style="left:552px;top:396px;width:472px;z-index:3">
<div class="f" style="width:448px;height:580px;background-image:url('assets-uploaded/slide-08-cover.jpeg');background-position:50% 85%"></div>
<div class="k">Ngumpet di cover</div>
</div>
<div class="a dela" data-t="strip" style="left:56px;top:1048px;width:968px;transform:rotate(-1.5deg);background:#6B5B4A;color:#FFFDF8;font-size:26px;line-height:1.25;padding:13px 0;text-align:center;z-index:4">SIMPAN FULL BURST BUAT BOS</div>
<div class="a" data-t="isi" style="left:56px;top:1136px;width:968px;font-size:25px;line-height:1.42;color:#23211F;z-index:2">
<p>Auto itu enak, tapi ada serangan bos yang harus kamu hindari pakai cover. Full Burst juga sayang kalau dibuang ke musuh kecil.</p>
<p style="margin-top:14px">Ngumpet dulu pas bos mau nyerang, dan simpan Full Burst buat bos atau musuh yang bahaya.</p>
</div>
<div class="a" data-t="kredit" style="left:56px;top:1308px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-8-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-8-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-8-v2.png")
        await b.close()

asyncio.run(main())
