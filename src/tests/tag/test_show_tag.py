import unittest
from unittest.mock import patch

from vocabulary.tag.show_tag import ShowTag

from vocabulary.tag.catalog import Catalog
from vocabulary.tag.tags_result import TagsResult


class ShowTagTest(unittest.TestCase):
    def test_show_one_item(self):
        show = ShowTag()

        expected_result = ["one_item"]

        with patch.object(Catalog, "read") as mock_read:
            mock_read.return_value = expected_result
            with patch.object(ShowTag, "_create_catalog") as mock_create:
                mock_create.return_value = Catalog("<dummy_path>")

                result = show.do()

        self.assertIsInstance(result, TagsResult)
        self.assertListEqual(result.all(), expected_result)


if __name__ == '__main__':
    unittest.main()
