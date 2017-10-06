import unittest
from unittest.mock import patch

from vocabulary.commands.add_categ import AddCategCommand

from vocabulary.tag.categ_catalog import CategCatalog
from vocabulary.errors import *


class AddCategCommandTest(unittest.TestCase):
    def setUp(self):
        self.patcher_read = patch.object(CategCatalog, "read")
        self.mock_read = self.patcher_read.start()

        self.patcher_update = patch.object(CategCatalog, "update")
        self.mock_update = self.patcher_update.start()

    def tearDown(self):
        self.patcher_read.stop()
        self.patcher_update.stop()

    def test_whenCatalogIsEmpty_addNewCateg(self):
        cmd = AddCategCommand("new_categ")

        self.mock_read.return_value = []
        cmd.execute()

        self.mock_update.assert_called_once_with(["new_categ"])

    def test_whenCatalogHasItems_addNewCateg_preservesAlphabeticOrder(self):
        cmd = AddCategCommand("bee")

        old_items = ["a", "b", "c", "d"]
        expected_new_items = ["a", "b", "bee", "c", "d"]
        self.mock_read.return_value = old_items

        cmd.execute()

        self.mock_update.assert_called_once_with(expected_new_items)

    def test_whenCatalogHasItems_addExistingCateg_raisesException(self):
        cmd = AddCategCommand("b")

        old_items = ["a", "b"]
        self.mock_read.return_value = old_items

        with self.assertRaises(ItemAlreadyExistsError):
            cmd.execute()

        self.mock_update.assert_not_called()


if __name__ == "__main__":
    unittest.main()
