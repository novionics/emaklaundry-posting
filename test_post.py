import tempfile
import unittest
from datetime import datetime
from pathlib import Path

import post


def waktu(teks):
    return datetime.strptime(teks, "%Y-%m-%d %H:%M").replace(tzinfo=post.WIB)


class ApiPalsu:
    def __init__(self, gagal_di=None):
        self.gagal_di = gagal_di
        self.panggilan = []

    def __call__(self, metode, path, data):
        self.panggilan.append((metode, path, data))
        if self.gagal_di and path.endswith(self.gagal_di):
            raise RuntimeError("gagal buatan")
        if metode == "GET":
            return {"status_code": "FINISHED"}
        return {"id": "99"}


class Dasar(unittest.TestCase):
    def setUp(self):
        sementara = tempfile.TemporaryDirectory()
        self.addCleanup(sementara.cleanup)
        self.akar = Path(sementara.name)
        (self.akar / "media").mkdir()
        (self.akar / "media/a.jpg").write_bytes(b"x")
        (self.akar / "media/a.txt").write_text("Halo\n#tag", encoding="utf-8")

    def jadwal(self, isi):
        (self.akar / "jadwal.csv").write_text(isi, encoding="utf-8-sig")

    def jalan(self, sekarang, api):
        return post.jalankan(self.akar, waktu(sekarang), api, "123", "https://contoh/repo")


class TesBaca(Dasar):
    def test_format_excel_indonesia(self):
        self.jadwal("tanggal;jam;jenis;gambar;catatan\n28/12/2026;10.00;Feed;media/a.jpg;\n")
        baris = post.baca_jadwal(self.akar)[0]
        self.assertEqual(baris["waktu"], waktu("2026-12-28 10:00"))
        self.assertEqual(baris["jenis"], "feed")

    def test_jenis_salah_ditolak(self):
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,reel,media/a.jpg\n")
        with self.assertRaises(ValueError):
            post.baca_jadwal(self.akar)

    def test_gambar_hilang_ditolak(self):
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,feed,media/b.jpg\n")
        with self.assertRaises(ValueError):
            post.baca_jadwal(self.akar)


class TesJalan(Dasar):
    def setUp(self):
        super().setUp()
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,feed,media/a.jpg\n")

    def test_belum_waktunya(self):
        api = ApiPalsu()
        self.assertEqual(self.jalan("2026-12-28 09:59", api), 0)
        self.assertEqual(api.panggilan, [])

    def test_terbit_sekali_saja(self):
        api = ApiPalsu()
        self.assertEqual(self.jalan("2026-12-28 10:05", api), 0)
        self.assertEqual(self.jalan("2026-12-28 10:35", api), 0)
        terbit = [p for p in api.panggilan if p[1] == "123/media_publish"]
        self.assertEqual(len(terbit), 1)
        self.assertEqual(api.panggilan[0][2], {
            "image_url": "https://contoh/repo/media/a.jpg", "caption": "Halo\n#tag"})

    def test_story_tanpa_caption(self):
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,story,media/a.jpg\n")
        api = ApiPalsu()
        self.jalan("2026-12-28 10:05", api)
        self.assertEqual(api.panggilan[0][2], {
            "image_url": "https://contoh/repo/media/a.jpg", "media_type": "STORIES"})

    def test_terlalu_telat_tidak_diposting(self):
        api = ApiPalsu()
        self.assertEqual(self.jalan("2026-12-29 10:00", api), 1)
        self.assertEqual(api.panggilan, [])
        self.assertEqual(self.jalan("2026-12-29 10:30", api), 0)

    def test_gagal_sebelum_terbit_diulang(self):
        self.assertEqual(self.jalan("2026-12-28 10:05", ApiPalsu(gagal_di="/media")), 1)
        api = ApiPalsu()
        self.assertEqual(self.jalan("2026-12-28 10:35", api), 0)
        self.assertIn("123/media_publish", [p[1] for p in api.panggilan])

    def test_gagal_saat_terbit_tidak_diulang(self):
        self.assertEqual(self.jalan("2026-12-28 10:05", ApiPalsu(gagal_di="/media_publish")), 1)
        api = ApiPalsu()
        self.jalan("2026-12-28 10:35", api)
        self.assertEqual(api.panggilan, [])


if __name__ == "__main__":
    unittest.main()
