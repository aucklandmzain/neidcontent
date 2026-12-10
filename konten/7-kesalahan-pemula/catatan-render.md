# Slides 2–8 v2 — re-render dengan aset upload Alan
Carousel "7 Kesalahan Pemula di NIKKE" (NEID), 9 slide total.
Slide 1 = `slide-1-cover-final-v3.png` (tidak disentuh). Slide 9 = `slide-9.png` (tidak disentuh).
Slide 2–8 v2 = render ulang dari slide tipografi v1 yang ditolak Alan ("flop, polos, tanpa ciri khas NIKKE"), sekarang memakai screenshot/ikon in-game asli dari `assets-uploaded/` (24 file, semua terverifikasi visual).
Teks slide verbatim dari `draft-7-kesalahan-pemula.md` (versi humanizer). Tanpa generate gambar AI.
Logo: `logo/logo-neid.png` saja (final approved, D transparan). `logo-neid-d-fixed.png` tidak dipakai.
Checker: `seiyuufanbaseid/tools/majalah/dasar.py` CEK via Playwright (`/tmp/pwvenv`) — 0 masalah di semua slide 2–8 v2. `npx impeccable detect` tidak dijalankan (tidak terinstal), jadi tidak diklaim lolos.

## Verifikasi aset (sebelum render)
Semua 24 file dilihat sebagai contact sheet, isinya cocok dengan judulnya, tidak ada file yang salah:
- Slide 2: Synchro Device (layar Synchro, slot + grid) ✓, SSR mentok level (layar Upgrade) ✓
- Slide 3: Credits (kartu hitam/emas), Battle Data (USB biru), Core Dust (bola putih inti merah), roster (grid Nikke) ✓
- Slide 4: Burst I/II/III (heksagon hitam), Full Burst! (kuning), squad Tower ✓ — komposisi Burst 1-1-2 tidak terbaca di screenshot squad, jadi tidak diklaim dari screenshot; ikon Burst yang membawa poin itu.
- Slide 5: gear Tier 8 (armor merah), helm Tier 8 (helm merah), Upgrade Equipment LV02→LV03 ✓
- Slide 6: layar Skill Upgrade ✓, strip Skill Manual I/II/III ✓ (file bernama .png tapi isinya JPEG — dirender normal di Chromium), Simulation Room ✓ (582×302, low-res)
- Slide 7: banner Ordinary Recruit ✓, ikon gems (kristal biru) ✓, Wishlist ✓, Mileage Shop ✓
- Slide 8: battle Auto ✓, battle cover ✓, tombol Full Burst — CATATAN: file ini sebenarnya crop UI Burst-chain (marker I/II/III di atas potret), bukan tombol Full Burst mandiri. Tidak dipakai dan tidak dilabeli sebagai tombol di slide 8 v2.
- Tidak ada file yang hilang, rusak, atau tidak terbaca.

## Slide 2 v2 — Langsung naikin level SSR
- File: `slide-2-v2.png`, `slide-2-v2.html`, `build_slide2_v2.py` — checker 0 masalah.
- Aset: `slide-02-synchro-device.jpg` (hero, cetakan vertikal 400×888 kanan, utuh, caption "Synchro Device"), `slide-02-ssr-mentok-level.jpg` (cetakan kecil 480×260 kiri bawah, crop landscape 50% 35% memperlihatkan popup "Upgrade 65 > 68" + stat HP/ATK/DEF; bagian bawah popup terpotong crop, wajar sebagai crop majalah).
- Palet: biru gelap #044D91, kertas #FFFDF8, tinta #23211F. Angka "1" Dela 190px biru, strip biru "Synchro kebuka setelah Chapter 4 Stage 15."
- Nit: kata "SSR" di headline diwarnai biru — satu kata judul beda warna, itu pola yang dihindari di desain-majalah. Kalau mau ketat, jadikan hitam seperti kata lain.

## Slide 3 v2 — Naikin semua karakter yang didapat
- File: `slide-3-v2.png`, `slide-3-v2.html`, `build_slide3_v2.py` — checker 0 masalah.
- Aset: ketiga ikon 256×256 sebagai pin di atas disc beda ukuran/tinggi (Credits emas 320px, Battle Data teal-biru 250px, Core Dust merah bata 215px, masing-masing berlabel), `slide-03-roster.jpg` (cetakan vertikal miring −2°, caption "Roster", tampil utuh tanpa crop).
- Palet: kertas #FFFDF8, tinta #23211F, teal #0E7C6B, emas #F2B705, teal-biru #17808A, merah bata #C8452C.
- Catatan: baris ke-4 roster di file sumber memang terpotong sebagian di bawah — isi file sumbernya, bukan crop layout.

