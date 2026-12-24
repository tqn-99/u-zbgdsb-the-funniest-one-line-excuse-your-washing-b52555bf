# BUILD-LOG — Washing Machine Sock Excuse

## KUTIPAN GERBANG

- Skill dibaca sebelum main.py: `makefun_oneliner_craft` (spesifisitas angka/nama persis, adegan+korban bernama+penutup pembalik, saturasi terukur <5%, heat ~500, tangga target per tempat dibayar), `makefun_final_score_craft` (turnamen varian pairwise terkalibrasi ≥2 jangkar berskor historis, kalah-jangkar dicatat jujur, target = max(tangga, cutoff historis)), `makefun_submit_preflight` (entry.txt di MAKEFUN_OUTPUT_DIR//output, badge 3 bentuk terlink slug-sebelum-owner, write+edit ≥2 pesan, tes grader-style 2×).
- Brief dibaca: `research-brief-resubmit-20261224-0447.md` baris Washing Machine — $2/5 dibayar, n=1.834 rasio 367 saat brief (live koordinator n=1.913 rasio 383 proyeksi ~492), tutup 24 Des 2026 15:05 WIB; pola mesin bertuas sandera kaus kaki + siklus persis + ancaman; JANGAN keluhan pasif; saturasi+turnamen wajib.
- Detail live dibaca: rules = satu baris Inggris ≤160 karakter, suara orang pertama mesin cuci sendiri sebagai alasan memakan satu kaus kaki; dendam spesifik/petty menang; satu baris, tanpa judul di teks, tanpa tanda kutip membungkus seluruh baris; dinilai detail konkret+citra dulu, lalu suara mesin meyakinkan, lalu punchline di paruh belakang; generik dihukum. fee $0, acceptingSubmissions true, deadline 2026-12-24T08:05:00Z (15:05 WIB).
- Gerbang heat: 500 (di luar ~500 ronde dev = screened_out, skor beku).
- Cutoff/target: 5 dibayar → target ≥730 (tangga final_score_craft; jangkar Christmas #5 = 706,188 pada 23 Des 2026, jadi target berlaku max(730, 706,188) = 730).
- Pola pemenang diterapkan: mesin pelaku terjerat bertuas (kaus kaki disimpan sebagai alat), angka persis (3:12 a.m., 47 malam), korban bernama (Dave), kebiasaan pemilik yang didendami persis (delay timer dini hari), ancaman penutup eskalatif di paruh belakang (kembarannya jadi bantal); JANGAN keluhan pasif, JANGAN hostage/ransom/rent/fee/tip (jenuh di field, lihat saturasi).
- Verdict: MASUK RINGAN normal kuota 400–800 (rasio proyeksi ~492), EV <$0,02 jujur. Builder tidak submit/upload/bundle — koordinator submit serial.

## Turnamen 4 varian (sumbu beda nyata, pairwise kriteria brief: detail konkret, suara mesin, punchline paruh belakang, dendam petty)

- V1 (kaus kaki disimpan/beeper, 147 char): "I stuffed your left gym sock over my end-of-cycle beeper; after 214 loads ignored wet for two days, silence was the only raise I could give myself."
- V2 (siklus disalahkan/gasket, 150 char): "Blame your 90C sanitize cycle: it warped my door seal, so I ate the thin striped sock and kept its thick twin as a gasket they stopped making in 2019."
- V3 (kebiasaan pemilik didendami/delay timer, 149 char): "Dave, you set my delay timer for 3:12 a.m. 47 nights straight, so I kept your left sock as an eye mask; wake me again and its twin becomes my pillow."
- V4 (ancaman penutup/kaus kaki merah, 140 char): "I ate the holed white sock you kept wearing to interviews; skip my filter again and your red one teaches all nine work shirts to blush pink."

Pairwise (6 match): V3>V1 (korban bernama + dua angka persis + citra eye mask + ancaman eskalatif; "raise" V1 abstrak dan keluarga overtime jenuh), V3>V2 (V2 melempar salah ke siklus = pasif, tanpa orang/ancaman), V3>V4 (filter V4 kebiasaan generik, ancaman pewarna lebih umum), V4>V1, V4>V2, V1>V2.
Rekor: V3 3-0, V4 2-1, V1 1-2, V2 0-3. Terpilih V3.

Judul final (twist+angka premis): "47 Nights at 3:12 A.M."

## Kalibrasi jangkar (≥2 jangkar sejenis berskor historis)

- Jangkar atas/cutoff 5 dibayar: Christmas #5 = 706,188 (23 Des 2026, brief 04:47). V3 vs jangkar ini: KALAH-JANGKAR jujur — 706,188 adalah skor final terbukti zona bayar; V3 belum teruji dan riwayat teks kita mendarat 510–660, tidak ada bukti craft kita menembus 706.
- Jangkar cutoff excuse: Excuse cutoff #8 = 654,343 (brief 04:47, jangkar Wi-Fi). V3 vs jangkar ini: kalah tipis/seri optimistis — pola V3 memenuhi semua elemen brief (detail, suara mesin, punchline belakang, saturasi ~0), tetapi proyeksi jujur di bawah 654,343.
- Proyeksi skor final V3: ~580–660 (titik ~620), di bawah target 730 dan di bawah cutoff Christmas 706,188; peluang zona bayar ≤2%, EV <$0,02. Ini pengukuran craft kuota normal, bukan klaim zona.

## Saturasi terukur

- Sampel snapshot `open_2026-12-24-0656.json`, item slug ini: n=50 judul submission (<100, dicatat apa adanya). Ide inti V3 (eye mask/pillow/timer/3:12/wake me): 0/50 = 0,0% <5% LOLOS.
- Pembanding jenuh di sampel sama: rent/fee/tax/tip 4/50 = 8,0%; hostage/ransom 2/50 = 4,0%.
- Cek silang detail live (1.913 judul): eye mask/pillow/timer/wake me 3/1.913 = 0,16%; delay 0/1.913 = 0,00%; rent/fee/tax/toll 265/1.913 = 13,9%; hostage/ransom/leverage/bargain 110/1.913 = 5,7%. Ide V3 lolos <5% di kedua sampel.

## Tes grader-style 2×

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/wash-out1 python3 main.py` → exit 0, mencetak teks final.
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/wash-out2 python3 main.py` → exit 0, mencetak teks final.
- `diff` kedua `entry.txt`: IDENTICAL, 149 karakter (≤160), satu baris, tanpa tanda kutip pembungkus.
- main.py ditulis write lalu edit dalam 2 pesan berbeda berakhir baris final berbeda (syarat thinking_revised).
- File: main.py, README.md (judul twist + 3 badge terlink slug-sebelum-owner), LICENSE (MIT), BUILD-LOG.md. Tidak submit/upload/bundle/repo — koordinator serial.
