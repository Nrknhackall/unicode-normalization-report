import unittest

from unicode_normalization_report import codepoints, compare


class UnicodeNormalizationTests(unittest.TestCase):
    def test_nfc_composes_canonical_sequence(self):
        changed, normalized = compare("Cafe\u0301\n", "NFC")
        self.assertEqual(normalized, "Caf\u00e9\n")
        self.assertEqual(changed[0][0], 1)

    def test_nfkc_expands_compatibility_ligature(self):
        changed, normalized = compare("\ufb01le", "NFKC")
        self.assertEqual(normalized, "file")
        self.assertEqual(len(changed), 1)

    def test_nfc_unchanged_ascii(self):
        self.assertEqual(compare("plain\n", "NFC"), ([], "plain\n"))

    def test_nfd_decomposes_precomposed_character(self):
        _, normalized = compare("\u00e9", "NFD")
        self.assertEqual(normalized, "e\u0301")

    def test_codepoint_report(self):
        self.assertEqual(codepoints("A"), "U+0041")


if __name__ == "__main__":
    unittest.main()
