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
        if jenis not in ("feed", "story"):
            raise ValueError(f"jadwal.csv baris {nomor}: jenis harus feed atau story, bukan {jenis!r}")
        if not (akar / gambar).is_file():
            raise ValueError(f"jadwal.csv baris {nomor}: gambar tidak ada: {gambar}")
        waktu = baca_waktu(baris["tanggal"], baris["jam"])
        hasil.append({
            "id": f"{waktu:%Y-%m-%d %H:%M}|{jenis}|{gambar}",
            "waktu": waktu,
            "jenis": jenis,
            "gambar": gambar,
        })
    return sorted(hasil, key=lambda b: b["waktu"])


def buat_api(token):
    def panggil(metode, path, data):
        url = f"{API}/{path}"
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


def buat_wadah(api, ig_id, akar, jenis, gambar, url_dasar, jeda):
    data = {"image_url": f"{url_dasar}/{urllib.parse.quote(gambar)}"}
    if jenis == "story":
        data["media_type"] = "STORIES"
    else:
        keterangan = (akar / gambar).with_suffix(".txt")
        data["caption"] = keterangan.read_text(encoding="utf-8-sig").strip()
    wadah = api("POST", f"{ig_id}/media", data)["id"]
    for _ in range(30):
        status = api("GET", wadah, {"fields": "status_code"})["status_code"]
        if status == "FINISHED":
            return wadah
        if status in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram menolak gambar {gambar}: {status}")
        time.sleep(jeda)
    raise RuntimeError(f"gambar {gambar} belum selesai diproses Instagram")


def jalankan(akar, sekarang, api, ig_id, url_dasar, uji=False, jeda=10):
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
        try:
            wadah = buat_wadah(api, ig_id, akar, baris["jenis"], baris["gambar"], url_dasar, jeda)
        except Exception as galat:  # nothing published yet, safe to retry next run
            print("GAGAL:", baris["id"], galat)
            masalah += 1
            continue
        try:
            terbit = api("POST", f"{ig_id}/media_publish", {"creation_id": wadah})["id"]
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
    opsi = p.parse_args()

    ig_id = os.environ.get("IG_USER_ID", "")
    token = os.environ.get("IG_TOKEN", "")
    repo = os.environ.get("GITHUB_REPOSITORY", "")
    url_dasar = f"https://raw.githubusercontent.com/{repo}/{os.environ.get('GITHUB_REF_NAME', 'main')}"
    if not opsi.uji and not (ig_id and token and repo):
        # stay quiet until something is actually due, so setup does not send an email every run
        if not opsi.tes_story and all(b["waktu"] > datetime.now(WIB) for b in baca_jadwal(AKAR)):
            print("Token belum diisi, belum ada yang jatuh tempo")
            return
        sys.exit("IG_USER_ID, IG_TOKEN, atau GITHUB_REPOSITORY belum diisi")
    api = buat_api(token)

    if opsi.tes_story:
        wadah = buat_wadah(api, ig_id, AKAR, "story", opsi.tes_story, url_dasar, 10)
        api("POST", f"{ig_id}/media_publish", {"creation_id": wadah})
        print("Story tes terbit:", opsi.tes_story)
        return
    sys.exit(1 if jalankan(AKAR, datetime.now(WIB), api, ig_id, url_dasar, uji=opsi.uji) else 0)


if __name__ == "__main__":
    main()
