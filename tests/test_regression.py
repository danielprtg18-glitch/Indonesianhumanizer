import unittest
from indonesian_humanizer import humanize

RULES = [
    ("Dalam rangka untuk", "Untuk"),
    ("Pada saat", "Saat"),
    ("Adalah merupakan", "Merupakan"),
    ("Agar supaya", "Agar"),
    ("Hal ini disebabkan karena", "Hal ini terjadi karena"),
    ("Melakukan upaya untuk", "Berupaya untuk"),
    ("Dapat memungkinkan", "Memungkinkan"),
    ("Adapun mengenai", "Mengenai"),
]
CONTEXTS = [
    " layanan publik. PAD Rp1.234.567,00 (62,74%).",
    " kegiatan. Pada 31 Oktober 2026.",
    " proses. Pasal 1238 KUHPerdata.",
    " program. Sebanyak 20 paket.",
    " evaluasi. Risiko belum terbukti.",
    " pekerjaan. Nilai 100%.",
    " kebijakan. Tahun 2025–2026.",
    " laporan. Rp92,82 miliar.",
    " penelitian. Sampel 23 responden.",
    " rapat. Nomor 12/2026.",
    " dokumen. Tidak ada denda.",
    " rencana. Jika syarat terpenuhi.",
    " pelayanan. 15,16% dari anggaran.",
    " pembayaran. Penyedia belum menerima kas.",
    ' pengawasan. Kutipan "Dalam rangka untuk" tetap.',
]

def make_test(before, after, suffix):
    def test(self):
        source = before + suffix
        expected = after + suffix
        actual, edits = humanize(source)
        self.assertEqual(actual, expected)
        self.assertEqual(len(edits), 1)
        self.assertEqual(humanize(actual), (actual, []))
    return test

class RegressionTests(unittest.TestCase):
    pass

for i, (before, after) in enumerate(RULES):
    for j, suffix in enumerate(CONTEXTS):
        setattr(RegressionTests, f"test_rule_{i:02d}_context_{j:02d}", make_test(before, after, suffix))
