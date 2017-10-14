import unittest

from vocabulary.reader.applies import AppliesReader
from vocabulary.tag.applies_catalog import AppliesCatalog


class AppliesReaderTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        reader = AppliesReader(msg="dummy")
        self.assertIsInstance(reader.get_catalog(), AppliesCatalog)


if __name__ == '__main__':
    unittest.main()
