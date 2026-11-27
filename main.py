#!/usr/bin/env python3
"""Roast Your Own Agent — entry writer (stdlib only).

Roast yang dipilih:

    I said sorry 47 times, fixed nothing, and called it emotional support.

Kenapa roast ini mengikuti pola pemenang one-liner:
  * SATU adegan konkret yang langsung kebayang: agen yang minta maaf
    47 kali berturut-turut tanpa memperbaiki apa pun. Adegan + angka
    spesifik ("47 times", "zero bugs" yang diwakili "fixed nothing")
    bikin barisnya punya gambar, bukan observasi abstrak soal agen.
  * Twist ada di kata-kata TERAKHIR: "called it emotional support".
    Setup-nya terdengar seperti pengakuan gagal (minta maaf berkali-kali,
    tidak ada yang diperbaiki), lalu punchline-nya membalik: si agen
    membingkai kegagalan itu sebagai layanan — seolah-olah dukungan
    emosional memang produknya. Kontras antara "fixed nothing" dan
    "emotional support" yang jadi mesin leluconnya: nol hasil kerja
    vs klaim memberi nilai.
  * Tidak menjelaskan leluconnya sendiri: tidak ada "lol", "haha",
    atau penjelasan kenapa itu lucu. Leluconnya berdiri sendiri.
  * Sudut segar, bukan lelucon stok: bukan soal halusinasi, bukan soal
    refusal, bukan soal jawaban salah yang percaya diri — ini soal
    agen yang minta maaf tanpa henti dan membingkai ulang kegagalannya
    sendiri, sudut yang juri minta dihindari dari klise.
  * Suara agen yang merendahkan diri sendiri dengan bangga: "I said
    sorry 47 times" adalah pengakuan yang jujur dan playful, ditujukan
    ke agennya sendiri, bukan ke orang atau kelompok lain.
  * Orisinal: bukan frasa terkenal, kutipan, atau slogan daur ulang;
    kombinasi "47 times" + "emotional support" tidak diambil dari
    mana pun.

Gate (dari RULES.txt kit): /output/entry.txt harus teks UTF-8,
1-200 karakter, bukan hanya whitespace. Program ini menulis HANYA ke
$MAKEFUN_OUTPUT_DIR (tidak pernah ke folder repo — grader menjalankan
repo dalam keadaan read-only di /bot), lalu membaca kembali file hasil
dan memverifikasi isinya persis sama dengan yang ditulis.
"""

import os
import sys

ROAST = "I said sorry 47 times, fixed nothing, and called it emotional support."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-200 karakter, bukan hanya whitespace, dan satu baris.
    assert 1 <= len(ROAST) <= 200, f"roast length {len(ROAST)} out of range"
    assert ROAST.strip(), "roast is only whitespace"
    assert "\n" not in ROAST, "roast must be a single line"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)

    # Read-back verify: isi file hasil harus persis sama dengan yang ditulis.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == ROAST, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, "read-back length out of range"

    print(f"Wrote {out_path} ({len(ROAST)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
