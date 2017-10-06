import unittest
from unittest.mock import patch

from vocabulary.show_categ import ShowCateg

from vocabulary.categ_catalog import CategCatalog
from vocabulary.tags_result import TagsResult


class ShowCategTagTest(unittest.TestCase):
    def test_show_one_item(self):
        show = ShowCateg()

        expected_result = ["one_item"]

        with patch.object(CategCatalog, "read") as mock_read:
            mock_read.return_value = expected_result

            result = show.do()

        self.assertIsInstance(result, TagsResult)
        self.assertListEqual(result.all(), expected_result)


if __name__ == '__main__':
    unittest.main()
