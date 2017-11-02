import unittest

from vocabulary.reader.subject import SubjectReader
from vocabulary.tag.subject_catalog import AppliesCatalog


class AppliesReaderTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        reader = SubjectReader(msg="dummy")
        self.assertIsInstance(reader.get_catalog(), AppliesCatalog)


if __name__ == '__main__':
    unittest.main()