## Slide 4 v2 — Squad-nya nggak ada Burst I, II, III lengkap
- File: `slide-4-v2.png`, `slide-4-v2.html`, `build_slide4_v2.py` — checker 0 masalah.
- Aset: ketiga ikon Burst 170px sebaris dengan panah I → II → III + strip "I → II → III = FULL BURST", `slide-04-full-burst.jpg` (cetakan vertikal kanan), `slide-04-squad-1-1-2.jpeg` (cetakan kecil bawah-kanan, caption "Squad di Tower" saja, tanpa klaim komposisi dari screenshot).
- Palet: kertas #FFFDF8, tinta #23211F, kuning #F2B705, merah #D93A1E (angka "3" saja). Disc kuning mulai top 200, 30px di bawah logo, jadi tidak ada bentuk warna di belakang baris teks logo.
- Nit: ruang kertas kosong ~200px di kiri bawah (kolom kanan membawa dua cetakan). Dibiarkan sebagai whitespace majalah.

## Slide 5 v2 — Upgrade gear awal sampai mentok
- File: `slide-5-v2.png`, `slide-5-v2.html`, `build_slide5_v2.py` — checker 0 masalah (satu TABRAK pin-helm × pin-gear di render pertama, diperbaiki dengan data-g yang sama seperti stamp/print slide 1).
- Aset: `slide-05-helm-tier-8.png` (pin hero 300px di disc merah), `slide-05-gear-tier-8.png` (pin kecil, native 128px, tajam), `slide-05-upgrade-gear.jpg` (cetakan vertikal 330×733 kanan, rasio sumber cocok, tanpa crop, caption "Upgrade Equipment").
- Palet: merah gear #C1121F, kertas #FFFDF8, tinta #23211F. Stempel "TAHAN DI LEVEL 3" miring −6°.
- Batas: kedua ikon gear sumbernya 128×128. Helm di 300px (~2,3× upscale) masih oke tapi jangan dibesarkan lewat ~320px, nanti pixelate.

## Slide 6 v2 — Naikin semua skill sampai tinggi
- File: `slide-6-v2.png`, `slide-6-v2.html`, `build_slide6_v2.py` — checker 0 masalah.
- Aset: `slide-06-layar-skill.jpg` (hero, cetakan kanan, crop background-position 50% 39% supaya berakhir rapi sebelum catatan "When using Auto Select…"), `slide-06-icon-manual.png` (strip Skill Manual I/II/III utuh, selebar 968px).
- Tidak dipakai: `slide-06-simulation-room.png` — low-res dan tidak ada ruang bersih setelah strip + cetakan + teks + stempel; memaksakannya akan mengecilkan cetakan utama.
- Palet: kertas #FFFDF8, tinta #23211F, teal #0F8B9D. Stempel "TAHAN DI LEVEL 4".

## Slide 7 v2 — Habisin gems di banner biasa tanpa rencana
- File: `slide-7-v2.png`, `slide-7-v2.html`, `build_slide7_v2.py` — checker 0 masalah (di render pertama angka "6" setengah tertutup cetakan banner — diperbaiki dengan mengecilkan 280→220px dan memindah ke celah).
- Aset: `slide-07-banner-reguler.png` (hero, cetakan kanan, caption "Ordinary Recruit"), `slide-07-icon-gems.png` (pin besar 300px), `slide-07-mileage.png` (strip bawah, tombol "Mileage Shop" terbaca).
- Tidak dipakai: `slide-07-wishlist.png` — butuh lebar ≥250px supaya terbaca, tidak ada ruang sebesar itu tanpa menyesakkan slide; poin Wishlist dibawa strip "40 PULL = WISHLIST KEBUKA".
- Palet: kertas #FFFDF8, tinta #23211F, biru gems #044D91, pink #E85D8A (strip).

