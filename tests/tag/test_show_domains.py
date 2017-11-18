import unittest

from vocabulary.tag.show_domains import ShowDomains
from vocabulary.tag.domain_catalog import DomainCatalog


class ShowDomainTagsTest(unittest.TestCase):
    def test_createsCorrectCatalog(self):
        show = ShowDomains()

        self.assertIsInstance(show.get_catalog(), DomainCatalog)


if __name__ == "__main__":
    unittest.main()
