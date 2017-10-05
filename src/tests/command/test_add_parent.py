import unittest
from unittest.mock import patch

from vocabulary.commands.add_parent import AddParentCommand

from vocabulary.parent_catalog import ParentCatalog
from vocabulary.errors import *


class AddParentCommandTest(unittest.TestCase):
    def test_whenCatalogIsEmpty_addNewParent(self):
        cmd = AddParentCommand("new_parent")

        with patch.object(ParentCatalog, "_read") as mock_read:
            mock_read.return_value = []
            with patch.object(ParentCatalog, "_update") as mock_update:
                cmd.execute()

        mock_update.assert_called_once_with(["new_parent"])

    def test_whenCatalogHasItems_addNewParent_preservesAlphabeticOrder(self):
        cmd = AddParentCommand("bee")

        old_items = ["a", "b", "c", "d"]
        expected_new_items = ["a", "b", "bee", "c", "d"]

        with patch.object(ParentCatalog, "_read") as mock_read:
            mock_read.return_value = old_items
            with patch.object(ParentCatalog, "_update") as mock_update:
                cmd.execute()

        mock_update.assert_called_once_with(expected_new_items)

    def test_whenCatalogHasItems_addExistingParent_raisesException(self):
        cmd = AddParentCommand("b")

        old_items = ["a", "b"]

        with patch.object(ParentCatalog, "_read") as mock_read:
            mock_read.return_value = old_items
            with patch.object(ParentCatalog, "_update") as mock_update:
                with self.assertRaises(ItemAlreadyExistsError):

                    cmd.execute()

        mock_update.assert_not_called()

    def test_whenCatalogHasItems_addHierarcyWithExistingParent_raisesException(self):
        cmd = AddParentCommand("hierarch/existing")

        old_items = ["hierarch/a", "existing"]

        with patch.object(ParentCatalog, "_read") as mock_read:
            mock_read.return_value = old_items
            with patch.object(ParentCatalog, "_update") as mock_update:
                with self.assertRaises(ItemAlreadyExistsError):

                    cmd.execute()

        mock_update.assert_not_called()

if __name__ == "__main__":
    unittest.main()
