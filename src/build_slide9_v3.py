"""Build slide 9 v3 — closing / join community (NEID), 1080x1350, magazine method.
Adds the WhatsApp QR code (qr-wa-neid-logo-hitam.png, already generated, decodes to the
group link Alan sent; do NOT regenerate, do NOT change its URL).
No AI image generation. Palette kept from v1: paper #FFFDF8, ink #23211F,
orange #E85D1A, yellow #F2B705, pink #F070A0 (sampled from the logo).
Composition: headline on top, NEID logo centred (320px, down from 420px so
the QR fits), comment question, orange WhatsApp button, then the QR on a
clean white card with caption "Scan buat gabung langsung".
Logo: ONLY logo/logo-neid.png. Nothing coloured sits behind the logo, and
the question/button/QR sit far below the logo's "N.E.I.D" text row, so the
transparent D counter is safe. No WhatsApp URL or phone number as text
anywhere on the slide. No Seiyuu logo.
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
</style></head><body><div class="s">
<div class="a dela" data-t="judul" style="left:56px;top:100px;width:968px;font-size:60px;line-height:1.18;color:#23211F;text-align:center;z-index:2">Baru main NIKKE?<br>Gabung bareng kami.</div>
<div class="a" data-hias style="left:470px;top:262px;width:140px;height:10px;background:#F070A0;z-index:2"></div>
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:380px;top:285px;width:320px;height:320px;z-index:3">
<div class="a" data-t="tanya" style="left:56px;top:640px;width:968px;font-weight:700;font-size:32px;line-height:1.3;color:#23211F;text-align:center;z-index:2">Kamu pernah kena nomor berapa?</div>
<div class="a" data-hias style="left:90px;top:646px;width:54px;height:54px;border-radius:50%;background:#F2B705;z-index:1"></div>
<div class="a" data-hias style="left:936px;top:646px;width:54px;height:54px;border-radius:50%;background:#F070A0;z-index:1"></div>
<div class="a" style="left:50%;top:715px;transform:translateX(-50%);z-index:4">
<div data-hias style="position:absolute;left:12px;top:12px;right:-12px;bottom:-12px;background:#F2B705"></div>
<div data-t="tombol" style="position:relative;background:#E85D1A;color:#fff;font-weight:700;font-size:29px;line-height:1.35;padding:18px 36px;white-space:nowrap">Link WhatsApp ada di bio, gas gabung!</div>
</div>
<div class="a" data-t="kartu-qr" data-g="tumpuk" style="left:340px;top:830px;width:400px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:20px 20px 0 20px;z-index:3">
<img data-t="qr" src="qr-wa-neid-logo-hitam.png" style="display:block;width:340px;height:340px">
<div style="font-weight:700;font-size:26px;line-height:1.2;text-align:center;padding:14px 2px 18px;color:#23211F">Scan buat gabung langsung</div>
</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-9-v3.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-9-v3.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-9-v3.png")
        await b.close()

asyncio.run(main())
