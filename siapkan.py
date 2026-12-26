"""Run on the laptop: convert finished PNGs to JPEG and create the first jadwal.csv.

py -3.14 siapkan.py            keeps an existing jadwal.csv
py -3.14 siapkan.py --timpa    rewrites it
"""

import csv
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path

from PIL import Image

AKAR = Path(__file__).resolve().parent
HASIL = AKAR.parents[1] / "hasil"
MULAI = date(2026, 12, 28)  # first Monday of the schedule
SAMPAI = date(2027, 12, 31)

# Dates from catatan/rencana-hari-besar-2027.md. Islamic dates follow KHGT Muhammadiyah.
HARI_BESAR = [
    ("2027-01-01", "01-januari-tahun-baru", ""),
    ("2027-01-05", "27-rajab-isra-mikraj", "KHGT Muhammadiyah"),
    ("2027-01-23", "15-syaban-nisfu-syaban", "KHGT Muhammadiyah"),
    ("2027-02-08", "01-ramadan-marhaban", "KHGT Muhammadiyah"),
    ("2027-02-24", "17-ramadan-nuzulul-quran", "KHGT Muhammadiyah"),
    ("2027-03-09", "01-syawal-idulfitri", "KHGT Muhammadiyah"),
    ("2027-04-21", "21-april-hari-kartini", ""),
    ("2027-05-01", "01-mei-hari-buruh", ""),
    ("2027-05-02", "02-mei-hari-pendidikan", ""),
    ("2027-05-15", "09-zulhijah-arafah", "KHGT Muhammadiyah"),
    ("2027-05-16", "10-zulhijah-iduladha", "KHGT Muhammadiyah"),
    ("2027-05-20", "20-mei-kebangkitan-nasional", ""),
    ("2027-06-01", "01-juni-hari-lahir-pancasila", ""),
    ("2027-06-06", "01-muharam-tahun-baru-islam", "KHGT Muhammadiyah"),
    ("2027-06-15", "10-muharam-asyura", "KHGT Muhammadiyah"),
    ("2027-07-23", "23-juli-hari-anak", ""),
    ("2027-08-14", "12-rabiulawal-maulid-nabi", "KHGT Muhammadiyah"),
    ("2027-08-17", "17-agustus-kemerdekaan", ""),
    ("2027-09-04", "04-september-hari-pelanggan", ""),
    ("2027-10-01", "01-oktober-kesaktian-pancasila", ""),
    ("2027-10-02", "02-oktober-hari-batik", ""),
    ("2027-10-22", "22-oktober-hari-santri", ""),
    ("2027-10-28", "28-oktober-sumpah-pemuda", ""),
    ("2027-11-10", "10-november-hari-pahlawan", ""),
    ("2027-11-12", "12-november-hari-ayah", ""),
    ("2027-11-25", "25-november-hari-guru", ""),
    ("2027-12-22", "22-desember-hari-ibu", ""),
    ("2027-12-25", "27-rajab-isra-mikraj", "KHGT Muhammadiyah"),
]

# Stories tied to a moment: posted once on their date, never part of the rotation
MOMEN = [
    ("2027-02-01", "12-menjelang-ramadan", "KHGT Muhammadiyah"),
    ("2027-03-01", "13-menjelang-lebaran", "KHGT Muhammadiyah"),
    ("2027-03-16", "14-pulang-mudik", "KHGT Muhammadiyah"),
    ("2027-07-12", "15-masuk-sekolah", "cek kalender sekolah"),
]


def salin(folder, tujuan):
    keluar = AKAR / "media" / tujuan
    keluar.mkdir(parents=True, exist_ok=True)
    hasil = []
    for png in sorted((HASIL / folder).glob("*.png")):
        jpg = keluar / f"{png.stem}.jpg"
        with Image.open(png) as gambar:
            gambar.convert("RGB").save(jpg, quality=92)
        if png.with_suffix(".txt").exists():
            shutil.copyfile(png.with_suffix(".txt"), jpg.with_suffix(".txt"))
        elif tujuan == "feed":
            sys.exit(f"Caption tidak ada: {png.with_suffix('.txt')}")
        hasil.append(f"media/{tujuan}/{jpg.name}")
    return hasil


def hari(dari, pilihan):
    """Yield dates from `dari` to SAMPAI falling on the given weekdays (Monday is 0)."""
    while dari <= SAMPAI:
        if dari.weekday() in pilihan:
            yield dari
        dari += timedelta(days=1)


def main():
    feed = salin("feed", "feed")
    story = salin("story", "story")
    salin("hari-besar/story", "hari-besar")
    momen = {f"media/story/{nama}.jpg" for _, nama, _ in MOMEN}
    story = [g for g in story if g not in momen]

    jadwal = AKAR / "jadwal.csv"
    if jadwal.exists() and "--timpa" not in sys.argv:
        print("jadwal.csv sudah ada, tidak diubah")
        return
    baris = [(t.isoformat(), "10:00", "feed", g, "") for t, g in zip(hari(MULAI, {0, 2, 4}), feed)]
    baris += [(t.isoformat(), "10:00", "story", story[i % len(story)], "")
              for i, t in enumerate(hari(MULAI, {1, 3, 5}))]
    baris += [(t.isoformat(), "10:00", "threads", g, "") for t, g in zip(hari(MULAI, {0, 2, 4}), feed)]
    baris += [(t, "10:00", "story", f"media/story/{n}.jpg", c) for t, n, c in MOMEN]
    baris += [(t.isoformat(), "10:00", "facebook", g, "") for t, g in zip(hari(MULAI, {0, 2, 4}), feed)]
    for tanggal, nama, catatan in HARI_BESAR:
        gambar = f"media/hari-besar/{nama}.jpg"
        if not (AKAR / gambar).is_file():
            sys.exit(f"Gambar hari besar tidak ada: {gambar}")
        baris.append((tanggal, "07:00", "story", gambar, catatan))
        baris.append((tanggal, "07:00", "threads", gambar, catatan))
        baris.append((tanggal, "07:00", "facebook", gambar, catatan))
    # every Instagram Story also goes to the Facebook Page
    baris += [(t, j, "fbstory", g, c) for t, j, jenis, g, c in baris if jenis == "story"]
    with jadwal.open("w", newline="", encoding="utf-8-sig") as f:
        tulis = csv.writer(f)
        tulis.writerow(["tanggal", "jam", "jenis", "gambar", "catatan"])
        tulis.writerows(sorted(baris))
    print(f"jadwal.csv: {len(baris)} baris")


if __name__ == "__main__":
    main()
