import unittest
import os

from vocabulary import config
from vocabulary.tag.applies_catalog import AppliesCatalog


class AppliesCatalogTest(unittest.TestCase):
    def test_appliesCatalog_pointsTo_correctFileName(self):
        catalog = AppliesCatalog()

        expected_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".applies")

        self.assertEqual(catalog.file_path, expected_file_name)


if __name__ == '__main__':
    unittest.main()
