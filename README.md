# Posting otomatis Instagram

GitHub Actions menjalankan `post.py` tiap 30 menit dan memposting baris `jadwal.csv` yang sudah waktunya.

## Mengubah jadwal
Ubah `jadwal.csv` (tanggal, jam WIB, `feed` atau `story`, gambar), lalu kirim ke GitHub.
Caption Feed diambil dari file `.txt` di samping gambar.

Gambar baru: taruh di `../../hasil/`, jalankan `py -3.14 siapkan.py`, lalu tambahkan barisnya di `jadwal.csv`.

## Hasil tiap posting (`terkirim.json`)
| Status | Arti | Tindakan |
|---|---|---|
| `terbit` | Sudah tayang | Tidak ada |
| `terlewat` | Telat lebih dari 12 jam, tidak diposting | Ubah tanggalnya bila masih mau tayang |
| `cek` | Instagram tidak menjawab pasti | Cek akun; bila belum tayang, hapus entri ini |

## Pemasangan sekali saja
1. Ubah @emaklaundry12 ke akun Bisnis, lalu tautkan ke Halaman Facebook Emak Laundry.
2. Di developers.facebook.com, buat aplikasi dengan izin `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`, `pages_show_list`.
3. Ambil token Halaman yang berumur panjang dan ID akun Instagram.
4. Di repo GitHub: Settings, Secrets and variables, Actions. Tambahkan `IG_USER_ID` dan `IG_TOKEN`.
5. Tab Actions, `posting`, Run workflow: centang `uji` dulu, lalu coba `tes_story` dengan satu gambar.

Token jangan ditulis di file mana pun atau dikirim lewat chat.

## Tes skrip
`py -3.14 -m unittest`
