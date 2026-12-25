"""Weekly: refresh the 60-day Threads token and store it back in the repo secrets."""

import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request


def main():
    token = os.environ.get("THREADS_TOKEN", "")
    if not token:
        print("Threads belum disiapkan")
        return
    if not os.environ.get("GH_TOKEN"):
        sys.exit("GH_PAT belum diisi, token Threads tidak bisa diperpanjang")
    url = "https://graph.threads.com/refresh_access_token?" + urllib.parse.urlencode(
        {"grant_type": "th_refresh_token", "access_token": token})
    try:
        with urllib.request.urlopen(url, timeout=60) as jawaban:
            baru = json.load(jawaban)["access_token"]
    except urllib.error.HTTPError as galat:
        # never echo the URL, it carries the token
        sys.exit(f"Perpanjangan ditolak: {galat.read().decode(errors='replace')[:500]}")
    subprocess.run(["gh", "secret", "set", "THREADS_TOKEN", "-R", os.environ["GITHUB_REPOSITORY"]],
                   input=baru, text=True, check=True)
    print("Token Threads diperpanjang 60 hari")


if __name__ == "__main__":
    main()
