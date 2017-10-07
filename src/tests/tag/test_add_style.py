import unittest
from unittest.mock import patch

from vocabulary.tag.add_style_tag import AddStyleTag

from vocabulary.tag.style_catalog import StyleCatalog
from vocabulary.errors import *


class AddStyleTagTest(unittest.TestCase):
    def setUp(self):
        self.patcher_read = patch.object(StyleCatalog, "read")
        self.mock_read = self.patcher_read.start()

        self.patcher_update = patch.object(StyleCatalog, "update")
        self.mock_update = self.patcher_update.start()
        pass

    def tearDown(self):
        self.patcher_read.stop()
        self.patcher_update.stop()

    def test_createsCorrectCatalog(self):
        adder = AddStyleTag("new_style")
        catalog = adder._create_catalog()

        self.assertIsInstance(catalog, StyleCatalog)

    def test_whenCatalogIsEmpty_addNewCateg(self):
        adder = AddStyleTag("new_style")

        self.mock_read.return_value = []
        adder.do()

        self.mock_update.assert_called_once_with(["new_style"])

    def test_whenCatalogHasItems_addNewStyle_preservesAlphabeticOrder(self):
        adder = AddStyleTag("bee")

        old_items = ["a", "b", "c", "d"]
        expected_new_items = ["a", "b", "bee", "c", "d"]
        self.mock_read.return_value = old_items

        adder.do()

        self.mock_update.assert_called_once_with(expected_new_items)

    def test_whenCatalogHasItems_addExistingStyle_raisesException(self):
        adder = AddStyleTag("b")

        old_items = ["a", "b"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            adder.do()

        self.mock_update.assert_not_called()


if __name__ == "__main__":
    unittest.main()
