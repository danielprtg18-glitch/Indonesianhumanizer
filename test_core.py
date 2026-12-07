import unittest
from indonesian_humanizer import humanize

class HumanizeTests(unittest.TestCase):
    def test_redundancy(self):
        self.assertEqual(humanize("Dalam rangka untuk meningkatkan layanan.")[0], "Untuk meningkatkan layanan.")
    def test_preserve_numbers(self):
        x = "PAD sebesar Rp20.456.874.893,00 (62,74%)."
        self.assertEqual(humanize(x)[0], x)
    def test_preserve_quotes(self):
        x = 'Ia menyatakan "Dalam rangka untuk" secara langsung.'
        self.assertEqual(humanize(x)[0], x)
    def test_idempotent(self):
        x = "Pada saat rapat, dalam rangka untuk memperbaiki layanan."
        a, _ = humanize(x)
        b, _ = humanize(a)
        self.assertEqual(a, b)
    def test_type_error(self):
        with self.assertRaises(TypeError):
            humanize(None)

if __name__ == "__main__":
    unittest.main()
