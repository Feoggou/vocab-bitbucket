import unittest
import os

from vocabulary import config
from vocabulary.tag.parent_catalog import ParentCatalog


class ParentCatalogTest(unittest.TestCase):
    def test_parentCatalog_pointsTo_correctFileName(self):
        catalog = ParentCatalog()

        expected_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".parent")

        self.assertEqual(catalog.file_path, expected_file_name)


if __name__ == '__main__':
    unittest.main()
