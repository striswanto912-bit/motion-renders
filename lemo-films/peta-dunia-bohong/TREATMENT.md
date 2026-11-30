# TREATMENT.md — "Peta Dunia Bohong"

## Brief

- gaya: 3D Map Explainer (`map-explainer`)
- topik: proyeksi Mercator bohong soal ukuran negara (Greenland vs Afrika, Indonesia vs Greenland)
- durasi: 50 detik, vertikal 1080×1920, 24 fps
- bahasa: Indonesia (narasi + subtitle)
- voice: ElevenLabs WING (energetik, percaya diri, aksen Indonesia standar)
- musik: Openverse (CC0/CC BY) + foley prosedural
- storyboard: tidak
- channel: SiiWazz (Shorts Indonesia, sains "what if" / fakta menarik)
- gambar: peta DATAR Web Mercator (bukan mesh terrain) — film ini soal peta
  itu sendiri; dasarnya mosaik satelit Sentinel-2 asli (EOX, CC BY 4.0),
  globe dari citra yang sama. tanpa pilar data: kuantitasnya adalah
  outline negara itu sendiri (perbandingan ukuran asli), bukan batang.
  kamera FOV 40° (frame vertikal sempit, Atlantik butuh lebar).

## Logline

Peta yang kamu hafal sejak SD itu bohong — Greenland yang kelihatan segede
Afrika ternyata cuma seperempat belasnya, dan Indonesia hampir segede
Greenland.

arc: setup (peta Mercator, Greenland vs Afrika kelihatan sama) → turn
(Mercator 1569 buat pelaut; sudut benar, luas bohong; Greenland ditarik ke
khatulistiwa dan menciut) → ending (Indonesia vs Greenland hampir sama
besar → pertanyaan komentar).

## Tiga struktur calon

1. **drag-and-shrink (dipilih):** buka dengan peta Mercator, Greenland
   ditarik ke khatulistiwa dan menciut di depan mata; lalu dua perbandingan
   skala sama (Afrika vs Greenland, Indonesia vs Greenland). Paling
   Shorts-native: satu trik visual yang diulang dengan variasi, hook
   3 detik, native move gaya ini (kamera nyelam dari luar angkasa +
   drag + perbandingan skala sama).
2. **countdown 3 kebohongan peta:** tiga distorsi berurutan (ukuran,
   bentuk, jarak). Terasa kayak list, hook lebih lambat.
3. **sejarah dulu baru bukti:** Mercator 1569 → kenapa dibuat → baru
   bukti ukuran. Terlalu lambat buat Shorts, penonton kabur sebelum
   bukti.

dipilih #1 karena hook langsung, satu trik visual yang kuat, dan
transisinya cuma bisa dilakukan medium ini (kamera nyelam + drag di atas
medan beneran).

## Benchmark

- belajar: Vox / Johnny Harris map explainer (globe dive, perbandingan
  skala sama, penggaris ukur di atas peta); Half as Interesting
  (perbandingan ukuran asli, direct address, angka besar di layar).
- jangan ambil: shot, grafik, font, atau musik mereka.

## Shot list

1. 0–3,5 dtk — peta Mercator dunia datar, Atlantik di frame; Greenland
   dan Afrika kelihatan sama besar, Greenland outline amber menyala.
   Wide, push pelan. alasan: hook 3 detik, kebohongan langsung
   kelihatan.
2. 3,5–8,5 dtk — angka muncul: AFRIKA 30,37 JT KM² / GREENLAND
   2,16 JT KM². alasan: penonton dikasih angka dulu sebelum dibantah.
3. 8,5–13,3 dtk — verdict "14× LEBIH BESAR" di tengah layar.
   alasan: payoff angka, satu frame yang bisa di-screenshot.
4. 13,3–19,7 dtk — peta 1569: tiga garis rhumb lurus menyala di atas
   Atlantik, "1569 / GERARDUS MERCATOR". alasan: kenapa peta ini
   dibuat (buat pelaut, bukan buat ukuran).
