"""Publish due rows of jadwal.csv to Instagram. Standard library only."""

import argparse
import csv
import io
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

AKAR = Path(__file__).resolve().parent
API = "https://graph.facebook.com/v27.0"
API_THREADS = "https://graph.threads.com/v1.0"
WIB = timezone(timedelta(hours=7))
BATAS_TELAT = timedelta(hours=12)


def baca_waktu(tanggal, jam):
    # Excel with an Indonesian locale rewrites dates as dd/mm/yyyy and times as 10.00
    teks = f"{tanggal.strip()} {jam.strip().replace('.', ':')[:5]}"
    for pola in ("%Y-%m-%d %H:%M", "%d/%m/%Y %H:%M"):
        try:
            return datetime.strptime(teks, pola).replace(tzinfo=WIB)
        except ValueError:
            pass
    raise ValueError(f"tanggal/jam tidak terbaca: {teks!r}")


def baca_jadwal(akar):
    teks = (akar / "jadwal.csv").read_text(encoding="utf-8-sig")
    kepala = teks.split("\n", 1)[0]
    pemisah = ";" if ";" in kepala else ","
    hasil = []
    for nomor, baris in enumerate(csv.DictReader(io.StringIO(teks), delimiter=pemisah), start=2):
        if not (baris.get("tanggal") or "").strip():
            continue
        jenis = baris["jenis"].strip().lower()
        gambar = baris["gambar"].strip()
        if jenis not in ("feed", "story", "threads"):
            raise ValueError(f"jadwal.csv baris {nomor}: jenis harus feed, story, atau threads, bukan {jenis!r}")
        if not (akar / gambar).is_file():
            raise ValueError(f"jadwal.csv baris {nomor}: gambar tidak ada: {gambar}")
        if jenis != "story" and not (akar / gambar).with_suffix(".txt").is_file():
            raise ValueError(f"jadwal.csv baris {nomor}: caption .txt tidak ada untuk {gambar}")
        waktu = baca_waktu(baris["tanggal"], baris["jam"])
        hasil.append({
            "id": f"{waktu:%Y-%m-%d %H:%M}|{jenis}|{gambar}",
            "waktu": waktu,
            "jenis": jenis,
            "gambar": gambar,
        })
    return sorted(hasil, key=lambda b: b["waktu"])


def buat_api(token, dasar=API):
    def panggil(metode, path, data):
        url = f"{dasar}/{path}"
        isi = None
        if metode == "GET":
            url += "?" + urllib.parse.urlencode(data)
        else:
            isi = urllib.parse.urlencode(data).encode()
        permintaan = urllib.request.Request(
            url, data=isi, method=metode, headers={"Authorization": f"Bearer {token}"})
        try:
            with urllib.request.urlopen(permintaan, timeout=60) as jawaban:
                return json.load(jawaban)
        except urllib.error.HTTPError as galat:
            pesan = galat.read().decode(errors="replace")[:500]
            raise RuntimeError(f"{metode} {path}: HTTP {galat.code} {pesan}") from None

    return panggil


def buat_wadah(api, akun, akar, jenis, gambar, url_dasar, jeda):
    data = {"image_url": f"{url_dasar}/{urllib.parse.quote(gambar)}"}
    if jenis == "story":
        data["media_type"] = "STORIES"
    else:
        keterangan = (akar / gambar).with_suffix(".txt").read_text(encoding="utf-8-sig").strip()
        if jenis == "threads":
            data = {"media_type": "IMAGE", **data, "text": keterangan}
        else:
            data["caption"] = keterangan
    tujuan, kolom = ("threads", "status") if jenis == "threads" else ("media", "status_code")
    wadah = api("POST", f"{akun}/{tujuan}", data)["id"]
    for _ in range(30):
        status = api("GET", wadah, {"fields": kolom})[kolom]
        if status == "FINISHED":
            if jenis == "threads":
                time.sleep(jeda * 3)  # Meta: publishing too soon fails with "Media Not Found"
            return wadah
        if status in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"gambar {gambar} ditolak: {status}")
        time.sleep(jeda)
    raise RuntimeError(f"gambar {gambar} belum selesai diproses")


