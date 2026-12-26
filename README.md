# Posting otomatis Instagram, Threads, dan Facebook

GitHub Actions menjalankan `post.py` tiap 30 menit dan memposting baris `jadwal.csv` yang sudah waktunya.

## Mengubah jadwal
Ubah `jadwal.csv` (tanggal, jam WIB, `feed`, `story`, `threads`, `facebook`, atau `fbstory` untuk Story Halaman Facebook, gambar), lalu kirim ke GitHub.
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

## Daftar jadwal

Salinan `jadwal.csv` per 26 Desember 2026 (jam WIB). Kalau berbeda, yang berlaku `jadwal.csv`.
Tanggal hijriah mengikuti Kalender Hijriah Global Tunggal (KHGT) Muhammadiyah.
Tanda * = tanggal masih perkiraan (kalender sekolah), cek menjelang hari H.

### Desember 2026

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Min 27 | 10:00 | [feed/14-sepatu-mandi](media/feed/14-sepatu-mandi.jpg) | IG Feed, Facebook, Threads |
| Sen 28 | 10:00 | [feed/01-lepas-beban](media/feed/01-lepas-beban.jpg) | IG Feed |
| Sel 29 | 10:00 | [feed/12-cucian-2027](media/feed/12-cucian-2027.jpg) | IG Feed, Facebook, Threads |
| Sel 29 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Rab 30 | 10:00 | [feed/02-banyak-waktu](media/feed/02-banyak-waktu.jpg) | IG Feed, Facebook, Threads |
| Kam 31 | 10:00 | [feed/13-koper-cucian](media/feed/13-koper-cucian.jpg) | IG Feed, Facebook, Threads |
| Kam 31 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |

