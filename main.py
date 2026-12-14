#!/usr/bin/env python3
"""Suara baterai 3% untuk bounty make.fun.

Brief-nya sederhana: satu baris, maksimal 25 kata, diucapkan baterai
ponsel yang sisa dayanya tinggal 3% dan punya pendapat soal bagaimana
pemiliknya menghabiskan charge-nya. Juri membaca baris itu dari
/output/entry.txt, jadi tugas script ini cuma satu: menaruh byte yang
tepat di sana, plus cermin lokal di ./output/entry.txt supaya run di
mesin sendiri bisa diverifikasi tanpa menyentuh path penilaian.

Sengaja tidak ada yang pintar di sini. Barisnya konstanta tetap, tidak
ada input dari mana pun, tidak ada random, jam, atau jaringan. Dijalankan
sekali atau seratus kali, file yang keluar selalu identik.
"""

import os
from pathlib import Path

# Baris entrinya. Dipecah dua baris sumber hanya demi keterbacaan;
# Python menggabungkannya sebelum apa pun berjalan, jadi nilainya tetap
# satu kalimat utuh tanpa putus.
BATTERY_LINE = (
    "3% left: you watched 47 minutes of a stranger organizing a junk "
    "drawer, then opened Maps like I'd been saving myself for this."
)

# Path penilaian yang dibaca juri, dan cermin lokalnya.
JUDGE_PATH = "/output/entry.txt"
MIRROR_PATH = Path.cwd() / "output" / "entry.txt"


# Batas brief, ditegakkan saat startup: maksimal 25 kata dalam baris,
# dan file output harus berisi 1-200 karakter UTF-8. Mengecek di sini
# membuat edit ceroboh pada BATTERY_LINE di masa depan gagal keras di
# script ini, bukan diam-diam saat penilaian.
MAX_WORDS = 25
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """SystemExit bila *text* melanggar batas brief bounty."""
    words = len(text.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entri {words} kata; batasnya {MAX_WORDS}")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entri {len(text)} karakter; gate-nya {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text:
        raise SystemExit("entri harus satu baris")
    # Gate tambahan: output final (teks + newline) harus tetap di dalam
    # batas byte UTF-8 penilaian, dan teks tidak boleh kosong/whitespace.
    assert text.strip() == text and text, "entri kosong atau berpadding"
    assert len((text + "\n").encode("utf-8")) <= MAX_CHARS + 1


def write_line(destination):
    """Tulis BATTERY_LINE + satu newline ke *destination* (UTF-8).

    Folder induk dibuat bila perlu, supaya script tetap jalan dari
    checkout bersih yang belum punya folder output/.
    """
    destination = str(destination)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(BATTERY_LINE + "\n")
    return destination


def main():
    """Tulis entri ke setiap tujuan yang bisa menerimanya.

    Path penilaian dicoba duluan. Kalau satu tujuan tidak bisa ditulis
    (misalnya /output di mesin developer, atau working directory
    read-only saat penilaian), tujuan lain tetap dapat file-nya.
    Program hanya gagal kalau tidak ada satu pun tujuan yang berhasil.
    """
    validate(BATTERY_LINE)
    written = []
    for destination in (JUDGE_PATH, MIRROR_PATH):
        try:
            written.append(write_line(destination))
        except OSError:
            continue
    if not written:
        raise SystemExit("entry.txt tidak bisa ditulis ke mana pun")
    for path in written:
        print(path)


if __name__ == "__main__":
    main()
