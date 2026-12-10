"""Build slide 4 v3 (mistake 3: Burst I/II/III) NEID, 1080x1350, magazine method.
Code only, NO AI image generation. Real in-game assets from assets-uploaded/:
- slide-04-burst-1/2/3.png (112x129 black hexagons) as the hero row, with a
  cooldown label under each icon.
- slide-04-full-burst.jpg as a vertical photo print, right column.
- slide-04-squad-1-1-2.jpeg as a smaller wide print bottom-right.

v3 revision (Alan, 10 Des 2026; facts verified 2+ sources: Rappy-World burst
guide, Mythossian team-building, Prydwen beginner guide, nikke.gg):
- Burst cooldown is PER CHARACTER, not per tier: Burst I mostly 20s, many
  40s, few 60s; Burst II same; Burst III almost always 40s (83/84), none 60s.
- Rotation must match: ideal 20s rotation = B1 20s, B2 20s, B3 40s x2
  alternating, Full Burst back every 20s. A lone 40s/60s B1 or B2 stalls the
  rotation — the chain gets stuck on cooldown every other cycle.
- Re-enter Burst: Tia, Rupee: Winter Shopper, Alice: Wonderland Bunny,
  Avistar return the chain to Stage 1; Chime returns it to Stage 2. They
  CANNOT be the only Burst I in the squad — the chain stays at Stage 1 and
  Full Burst never comes out; a second B1 is required.
Layout (reflowed from v2 to fit the longer body): headline, smaller icon row
(150px) with cooldown labels, yellow strip, body (2 paragraphs), a bold
1-1-2 composition line, and a red "Awas" strip for re-enter Burst.
Palette: paper #FFFDF8, ink #23211F, yellow #F2B705, red #D93A1E (the "3"
and the Awas strip). No gradient, no glow, no soft shadows. Logo: ONLY
logo/logo-neid.png (D counter transparent). Yellow disc top 200 is 30px
below the logo bottom (170), so no coloured shape sits behind the logo
text row. Old slide-4-v2.html/.png untouched; this writes slide-4-v3.* only.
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
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:56px;top:20px;width:150px;height:150px;z-index:30">
<div class="a" data-t="merek" style="left:222px;top:87px;font-weight:700;font-size:20px;color:#23211F;white-space:nowrap;z-index:30">NIKKE EDEN INDONESIA (NEID)</div>
<div class="a" data-hias style="left:780px;top:200px;width:260px;height:260px;border-radius:50%;background:#F2B705;z-index:0"></div>
<div class="a dela" data-t="angka" style="left:838px;top:195px;font-size:230px;line-height:1;color:#D93A1E;z-index:2">3</div>
<div class="a dela" data-t="judul" style="left:56px;top:195px;width:700px;font-size:54px;line-height:1.12;color:#23211F;z-index:2">Squad-nya nggak ada Burst I, II, III lengkap</div>
<img class="a" data-t="ikon1" src="assets-uploaded/slide-04-burst-1.png" style="left:56px;top:395px;width:150px;height:173px;z-index:2">
<div class="a dela" data-t="panah1" style="left:216px;top:458px;width:60px;text-align:center;font-size:44px;line-height:1;color:#23211F;z-index:2">&rarr;</div>
<img class="a" data-t="ikon2" src="assets-uploaded/slide-04-burst-2.png" style="left:286px;top:395px;width:150px;height:173px;z-index:2">
<div class="a dela" data-t="panah2" style="left:446px;top:458px;width:60px;text-align:center;font-size:44px;line-height:1;color:#23211F;z-index:2">&rarr;</div>
<img class="a" data-t="ikon3" src="assets-uploaded/slide-04-burst-3.png" style="left:516px;top:395px;width:150px;height:173px;z-index:2">
<div class="a" data-t="label1" style="left:56px;top:578px;width:150px;text-align:center;font-weight:700;font-size:17px;line-height:1.25;color:#23211F;z-index:2">cari yang 20 detik</div>
<div class="a" data-t="label2" style="left:286px;top:578px;width:150px;text-align:center;font-weight:700;font-size:17px;line-height:1.25;color:#23211F;z-index:2">cari yang 20 detik</div>
<div class="a" data-t="label3" style="left:516px;top:578px;width:150px;text-align:center;font-weight:700;font-size:17px;line-height:1.25;color:#23211F;z-index:2">40 detik, bawa 2</div>
<div class="a" data-t="strip" style="left:56px;top:640px;transform:rotate(-2deg);background:#F2B705;color:#23211F;font-weight:700;font-size:25px;padding:12px 22px;white-space:nowrap;z-index:4">I &rarr; II &rarr; III = FULL BURST</div>
<div class="a" data-t="isi" style="left:56px;top:712px;width:640px;font-size:27px;line-height:1.42;color:#23211F;z-index:2"><p>Burst itu kayak kombo, harus urut I, II, III baru keluar Full Burst. Kalau satu kosong, kombo-nya putus.</p><p style="margin-top:16px">Tapi tiap karakter beda cooldown-nya. Ada yang 20 detik, ada yang 40 detik, ada yang 60 detik. Pastiin Burst I dan II kamu yang 20 detik, biar rotasinya nggak kejebak cooldown. Burst III hampir semuanya 40 detik, makanya bawa 2, biar gantian.</p></div>
<div class="a" data-t="komposisi" style="left:56px;top:1095px;width:640px;font-weight:700;font-size:24px;line-height:1.35;color:#23211F;z-index:2">Squad 1-1-2: 1 Burst I, 1 Burst II, 2 Burst III, 1 slot bebas.</div>
<div class="a" data-t="awas" style="left:56px;top:1190px;width:640px;background:#D93A1E;color:#fff;font-weight:700;font-size:18px;line-height:1.35;padding:10px 16px;z-index:4">Awas: Re-enter Burst (Tia, Rupee: Winter Shopper, Alice: Wonderland Bunny) balik ke tahap 1 lagi &mdash; nggak bisa jadi satu-satunya Burst I.</div>
<div class="a" data-t="cetak-burst" data-g="tumpuk" style="left:748px;top:438px;width:268px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:244px;height:542px;background-image:url('assets-uploaded/slide-04-full-burst.jpg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Full Burst di pertarungan</div>
</div>
<div class="a" data-t="cetak-squad" data-g="tumpuk" style="left:700px;top:1045px;width:324px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;z-index:3">
<div style="width:300px;height:187px;background-image:url('assets-uploaded/slide-04-squad-1-1-2.jpeg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Squad di Tower</div>
</div>
<div class="a" data-t="kredit" style="left:56px;top:1305px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-4-v3.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-4-v3.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-4-v3.png")
        await b.close()

asyncio.run(main())
