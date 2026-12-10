"""Build slide 3 v2 (NEID) — "Naikin semua karakter yang didapat", 1080x1350.

Composition (beda dari slide 1 dan dari baris ikon polos):
- Header sama seperti slide 1: logo NEID 150px + teks merek, tanpa angka slide.
- Headline Dela 2 baris di kiri atas, angka besar "2" teal di kanan atas.
- Tiga ikon resource ASLI in-game sebagai pin di atas disc warna beda ukuran
  (Credits 320 emas, Battle Data 250 teal-biru, Core Dust 215 merah bata),
  posisi naik-turun (staggered), label kecil di bawah tiap disc.
- Roster in-game sebagai cetakan foto vertikal miring di kiri bawah
  (rasio gambar 922x2048 = 0.4502, bingkai 200x445 = 0.4494, jadi nyaris
  tanpa crop, wajah/UI tidak ketutup teks).
- Isi di kanan bawah: kalimat 1 di strip teal miring, kalimat 2 teks tinta
  tebal dengan garis emas di atasnya.
Palet: kertas #FFFDF8, tinta #23211F, teal #0E7C6B, emas #F2B705,
teal-biru #17808A (Battle Data), merah bata #C8452C (inti Core Dust).
Tanpa gradient, tanpa glow, tanpa soft shadow. Tanpa gambar AI.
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
.disc{position:absolute;border-radius:50%}
</style></head><body><div class="s">
<img class="a" data-t="logo" src="logo/logo-neid.png" style="left:56px;top:20px;width:150px;height:150px;z-index:30">
<div class="a" data-t="merek" style="left:222px;top:87px;font-weight:700;font-size:20px;color:#23211F;white-space:nowrap;z-index:30">NIKKE EDEN INDONESIA (NEID)</div>
<div class="a dela" data-t="judul" style="left:56px;top:186px;width:820px;font-size:58px;line-height:1.08;color:#23211F;z-index:2">Naikin semua karakter<br>yang didapat</div>
<div class="a dela" data-t="nomor" style="left:905px;top:148px;font-size:185px;line-height:1;color:#0E7C6B;z-index:2">2</div>
<div class="disc" data-hias style="left:110px;top:372px;width:320px;height:320px;background:#F2B705;z-index:1"></div>
<img class="a" data-hias src="assets-uploaded/slide-03-icon-credits.png" style="left:145px;top:407px;width:250px;height:250px;z-index:2">
<div class="a" data-t="label-credits" style="left:110px;top:706px;width:320px;text-align:center;font-weight:700;font-size:24px;color:#23211F;z-index:2">Credits</div>
<div class="disc" data-hias style="left:470px;top:424px;width:250px;height:250px;background:#17808A;z-index:1"></div>
<img class="a" data-hias src="assets-uploaded/slide-03-icon-battle-data.png" style="left:497px;top:451px;width:195px;height:195px;z-index:2">
<div class="a" data-t="label-battle" style="left:470px;top:688px;width:250px;text-align:center;font-weight:700;font-size:24px;color:#23211F;z-index:2">Battle Data</div>
<div class="disc" data-hias style="left:760px;top:372px;width:215px;height:215px;background:#C8452C;z-index:1"></div>
<img class="a" data-hias src="assets-uploaded/slide-03-icon-core-dust.png" style="left:783px;top:395px;width:168px;height:168px;z-index:2">
<div class="a" data-t="label-dust" style="left:760px;top:601px;width:215px;text-align:center;font-weight:700;font-size:24px;color:#23211F;z-index:2">Core Dust</div>
<div class="a" data-t="cetak" data-g="tumpuk" style="left:56px;top:756px;width:224px;background:#fff;outline:2px solid rgba(35,33,31,.16);padding:12px 12px 0 12px;transform:rotate(-2deg);z-index:3">
<div style="width:200px;height:445px;background-image:url('assets-uploaded/slide-03-roster.jpg');background-size:cover;background-position:50% 50%"></div>
<div style="font-weight:700;font-size:16px;line-height:1.2;padding:10px 2px 12px;color:#23211F">Roster</div>
</div>
<div class="a" data-t="isi1" style="left:330px;top:880px;width:694px;transform:rotate(-1.5deg);background:#0E7C6B;color:#fff;font-weight:700;font-size:30px;line-height:1.35;padding:24px 28px;z-index:4">Credits, Battle Data, sama Core Dust di awal itu dikit. Kalau dibagi ke semua orang, nggak ada yang jadi kuat.</div>
<div class="a" data-hias style="left:330px;top:1062px;width:64px;height:8px;background:#F2B705;z-index:4"></div>
<div class="a" data-t="isi2" style="left:330px;top:1090px;width:694px;font-weight:900;font-size:33px;line-height:1.3;color:#23211F;z-index:4">Fokus ke 5 orang dulu. Yang lain biarin ikut naik lewat Synchro.</div>
<div class="a" data-t="kredit" style="left:56px;top:1292px;width:968px;font-size:15px;font-weight:700;color:rgba(35,33,31,.82);z-index:9">Screenshot in-game GODDESS OF VICTORY: NIKKE &copy; Shift Up / Level Infinite</div>
</div></body></html>
"""

async def main():
    open(f"{OUT}/slide-3-v2.html", "w", encoding="utf-8").write(HTML)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + OUT + "/slide-3-v2.html")
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(400)
        masalah = await pg.evaluate(CEK)
        print("masalah:", len(masalah))
        for m in masalah:
            print(" ", m)
        await pg.screenshot(path=f"{OUT}/slide-3-v2.png")
        await b.close()

asyncio.run(main())
