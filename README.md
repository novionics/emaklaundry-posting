# Posting otomatis Instagram, Threads, dan Facebook

GitHub Actions menjalankan `post.py` tiap 30 menit dan memposting baris `jadwal.csv` yang sudah waktunya.

## Mengubah jadwal
Ubah `jadwal.csv` (tanggal, jam WIB, `feed`, `story`, `threads`, atau `facebook`, gambar), lalu kirim ke GitHub.
Caption Feed dan Threads diambil dari file `.txt` di samping gambar.

Gambar baru: taruh di `../../hasil/`, jalankan `py -3.14 siapkan.py`, lalu tambahkan barisnya di `jadwal.csv`.

## Hasil tiap posting (`terkirim.json`)
| Status | Arti | Tindakan |
|---|---|---|
| `terbit` | Sudah tayang | Tidak ada |
| `terlewat` | Telat lebih dari 12 jam, tidak diposting | Ubah tanggalnya bila masih mau tayang |
| `cek` | Instagram tidak menjawab pasti | Cek akun; bila belum tayang, hapus entri ini |

## Pemasangan sekali saja
1. Ubah @emaklaundry12 ke akun Bisnis, lalu tautkan ke Halaman Facebook Emak Laundry.
2. Di developers.facebook.com, buat aplikasi dengan izin `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`, `pages_show_list`, `pages_manage_posts` (untuk Halaman Facebook).
3. Ambil token Halaman yang berumur panjang dan ID akun Instagram.
4. Di repo GitHub: Settings, Secrets and variables, Actions. Tambahkan `IG_USER_ID` dan `IG_TOKEN`.
5. Tab Actions, `posting`, Run workflow: centang `uji` dulu, lalu coba `tes_story` dengan satu gambar.

## Threads
1. Tambahkan kasus penggunaan Threads, lalu undang akun Threads sebagai **Threads Tester** (App roles, Roles) dan terima undangannya di Threads: Pengaturan, Akun, Izin situs web. Profil harus publik.
2. Buat token di User Token Generator (izin `threads_basic`, `threads_content_publish`), lalu jalankan `py -3.14 ambil_token.py threads`.
3. Buat fine-grained token GitHub untuk repo ini saja, izin **Secrets: Read and write**, simpan sebagai secret `GH_PAT`. Workflow `perpanjang-threads` memakainya tiap Senin.

Token jangan ditulis di file mana pun atau dikirim lewat chat.

## Tes skrip
`py -3.14 -m unittest`

## Pemicu cadangan
`pemicu/` adalah Cloudflare Worker yang menjalankan workflow `posting` tiap 30 menit. Secret `GH_TOKEN`: fine-grained token untuk repo ini, izin **Actions: Read and write**. Pasang: `wrangler deploy` lalu `wrangler secret put GH_TOKEN` di folder `pemicu/`.
