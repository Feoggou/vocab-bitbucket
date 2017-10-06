import unittest
from unittest.mock import patch

from vocabulary.show_parent import ShowParent

from vocabulary.parent_catalog import ParentCatalog
from vocabulary.tags_result import TagsResult


class ShowParentTagTest(unittest.TestCase):
    def test_show_one_item(self):
        show = ShowParent()

        expected_result = ["one_item"]

        with patch.object(ParentCatalog, "read") as mock_read:
            mock_read.return_value = expected_result

            result = show.do()

        self.assertIsInstance(result, TagsResult)
        self.assertListEqual(result.all(), expected_result)


if __name__ == '__main__':
    unittest.main()