def jalankan(akar, sekarang, apis, url_dasar, uji=False, jeda=10):
    """Return the number of failed or missed rows."""
    berkas = akar / "terkirim.json"
    catatan = json.loads(berkas.read_text(encoding="utf-8")) if berkas.exists() else {}
    masalah = 0

    def catat(kunci, status, keterangan):
        catatan[kunci] = {"status": status, "pada": f"{sekarang:%Y-%m-%d %H:%M}", "keterangan": keterangan}
        berkas.write_text(json.dumps(catatan, indent=1, ensure_ascii=False), encoding="utf-8")

    for baris in baca_jadwal(akar):
        if baris["id"] in catatan or baris["waktu"] > sekarang:
            continue
        if uji:
            print("AKAN DIPOSTING:", baris["id"])
            continue
        if sekarang - baris["waktu"] > BATAS_TELAT:
            print("TERLEWAT:", baris["id"])
            catat(baris["id"], "terlewat", "")
            masalah += 1
            continue
        platform = "threads" if baris["jenis"] == "threads" else "ig"
        if platform not in apis:  # not recorded, so it still goes out if set up in time
            print("BELUM DISIAPKAN:", baris["id"])
            masalah += 1
            continue
        api, akun = apis[platform]
        try:
            wadah = buat_wadah(api, akun, akar, baris["jenis"], baris["gambar"], url_dasar, jeda)
        except Exception as galat:  # nothing published yet, safe to retry next run
            print("GAGAL:", baris["id"], galat)
            masalah += 1
            continue
        try:
            tujuan = "threads_publish" if platform == "threads" else "media_publish"
            terbit = api("POST", f"{akun}/{tujuan}", {"creation_id": wadah})["id"]
        except Exception as galat:  # may or may not be live, never retry automatically
            print("PERIKSA DI INSTAGRAM:", baris["id"], galat)
            catat(baris["id"], "cek", str(galat))
            masalah += 1
            continue
        print("TERBIT:", baris["id"])
        catat(baris["id"], "terbit", terbit)
    return masalah


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--uji", action="store_true", help="hanya tampilkan yang akan diposting")
    p.add_argument("--tes-story", metavar="GAMBAR", help="terbitkan satu Story sekarang juga")
    p.add_argument("--tes-threads", metavar="GAMBAR", help="terbitkan satu postingan Threads sekarang juga")
    opsi = p.parse_args()

    repo = os.environ.get("GITHUB_REPOSITORY", "")
    url_dasar = f"https://raw.githubusercontent.com/{repo}/{os.environ.get('GITHUB_REF_NAME', 'main')}"
    apis = {}
    for platform, dasar, awalan, kunci_id in (
            ("ig", API, "IG", "IG_USER_ID"), ("threads", API_THREADS, "THREADS", "THREADS_USER_ID")):
        akun, token = os.environ.get(kunci_id, ""), os.environ.get(f"{awalan}_TOKEN", "")
        if akun and token and repo:
            apis[platform] = (buat_api(token, dasar), akun)

    for jenis, platform, terbitkan, gambar in (
            ("story", "ig", "media_publish", opsi.tes_story),
            ("threads", "threads", "threads_publish", opsi.tes_threads)):
        if gambar:
            if platform not in apis:
                sys.exit(f"Token {platform} belum diisi")
            api, akun = apis[platform]
            wadah = buat_wadah(api, akun, AKAR, jenis, gambar, url_dasar, 10)
            api("POST", f"{akun}/{terbitkan}", {"creation_id": wadah})
            print(f"Tes {jenis} terbit:", gambar)
            return
    sys.exit(1 if jalankan(AKAR, datetime.now(WIB), apis, url_dasar, uji=opsi.uji) else 0)


if __name__ == "__main__":
    main()
