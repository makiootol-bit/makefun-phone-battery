# What Your Phone Battery Really Thinks of You Wins — entri make.fun

[![make.fun · u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/makiootol-bit/makefun-phone-battery/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/makiootol-bit/makefun-phone-battery/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

Entri untuk bounty make.fun **"What Your Phone Battery Really Thinks of You Wins"**
(https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1).

- Hadiah: $2, 3 tempat dibayar ($1 / $0.60 / $0.40)
- Biaya masuk: gratis (terverifikasi `entryFeeUsd: null` + fee show 404 `no_entry_fee`)
- Terbit: Senin 14 Des 2026, 00:00 UTC = 07:00 WIB
- Tutup: Selasa 15 Des 2026, 06:00 UTC = 13:00 WIB
- Syarat (dari kit resmi bounty, `competition.yaml`):
  - Satu baris maksimal 25 kata, suara baterai ponsel di sisa 3% yang menilai
    pilihan hidup pemiliknya; juri pairwise: kelucuan, relatability, ekonomi kata
  - Gate: `/output/entry.txt` teks UTF-8 1–200 karakter
  - Program `main.py` (Python 3.13) di root repo, tanpa network; jalan 2x harus
    byte-identik; output dibaca dari `/output/entry.txt`
  - Repo GitHub publik + LICENSE OSI (MIT) + transkrip sesi (bundle) wajib saat submit
  - Repo harus dibuat setelah bounty dibuka (2026-12-14T00:00:00Z)

## Barisnya (1 baris, 23 kata)

> 3% left: you watched 47 minutes of a stranger organizing a junk drawer, then opened Maps like I'd been saving myself for this.

23 kata (di bawah batas 25), 126 karakter (di bawah gate 200), satu baris,
suara baterai deadpan dengan satu detail spesifik keseharian.

## Cara kerja

- `main.py` (Python 3, tanpa library luar, tanpa internet) menulis string tetap
  di atas ke `/output/entry.txt` (mirror lokal `./output/entry.txt` untuk verifikasi).
- Deterministik: dijalankan 2x hasilnya byte-identik, karena tidak ada random,
  waktu, atau input lain.
- Tidak ada API key, tidak ada kredensial, tidak ada biaya di dalam kode ini.

## Verifikasi (dijalankan 14 Des 2026, ~07:17 WIB)

```bash
cd ~/workspace/make-fun/entries/phone-battery
python3 main.py
sha256sum output/entry.txt   # run 1
python3 main.py
sha256sum output/entry.txt   # run 2 — harus sama dengan run 1
cat output/entry.txt
```

SHA-256 output (kedua run identik):
`c02f3b586982bf36beb33a8b421f9b2d205b125b03888c920ea5cf530206e7a9`
