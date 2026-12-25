# Rancangan: posting otomatis Instagram (disetujui 25 Desember 2026)

**Tujuan:** Feed dan Story @emaklaundry12 terposting sesuai jadwal tanpa laptop menyala.

**Di luar cakupan:** status WhatsApp, stiker Story, Facebook (tahap berikutnya), TikTok.

## Pendekatan yang dipertimbangkan
- Meta Business Suite: gratis, tetapi hanya 30 hari ke depan dan diisi manual.
- Postiz (self-hosted): ada kalender visual, tetapi berat dan butuh server menyala.
- **Dipilih:** skrip Python + GitHub Actions. Ringan, gambar disimpan di repo publik.

## Isi
- `jadwal.csv`: tanggal, jam (WIB), jenis, gambar, catatan. Caption dibaca dari `.txt` di samping gambar.
- `post.py`: memposting baris yang sudah waktunya lewat Instagram Graph API (token Halaman Facebook), dicatat di `terkirim.json`.
- Terlambat lebih dari 12 jam: tidak diposting, dicatat `terlewat`.
- Gagal setelah perintah terbit dikirim: dicatat `cek`, tidak diulang otomatis (mencegah posting ganda).
- `siapkan.py`: dijalankan di laptop, PNG ke JPEG dan membuat jadwal awal.
- Jadwal awal: Feed Senin/Rabu/Jumat 10.00; Story biasa Selasa/Kamis/Sabtu 10.00 sampai akhir 2027; Story hari besar hari H 07.00.

## Tambahan Threads (disetujui 26 Desember 2026)
- Jenis `threads`: 14 gambar Feed (hari dan jam sama) dan ucapan hari besar pukul 07.00. Story biasa tidak ikut.
- Token berlaku 60 hari; diperpanjang mingguan oleh `perpanjang.py` lewat secret `GH_PAT`.

## Tambahan Halaman Facebook (disetujui 26 Desember 2026)
- Jenis `facebook`: foto Halaman untuk gambar Feed dan ucapan hari besar. Story biasa tidak ikut.
- Memakai `IG_TOKEN` (token Halaman) dan secret `FB_PAGE_ID`; izin tambahan `pages_manage_posts`.
