import unittest

from vocabulary.tag.add_domain_tag import AddDomainTag
from vocabulary.tag.domain_catalog import CategCatalog


class AddCategTagTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        adder = AddDomainTag("dummy")

        self.assertIsInstance(adder.get_catalog(), CategCatalog)


if __name__ == "__main__":
    unittest.main()
