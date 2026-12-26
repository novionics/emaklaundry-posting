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
            return {"status_code": "FINISHED", "status": "FINISHED"}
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
        return post.jalankan(self.akar, waktu(sekarang), {"ig": (api, "123")}, "https://contoh/repo")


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


class TesThreads(Dasar):
    def setUp(self):
        super().setUp()
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,threads,media/a.jpg\n"
                    "2026-12-28,10:00,feed,media/a.jpg\n")

    def test_terbit_lewat_api_threads(self):
        ig, th = ApiPalsu(), ApiPalsu()
        apis = {"ig": (ig, "123"), "threads": (th, "777")}
        self.assertEqual(post.jalankan(self.akar, waktu("2026-12-28 10:05"), apis, "https://r", jeda=0), 0)
        self.assertEqual(th.panggilan[0], ("POST", "777/threads", {
            "media_type": "IMAGE", "image_url": "https://r/media/a.jpg", "text": "Halo\n#tag"}))
        self.assertEqual(th.panggilan[-1], ("POST", "777/threads_publish", {"creation_id": "99"}))
        self.assertIn("123/media_publish", [p[1] for p in ig.panggilan])

    def test_threads_belum_disiapkan_tidak_menghambat_instagram(self):
        ig = ApiPalsu()
        self.assertEqual(self.jalan("2026-12-28 10:05", ig), 1)
        self.assertIn("123/media_publish", [p[1] for p in ig.panggilan])
        th = ApiPalsu()
        apis = {"ig": (ig, "123"), "threads": (th, "777")}
        post.jalankan(self.akar, waktu("2026-12-28 10:35"), apis, "https://r", jeda=0)
        self.assertIn("777/threads_publish", [p[1] for p in th.panggilan])


class TesFacebook(Dasar):
    def test_foto_halaman_dengan_caption(self):
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,facebook,media/a.jpg\n")
        fb = ApiPalsu()
        hasil = post.jalankan(self.akar, waktu("2026-12-28 10:05"), {"fb": (fb, "555")}, "https://r", jeda=0)
        self.assertEqual(hasil, 0)
        self.assertEqual(fb.panggilan, [("POST", "555/photos", {
            "url": "https://r/media/a.jpg", "caption": "Halo\n#tag"})])

    def test_story_halaman_dua_langkah(self):
        (self.akar / "media/a.txt").unlink()  # Stories carry no caption
        self.jadwal("tanggal,jam,jenis,gambar\n2026-12-28,10:00,fbstory,media/a.jpg\n")

        class Api(ApiPalsu):
            def __call__(self, metode, path, data):
                jawaban = super().__call__(metode, path, data)
                return {"success": True, "post_id": "77"} if path.endswith("/photo_stories") else jawaban

        fb = Api()
        hasil = post.jalankan(self.akar, waktu("2026-12-28 10:05"), {"fb": (fb, "555")}, "https://r", jeda=0)
        self.assertEqual(hasil, 0)
        self.assertEqual(fb.panggilan, [
            ("POST", "555/photos", {"url": "https://r/media/a.jpg", "published": "false"}),
            ("POST", "555/photo_stories", {"photo_id": "99"})])
        self.assertIn('"keterangan": "77"', (self.akar / "terkirim.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
