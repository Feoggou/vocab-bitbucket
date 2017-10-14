import unittest

from vocabulary.reader.category import CategoryReader
from vocabulary.tag.categ_catalog import CategCatalog


class CategoryReaderTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        reader = CategoryReader(msg="dummy")
        self.assertIsInstance(reader.get_catalog(), CategCatalog)


if __name__ == '__main__':
    unittest.main()
