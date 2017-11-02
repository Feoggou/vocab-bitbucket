import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.domain import DomainFilter


class DomainFilterTest(unittest.TestCase):
    def test_domainFilter(self):
        groups = [
            DefGroup(domains=["a", "b"], definition="def1"),
            DefGroup(domains=["b", "c"], definition="def2"),
            DefGroup(domains=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(domains=["b", "c"], definition="def2"),
            DefGroup(domains=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = DomainFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
