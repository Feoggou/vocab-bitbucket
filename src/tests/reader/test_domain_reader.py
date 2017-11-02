import unittest

from vocabulary.reader.domain import DomainReader
from vocabulary.tag.domain_catalog import CategCatalog


class CategoryReaderTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        reader = DomainReader(msg="dummy")
        self.assertIsInstance(reader.get_catalog(), CategCatalog)


if __name__ == '__main__':
    unittest.main()