5. 19,7–31,2 dtk — SIGNATURE: garis khatulistiwa muncul, lalu
   Greenland ditarik (drag) dari 72°LU ke khatulistiwa (25,0–30,8)
   dan menciut ke ukuran aslinya (×0,276); kamera tracking mengikuti
   drag. alasan: native move gaya ini, bukti yang tidak bisa
   dibantah — ukuran berubah karena lintang, bukan karena negaranya.
6. 31,2–38,5 dtk — CUT ke Asia Tenggara: outline Greenland ukuran
   asli di samping Indonesia + angka 1,90 JT vs 2,16 JT,
   "HAMPIR SAMA BESAR". alasan: twist lokal buat penonton Indonesia.
7. 38,5–43,5 dtk — CUT kembali ke peta dunia: pin Indonesia kecil
   vs pin Greenland besar. alasan: kebohongan ditegaskan sekali lagi
   sebelum pertanyaan.
8. 43,5–50 dtk — dissolve ke globe; end card: "PETA INI BOHONG." +
   pertanyaan komentar. alasan: bookend ke globe, ending mendadak
   (playbook), pertanyaan umpan komentar.

## Beat sheet (per detik)

- 0–3,5: peta Mercator, Greenland vs Afrika; l01 "Peta yang kamu
  hafal ini bohong."
- 3,5–8,5: angka muncul (30,37 jt / 2,16 jt); l02 "Lihat Greenland
  sama Afrika. Di peta, kelihatan sama besar."
- 8,5–13,3: verdict 14×; l03 "Tapi aslinya? Afrika empat belas kali
  lebih besar."
- 13,3–19,7: garis rhumb + 1569; l04 "Ini ulah Mercator, peta tahun
  seribu lima ratus enam puluh sembilan, dibuat buat pelaut."
- 19,7–27,3: garis rhumb dijelaskan + khatulistiwa muncul; l05
  "Garis lurus di peta artinya arah kompas tetap. Harganya? Ukuran
  dekat kutub jadi mengembang."
- 25,0–30,8: drag Greenland ke khatulistiwa, menciut; l06 "Tarik
  Greenland ke khatulistiwa, dia langsung menciut."
- 31,2–38,5: Indonesia vs Greenland skala sama; l07 "Dan ini
  Indonesia. Satu koma sembilan juta kilometer persegi, hampir sama
  besar dengan Greenland."
- 38,5–43,5: kembali ke peta dunia; l08 "Padahal di peta, Indonesia
  kelihatan kecil banget."
- 43,5–50: globe + pertanyaan; l09 "Negara apa yang paling bikin
  kamu kaget ukuran aslinya?"; end card 47,5–50.

## Narasi (lines.json, voice WING, eleven_v4)

| id | t (dtk) | teks |
|----|---------|------|
| l01 | 0.30 | Peta yang kamu hafal ini bohong. |
| l02 | 3.50 | Lihat Greenland sama Afrika. Di peta, kelihatan sama besar. |
| l03 | 8.50 | Tapi aslinya? Afrika empat belas kali lebih besar. |
| l04 | 13.30 | Ini ulah Mercator, peta tahun seribu lima ratus enam puluh sembilan, dibuat buat pelaut. |
| l05 | 19.70 | Garis lurus di peta artinya arah kompas tetap. Harganya? Ukuran dekat kutub jadi mengembang. |
| l06 | 27.30 | Tarik Greenland ke khatulistiwa, dia langsung menciut. |
| l07 | 31.20 | Dan ini Indonesia. Satu koma sembilan juta kilometer persegi, hampir sama besar dengan Greenland. |
| l08 | 38.90 | Padahal di peta, Indonesia kelihatan kecil banget. |
| l09 | 43.50 | Negara apa yang paling bikin kamu kaget ukuran aslinya? |

