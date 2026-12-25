"""Run on the laptop, in your own terminal: turn a Graph API Explorer token into GitHub secrets.

Nothing is printed or saved to disk except the Page name and Instagram username.
"""

import getpass
import json
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://graph.facebook.com/v27.0"
API_THREADS = "https://graph.threads.com"
REPO = "novionics/emaklaundry-posting"


def ambil(path, data, dasar=API):
    url = f"{dasar}/{path}?{urllib.parse.urlencode(data)}"
    try:
        with urllib.request.urlopen(url, timeout=60) as jawaban:
            return json.load(jawaban)
    except urllib.error.HTTPError as galat:
        # never echo the URL, it carries the tokens
        sys.exit(f"Ditolak Meta: {galat.read().decode(errors='replace')[:500]}")


def cari_halaman(app_id, app_secret, token_pendek, ambil=ambil):
    panjang = ambil("oauth/access_token", {
        "grant_type": "fb_exchange_token", "client_id": app_id,
        "client_secret": app_secret, "fb_exchange_token": token_pendek})["access_token"]
    halaman = ambil("me/accounts", {
        "fields": "name,access_token,instagram_business_account{id,username}",
        "access_token": panjang})["data"]
    return [h for h in halaman if h.get("instagram_business_account")]


def simpan(nama, nilai):
    subprocess.run(["gh", "secret", "set", nama, "-R", REPO], input=nilai, text=True, check=True)


def threads():
    print("Tempelan tidak akan terlihat.")
    token = getpass.getpass("Token dari User Token Generator Threads: ").strip()
    rahasia = getpass.getpass("Threads App Secret: ").strip()
    try:
        token = ambil("access_token", {"grant_type": "th_exchange_token", "client_secret": rahasia,
                                       "access_token": token}, API_THREADS)["access_token"]
    except SystemExit as galat:
        # the dashboard generator may already hand out a long-lived token, which cannot be exchanged
        print(f"{galat}\nToken dipakai apa adanya. Cek masa berlakunya di "
              "https://developers.facebook.com/tools/debug/accesstoken/")
    saya = ambil("v1.0/me", {"fields": "id,username", "access_token": token}, API_THREADS)
    if input(f"Akun Threads @{saya['username']}. Benar? (y/t): ").strip().lower() != "y":
        sys.exit("Dibatalkan")
    simpan("THREADS_USER_ID", saya["id"])
    simpan("THREADS_TOKEN", token)
    print("Selesai. THREADS_USER_ID dan THREADS_TOKEN tersimpan di GitHub.")


def main():
    if "threads" in sys.argv[1:]:
        return threads()
    print("Ketikan/tempelan tidak akan terlihat. Tempel lalu tekan Enter.")
    app_id = input("App ID: ").strip()
    app_secret = getpass.getpass("App Secret: ").strip()
    token = getpass.getpass("Token dari Graph API Explorer: ").strip()
    daftar = cari_halaman(app_id, app_secret, token)
    if not daftar:
        sys.exit("Tidak ada Halaman yang tertaut ke akun Instagram Bisnis. "
                 "Cek tautannya, lalu buat token lagi dan centang Halaman serta Instagram-nya.")
    for nomor, h in enumerate(daftar, start=1):
        print(f"{nomor}. {h['name']} -> @{h['instagram_business_account']['username']}")
    pilih = daftar[int(input("Nomor yang dipakai: ")) - 1]
    simpan("IG_USER_ID", pilih["instagram_business_account"]["id"])
    simpan("IG_TOKEN", pilih["access_token"])
    simpan("FB_PAGE_ID", pilih["id"])
    print("Selesai. IG_USER_ID, IG_TOKEN, dan FB_PAGE_ID tersimpan di GitHub.")


if __name__ == "__main__":
    main()
