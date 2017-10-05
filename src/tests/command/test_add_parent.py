import unittest
from unittest.mock import patch

from vocabulary.commands.add_parent import AddParentCommand

from vocabulary.parent_catalog import ParentCatalog
from vocabulary.errors import *


class AddParentCommandTest(unittest.TestCase):
    def setUp(self):
        self.patcher_read = patch.object(ParentCatalog, "_read")
        self.mock_read = self.patcher_read.start()

        self.patcher_update = patch.object(ParentCatalog, "_update")
        self.mock_update = self.patcher_update.start()

    def tearDown(self):
        self.patcher_read.stop()
        self.patcher_update.stop()

    def test_whenCatalogIsEmpty_addNewParent(self):
        cmd = AddParentCommand("new_parent")

        self.mock_read.return_value = []
        with patch.object(ParentCatalog, "_update") as mock_update:
            cmd.execute()

        mock_update.assert_called_once_with(["new_parent"])

    def test_whenCatalogHasItems_addNewParent_preservesAlphabeticOrder(self):
        cmd = AddParentCommand("bee")

        old_items = ["a", "b", "c", "d"]
        expected_new_items = ["a", "b", "bee", "c", "d"]
        self.mock_read.return_value = old_items

        cmd.execute()

        self.mock_update.assert_called_once_with(expected_new_items)

    def test_whenCatalogHasItems_addExistingParent_raisesException(self):
        cmd = AddParentCommand("b")

        old_items = ["a", "b"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            cmd.execute()

        self.mock_update.assert_not_called()

    def test_whenCatalogHasItems_addHierarcyWithExistingParent_raisesException(self):
        cmd = AddParentCommand("hierarch/existing")

        old_items = ["hierarch/a", "existing"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            cmd.execute()

        self.mock_update.assert_not_called()

if __name__ == "__main__":
    unittest.main()
