import unittest

from vocabulary.tag.add_categ_tag import AddCategTag
from vocabulary.tag.categ_catalog import CategCatalog


class AddCategTagTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        adder = AddCategTag("dummy")

        self.assertIsInstance(adder.get_catalog(), CategCatalog)


if __name__ == "__main__":
    unittest.main()
