import unittest
import os

from vocabulary import config
from vocabulary.tag.subject_catalog import SubjectCatalog


class AppliesCatalogTest(unittest.TestCase):
    def test_appliesCatalog_pointsTo_correctFileName(self):
        catalog = SubjectCatalog()

        expected_file_name = os.path.join(config.OUTPUT_JSON_DIR, ".subject")

        self.assertEqual(catalog.file_path, expected_file_name)


if __name__ == '__main__':
    unittest.main()