## Slide 8 v2 — Semua pertarungan dibiarin auto
- File: `slide-8-v2.png`, `slide-8-v2.html`, `build_slide8_v2.py` — checker 0 masalah (dua kali render, dua-duanya 0).
- Aset: `slide-08-auto-battle.jpeg` (cetakan kiri, caption "Auto nyala", crop 50% 5% — tombol AUTO, damage, timer terlihat; kepala Marian utuh), `slide-08-cover.jpeg` (cetakan kanan, caption "Ngumpet di cover", crop 50% 85% — wajah, label COVERED, potret squad terlihat).
- Tidak dipakai: `slide-08-tombol-full-burst.png` — isinya crop UI Burst-chain, bukan tombol Full Burst mandiri; layout sudah penuh dan semua penempatan kandidat menutupi wajah/UI atau bertabrakan.
- Palet: kertas #FFFDF8, tinta #23211F, cokelat dusty #6B5B4A, oranye #E85D1A. Strip "SIMPAN FULL BURST BUAT BOS".

## Contact sheet
- `contact-sheet-1-9-v2.png` — slide 1 v3 + slide 2–8 v2 + slide 9, 3×3. Satu keluarga, komposisi tidak ada yang kembar di slide berurutan. Satu-satunya gambar yang dipakai di dua slide: tidak ada (keyart IGDB hanya di slide 1).
- Kredit visual di tiap slide 2–8: "Screenshot in-game GODDESS OF VICTORY: NIKKE © Shift Up / Level Infinite".

## Slide 4 v3 — revisi cooldown + re-enter Burst (10 Des 2026)
- File: `slide-4-v3.png`, `slide-4-v3.html`, `build_slide4_v3.py` — checker `dasar.py` CEK: **0 masalah** (render pertama 1 TABRAK angka "3" × cetakan Full Burst karena cetakan dinaikkan ke top 395; diperbaiki dengan mengecilkan cetakan jadi 268px dan turun ke top 438, render kedua 0 masalah). PNG dilihat ukuran penuh.
- Yang berubah dari v2: teks body diganti dengan revisi Alan — cooldown itu per karakter bukan per tingkat, rotasi harus cocok (Burst I dan II 20 detik, Burst III 40 detik bawa 2, Full Burst balik tiap 20 detik; Burst I/II 40 detik sendirian bikin rotasi kejebak cooldown tiap putaran kedua). Label cooldown ditambahkan di bawah tiap ikon Burst: I "cari yang 20 detik", II "cari yang 20 detik", III "40 detik, bawa 2". Komposisi 1-1-2 ditulis eksplisit sebagai baris tebal: "Squad 1-1-2: 1 Burst I, 1 Burst II, 2 Burst III, 1 slot bebas." Strip merah "Awas" di bawah: "Re-enter Burst (Tia, Rupee: Winter Shopper, Alice: Wonderland Bunny) balik ke tahap 1 lagi — nggak bisa jadi satu-satunya Burst I."
- Fakta (dicek 10 Des 2026, minimal 2 sumber per klaim): cooldown per karakter — Rappy-World burst guide + Mythossian team-building (Burst I/II kebanyakan 20 detik, sebagian 40 detik, segelintir 60 detik; Burst III 83/84 butuh 40 detik, tidak ada 60 detik); rotasi 20 detik — Rappy-World + Mythossian + Canned Jar crash course; re-enter Burst — Prydwen beginner guide + Mythossian + nikke.gg (Stage 1: Tia, Rupee: Winter Shopper, Alice: Wonderland Bunny, Avistar; Stage 2: Chime; tidak bisa jadi satu-satunya Burst I). Draf `draft-7-kesalahan-pemula.md` diperbarui (bagian Slide 4 + Catatan verifikasi) dengan fakta dan sumber ini.
- Layout: ikon diperkecil 170→150px supaya label cooldown muat; cetakan Full Burst diperkecil 284→268px dan turun ke top 438 supaya tidak menabrak angka "3"; baris komposisi dan strip Awas mengisi ruang kertas kosong kiri bawah yang di v2 dibiarkan kosong. Headline, palet (kertas #FFFDF8, kuning #F2B705, merah #D93A1E), logo final, dan kedua cetakan dipertahankan dari v2.
- Nit: headline jadi 3 baris ("Squad-nya nggak ada / Burst I, II, III / lengkap") karena font 54px di lebar 700px; masih rapi. Ujung bawah piringan kuning angka "3" sedikit tertutup cetakan Full Burst (tumpukan disengaja, seperti majalah). Strip Awas memakai em dash — sesuai teks yang diminta Alan.
- Slide 1, 2, 3, 5, 6, 7, 8, 9 tidak disentuh. Space review belum diperbarui ke v3 — itu tugas parent.