Total ±92 kata. Angka di TTS dieja (TECHNIQUE.md §4); angka di subtitle
ditulis digit. Durasi aktual per line (WING, eleven_v4): l01 2,48 dtk,
l02 4,72, l03 4,48, l04 6,08, l05 7,28, l06 3,52, l07 7,36, l08 3,92,
l09 3,60 — total 43,44 dtk suara dalam film 50 dtk.

## Cue map

- tempo 112 BPM, 4/4, ~0,54 detik/ketukan. potongan di ketukan: 0, 3,5,
  8,5, 13,3, 19,7, 25,0, 31,2, 38,5, 43,5, 47,5.
- instrumen (palet gaya): petik rendah sebagai pulse, cello spiccato
  saat kamera bergerak, glockenspiel tiap ada yang menyala, drum di
  downbeat, horn swell di bawah angka 14×.
- narasi/subtitle nempel di ketukan, hold ≥ 1,8 detik.

## Sound design

- ambience: udara tipis dataran tinggi yang menebal saat kamera turun;
  laut di bawah shot rendah.
- foley: whoosh tiap dive (0, 19,7, 38,5, 43,5), data tick tiap
  angka muncul (4,0, 5,0), ding tiap reveal (8,5, 31,2, 47,5),
  whoosh panjang saat drag (25,0), pop saat menciut (27,3).
- jeda sunyi (bed menipis, suara jalan terus): 24,3–25,0 dtk (sebelum
  drag) dan 42,9–43,5 dtk (sebelum pertanyaan).
- musik: bed Openverse "Harmonic Ambient Classical Theme" oleh TheoJT
  (CC BY, freesound 698281), duck di bawah narasi; narasi ~10 dB di
  atas musik.

## Subtitle & title design

- subtitle: satu baris Indonesia di rak legenda kiri bawah, garis vertikal
  amber, di atas lantai gradien gelap (bahasa film saja — demo pakai
  dua bahasa, film ini satu bahasa, per DIRECTOR.md §1).
- type: Barlow Condensed (OFL) untuk Latin; nama negara 600, angka data
  600 besar (70–96 px); label di atas darat tinta cokelat gelap, di atas
  laut biru laut pucat; tanpa outline/drop shadow.
- kinetic type ≤6 kata per scene (playbook/REFERENCE-STYLE); label
  memudar sebelum kepotong tepi frame.
- judul akhir: pin di tempat + ring pulse + leader line ke judul di ruang
  kosong (laut).
- sumber: satu baris kecil di pojok (data, lisensi citra, "rute
  skematis", faktor perbesaran vertikal).

## Peta (DIRECTOR.md §13)

- Tanpa garis batas negara di mana pun (hanya garis pantai — Greenland,
  Afrika, Indonesia semuanya pulau/benua jadi outline = garis pantai).
- Bingkai menghindari China: shot pembuka globe Atlantik; shot
  Indonesia dibingkai ketat di Asia Tenggara (Indonesia + Australia +
  Samudra Hindia), China di luar frame.
- Tidak ada daftar "negara" yang menyebut Taiwan/Hong Kong/Makau.
- Sebelum delivery, perbesar semua shot peta dan cek aturan §13;
  CREDITS menyebut data peta + sumber + lisensi.

## Fakta (FACTS.md)

- Mercator 1569, Gerardus Mercator, konformal, buat navigasi (garis
  rhumb lurus).
- Greenland 2.166.086 km²; Afrika ~30.365.000 km²; rasio ~14,0×.
- Indonesia total 1.904.569 km² (darat 1.811.569 km²).
- Di peta Mercator Greenland kelihatan sama besar / sedikit lebih besar
  dari Afrika.

## Deliverables

peta-dunia-bohong.mp4 (50,00 dtk, 1080×1920, 24 fps, −14 LUFS),
poster.jpg, subtitles_id.srt, TREATMENT.md, CREDITS, FACTS.md,
build.sh.
