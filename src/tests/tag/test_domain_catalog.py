import unittest
import os

from vocabulary import config
from vocabulary.tag.domain_catalog import CategCatalog


class CategCatalogTest(unittest.TestCase):
    def test_parentCatalog_pointsTo_correctFileName(self):
        catalog = CategCatalog()

        expected_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".categ")

        self.assertEqual(catalog.file_path, expected_file_name)


if __name__ == '__main__':
    unittest.main()
