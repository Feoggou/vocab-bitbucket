import unittest
from unittest.mock import patch

from vocabulary.tag.add_parent_tag import AddParentTag

from vocabulary.tag.parent_catalog import ParentCatalog
from vocabulary.errors import *


class AddParentTagTest(unittest.TestCase):
    def setUp(self):
        self.patcher_read = patch.object(ParentCatalog, "read")
        self.mock_read = self.patcher_read.start()

        self.patcher_update = patch.object(ParentCatalog, "update")
        self.mock_update = self.patcher_update.start()

    def tearDown(self):
        self.patcher_read.stop()
        self.patcher_update.stop()

    def test_whenCatalogIsEmpty_addNewParent(self):
        adder = AddParentTag("new_parent")

        self.mock_read.return_value = []
        adder.do()

        self.mock_update.assert_called_once_with(["new_parent"])

    def test_whenCatalogHasItems_addNewParent_preservesAlphabeticOrder(self):
        adder = AddParentTag("bee")

        old_items = ["a", "b", "c", "d"]
        expected_new_items = ["a", "b", "bee", "c", "d"]
        self.mock_read.return_value = old_items

        adder.do()

        self.mock_update.assert_called_once_with(expected_new_items)

    def test_whenCatalogHasItems_addExistingParent_raisesException(self):
        adder = AddParentTag("b")

        old_items = ["a", "b"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            adder.do()

        self.mock_update.assert_not_called()

    def test_whenCatalogHasItems_addHierarcyWithExistingParent_raisesException(self):
        adder = AddParentTag("hierarch/existing")

        old_items = ["hierarch/a", "existing"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            adder.do()

        self.mock_update.assert_not_called()


if __name__ == "__main__":
    unittest.main()
