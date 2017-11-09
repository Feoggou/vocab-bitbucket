import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.domain import DomainFilter


class DomainFilterTest(unittest.TestCase):
    def test_domainFilter(self):
        groups = [
            Definition(domains=["a", "b"], sense="sense1"),
            Definition(domains=["b", "c"], sense="sense2"),
            Definition(domains=["c", "d"], sense="sense3"),
        ]
        filtered_groups = [
            Definition(domains=["b", "c"], sense="sense2"),
            Definition(domains=["c", "d"], sense="sense3"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = DomainFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
