import unittest

from vocabulary.reader.applies import SubjectReader
from vocabulary.tag.applies_catalog import AppliesCatalog


class AppliesReaderTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        reader = SubjectReader(msg="dummy")
        self.assertIsInstance(reader.get_catalog(), AppliesCatalog)


if __name__ == '__main__':
    unittest.main()