### Januari 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Jum 1 | 07:00 | [hari-besar/01-januari-tahun-baru](media/hari-besar/01-januari-tahun-baru.jpg) | IG Story, FB Story, Facebook, Threads |
| Jum 1 | 10:00 | [feed/03-mulai-segar](media/feed/03-mulai-segar.jpg) | IG Feed, Facebook, Threads |
| Sab 2 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sen 4 | 10:00 | [feed/04-waktumu](media/feed/04-waktumu.jpg) | IG Feed, Facebook, Threads |
| Sel 5 | 07:00 | [hari-besar/27-rajab-isra-mikraj](media/hari-besar/27-rajab-isra-mikraj.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 5 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Rab 6 | 10:00 | [feed/05-dulunya-sofa](media/feed/05-dulunya-sofa.jpg) | IG Feed, Facebook, Threads |
| Kam 7 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Jum 8 | 10:00 | [feed/06-satu-urusan](media/feed/06-satu-urusan.jpg) | IG Feed, Facebook, Threads |
| Sab 9 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sen 11 | 10:00 | [feed/07-emak-urus](media/feed/07-emak-urus.jpg) | IG Feed, Facebook, Threads |
| Sel 12 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Rab 13 | 10:00 | [feed/08-urusan-emak](media/feed/08-urusan-emak.jpg) | IG Feed, Facebook, Threads |
| Kam 14 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Jum 15 | 10:00 | [feed/09-titip-saja](media/feed/09-titip-saja.jpg) | IG Feed, Facebook, Threads |
| Sab 16 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sen 18 | 10:00 | [feed/10-hujan-jemuran](media/feed/10-hujan-jemuran.jpg) | IG Feed, Facebook, Threads |
| Sel 19 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Rab 20 | 10:00 | [feed/11-tamu-datang](media/feed/11-tamu-datang.jpg) | IG Feed, Facebook, Threads |
| Kam 21 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Jum 22 | 10:00 | [feed/15-tinggal-setrika](media/feed/15-tinggal-setrika.jpg) | IG Feed, Facebook, Threads |
| Sab 23 | 07:00 | [hari-besar/15-syaban-nisfu-syaban](media/hari-besar/15-syaban-nisfu-syaban.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 23 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sen 25 | 10:00 | [feed/17-enam-jam](media/feed/17-enam-jam.jpg) | IG Feed, Facebook, Threads |
| Sel 26 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Rab 27 | 10:00 | [feed/16-karpet-titip](media/feed/16-karpet-titip.jpg) | IG Feed, Facebook, Threads |
| Kam 28 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Jum 29 | 10:00 | [feed/22-antar-jemput](media/feed/22-antar-jemput.jpg) | IG Feed, Facebook, Threads |
| Sab 30 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |

### Februari 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sen 1 | 10:00 | [feed/18-cuci-satuan](media/feed/18-cuci-satuan.jpg) | IG Feed, Facebook, Threads |
| Sen 1 | 10:00 | [story/12-menjelang-ramadan](media/story/12-menjelang-ramadan.jpg) | IG Story, FB Story |
| Sel 2 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Rab 3 | 10:00 | [feed/26-garansi](media/feed/26-garansi.jpg) | IG Feed, Facebook, Threads |
| Kam 4 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Jum 5 | 10:00 | [feed/19-lipat-sehari](media/feed/19-lipat-sehari.jpg) | IG Feed, Facebook, Threads |
| Sab 6 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sen 8 | 07:00 | [hari-besar/01-ramadan-marhaban](media/hari-besar/01-ramadan-marhaban.jpg) | IG Story, FB Story, Facebook, Threads |
| Sen 8 | 10:00 | [feed/27-cara-titip](media/feed/27-cara-titip.jpg) | IG Feed, Facebook, Threads |
| Sel 9 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Rab 10 | 10:00 | [feed/21-besok-dipakai](media/feed/21-besok-dipakai.jpg) | IG Feed, Facebook, Threads |
| Kam 11 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Jum 12 | 10:00 | [feed/25-jam-buka](media/feed/25-jam-buka.jpg) | IG Feed, Facebook, Threads |
| Sab 13 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sen 15 | 10:00 | [feed/23-kulit-sensitif](media/feed/23-kulit-sensitif.jpg) | IG Feed, Facebook, Threads |
| Sel 16 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Rab 17 | 10:00 | [feed/28-harga-kiloan](media/feed/28-harga-kiloan.jpg) | IG Feed, Facebook, Threads |
| Kam 18 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Jum 19 | 10:00 | [feed/20-anak-kos](media/feed/20-anak-kos.jpg) | IG Feed, Facebook, Threads |
| Sab 20 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sen 22 | 10:00 | [feed/24-dipilah-dulu](media/feed/24-dipilah-dulu.jpg) | IG Feed, Facebook, Threads |
| Sel 23 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Rab 24 | 07:00 | [hari-besar/17-ramadan-nuzulul-quran](media/hari-besar/17-ramadan-nuzulul-quran.jpg) | IG Story, FB Story, Facebook, Threads |
| Rab 24 | 10:00 | [feed/29-ngabuburit-santai](media/feed/29-ngabuburit-santai.jpg) | IG Feed, Facebook, Threads |
| Kam 25 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Jum 26 | 10:00 | [feed/30-mukena-wangi-tarawih](media/feed/30-mukena-wangi-tarawih.jpg) | IG Feed, Facebook, Threads |
| Sab 27 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |

### Maret 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sen 1 | 10:00 | [feed/31-sajadah-dan-karpet](media/feed/31-sajadah-dan-karpet.jpg) | IG Feed, Facebook, Threads |
| Sen 1 | 10:00 | [story/13-menjelang-lebaran](media/story/13-menjelang-lebaran.jpg) | IG Story, FB Story |
| Sel 2 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Rab 3 | 10:00 | [feed/32-baju-lebaran](media/feed/32-baju-lebaran.jpg) | IG Feed, Facebook, Threads |
| Kam 4 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Jum 5 | 10:00 | [feed/33-sibuk-bikin-kue](media/feed/33-sibuk-bikin-kue.jpg) | IG Feed, Facebook, Threads |
| Sab 6 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sen 8 | 10:00 | [feed/34-ekspres-sebelum-lebaran](media/feed/34-ekspres-sebelum-lebaran.jpg) | IG Feed, Facebook, Threads |
| Sel 9 | 07:00 | [hari-besar/01-syawal-idulfitri](media/hari-besar/01-syawal-idulfitri.jpg) | IG Story, FB Story, Facebook, Threads |
| Rab 10 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Rab 10 | 10:00 | [feed/39-deterjen-ramah](media/feed/39-deterjen-ramah.jpg) | IG Feed, Facebook, Threads |
| Kam 11 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Jum 12 | 10:00 | [feed/35-habis-silaturahmi](media/feed/35-habis-silaturahmi.jpg) | IG Feed, Facebook, Threads |
| Sab 13 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sen 15 | 10:00 | [feed/37-kemeja-hari-kerja](media/feed/37-kemeja-hari-kerja.jpg) | IG Feed, Facebook, Threads |
| Sel 16 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sel 16 | 10:00 | [story/14-pulang-mudik](media/story/14-pulang-mudik.jpg) | IG Story, FB Story |
| Rab 17 | 10:00 | [feed/38-terlipat-rapi](media/feed/38-terlipat-rapi.jpg) | IG Feed, Facebook, Threads |
| Kam 18 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Jum 19 | 10:00 | [feed/36-sprei-bekas-tamu](media/feed/36-sprei-bekas-tamu.jpg) | IG Feed, Facebook, Threads |
| Sab 20 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sen 22 | 10:00 | [feed/40-cek-kantong](media/feed/40-cek-kantong.jpg) | IG Feed, Facebook, Threads |
| Sel 23 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Rab 24 | 10:00 | [feed/41-kena-noda](media/feed/41-kena-noda.jpg) | IG Feed, Facebook, Threads |
| Kam 25 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Jum 26 | 10:00 | [feed/42-baju-baru-luntur](media/feed/42-baju-baru-luntur.jpg) | IG Feed, Facebook, Threads |
| Sab 27 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sen 29 | 10:00 | [feed/43-baju-keringat](media/feed/43-baju-keringat.jpg) | IG Feed, Facebook, Threads |
| Sel 30 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Rab 31 | 10:00 | [feed/44-handuk-lembap](media/feed/44-handuk-lembap.jpg) | IG Feed, Facebook, Threads |

### April 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Kam 1 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sab 3 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sel 6 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Kam 8 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sab 10 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sel 13 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Kam 15 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sab 17 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sel 20 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Rab 21 | 07:00 | [hari-besar/21-april-hari-kartini](media/hari-besar/21-april-hari-kartini.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 22 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sab 24 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sel 27 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Kam 29 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |

### Mei 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sab 1 | 07:00 | [hari-besar/01-mei-hari-buruh](media/hari-besar/01-mei-hari-buruh.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 1 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Min 2 | 07:00 | [hari-besar/02-mei-hari-pendidikan](media/hari-besar/02-mei-hari-pendidikan.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 4 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Kam 6 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sab 8 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sel 11 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Kam 13 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sab 15 | 07:00 | [hari-besar/09-zulhijah-arafah](media/hari-besar/09-zulhijah-arafah.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 15 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Min 16 | 07:00 | [hari-besar/10-zulhijah-iduladha](media/hari-besar/10-zulhijah-iduladha.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 18 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Kam 20 | 07:00 | [hari-besar/20-mei-kebangkitan-nasional](media/hari-besar/20-mei-kebangkitan-nasional.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 20 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sab 22 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sel 25 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Kam 27 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sab 29 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |

### Juni 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sel 1 | 07:00 | [hari-besar/01-juni-hari-lahir-pancasila](media/hari-besar/01-juni-hari-lahir-pancasila.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 1 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Kam 3 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sab 5 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Min 6 | 07:00 | [hari-besar/01-muharam-tahun-baru-islam](media/hari-besar/01-muharam-tahun-baru-islam.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 8 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Kam 10 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sab 12 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sel 15 | 07:00 | [hari-besar/10-muharam-asyura](media/hari-besar/10-muharam-asyura.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 15 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Kam 17 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sab 19 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sel 22 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Kam 24 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sab 26 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sel 29 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |

### Juli 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Kam 1 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sab 3 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sel 6 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Kam 8 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sab 10 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sen 12 * | 10:00 | [story/15-masuk-sekolah](media/story/15-masuk-sekolah.jpg) | IG Story, FB Story |
| Sel 13 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Kam 15 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sab 17 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sel 20 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Kam 22 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Jum 23 | 07:00 | [hari-besar/23-juli-hari-anak](media/hari-besar/23-juli-hari-anak.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 24 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sel 27 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Kam 29 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sab 31 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |

### Agustus 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sel 3 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Kam 5 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sab 7 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sel 10 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Kam 12 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sab 14 | 07:00 | [hari-besar/12-rabiulawal-maulid-nabi](media/hari-besar/12-rabiulawal-maulid-nabi.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 14 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sel 17 | 07:00 | [hari-besar/17-agustus-kemerdekaan](media/hari-besar/17-agustus-kemerdekaan.jpg) | IG Story, FB Story, Facebook, Threads |
| Sel 17 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Kam 19 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sab 21 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sel 24 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Kam 26 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sab 28 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sel 31 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |

### September 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Kam 2 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sab 4 | 07:00 | [hari-besar/04-september-hari-pelanggan](media/hari-besar/04-september-hari-pelanggan.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 4 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sel 7 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Kam 9 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sab 11 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sel 14 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Kam 16 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sab 18 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sel 21 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Kam 23 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sab 25 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sel 28 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Kam 30 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |

### Oktober 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Jum 1 | 07:00 | [hari-besar/01-oktober-kesaktian-pancasila](media/hari-besar/01-oktober-kesaktian-pancasila.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 2 | 07:00 | [hari-besar/02-oktober-hari-batik](media/hari-besar/02-oktober-hari-batik.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 2 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sel 5 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Kam 7 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sab 9 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sel 12 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Kam 14 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sab 16 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sel 19 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Kam 21 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Jum 22 | 07:00 | [hari-besar/22-oktober-hari-santri](media/hari-besar/22-oktober-hari-santri.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 23 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sel 26 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Kam 28 | 07:00 | [hari-besar/28-oktober-sumpah-pemuda](media/hari-besar/28-oktober-sumpah-pemuda.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 28 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sab 30 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |

### November 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Sel 2 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Kam 4 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sab 6 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sel 9 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Rab 10 | 07:00 | [hari-besar/10-november-hari-pahlawan](media/hari-besar/10-november-hari-pahlawan.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 11 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Jum 12 | 07:00 | [hari-besar/12-november-hari-ayah](media/hari-besar/12-november-hari-ayah.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 13 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Sel 16 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Kam 18 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sab 20 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Sel 23 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Kam 25 | 07:00 | [hari-besar/25-november-hari-guru](media/hari-besar/25-november-hari-guru.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 25 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sab 27 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Sel 30 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |

### Desember 2027

| Tanggal | Jam | Gambar | Kanal |
|---|---|---|---|
| Kam 2 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sab 4 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Sel 7 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
| Kam 9 | 10:00 | [story/10-t8-tim](media/story/10-t8-tim.jpg) | IG Story, FB Story |
| Sab 11 | 10:00 | [story/11-t9-siap-pakai](media/story/11-t9-siap-pakai.jpg) | IG Story, FB Story |
| Sel 14 | 10:00 | [story/02-poster](media/story/02-poster.jpg) | IG Story, FB Story |
| Kam 16 | 10:00 | [story/03-t1-notes](media/story/03-t1-notes.jpg) | IG Story, FB Story |
| Sab 18 | 10:00 | [story/04-t2-ekspres](media/story/04-t2-ekspres.jpg) | IG Story, FB Story |
| Sel 21 | 10:00 | [story/05-t3-hemat](media/story/05-t3-hemat.jpg) | IG Story, FB Story |
| Rab 22 | 07:00 | [hari-besar/22-desember-hari-ibu](media/hari-besar/22-desember-hari-ibu.jpg) | IG Story, FB Story, Facebook, Threads |
| Kam 23 | 10:00 | [story/06-t4-alasan](media/story/06-t4-alasan.jpg) | IG Story, FB Story |
| Sab 25 | 07:00 | [hari-besar/27-rajab-isra-mikraj](media/hari-besar/27-rajab-isra-mikraj.jpg) | IG Story, FB Story, Facebook, Threads |
| Sab 25 | 10:00 | [story/07-t5-tanpa-repot](media/story/07-t5-tanpa-repot.jpg) | IG Story, FB Story |
| Sel 28 | 10:00 | [story/08-t6-segar-rapi](media/story/08-t6-segar-rapi.jpg) | IG Story, FB Story |
| Kam 30 | 10:00 | [story/09-t7-antar-jemput](media/story/09-t7-antar-jemput.jpg) | IG Story, FB Story |
