import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.domain import DomainFilter


class DomainFilterTest(unittest.TestCase):
    def test_domainFilter(self):
        entries = [
            Definition(domains=["a", "b"], explanations=["sense1"]),
            Definition(domains=["b", "c"], explanations=["sense2"]),
            Definition(domains=["c", "d"], explanations=["sense3"]),
        ]
        filtered_entries = [
            Definition(domains=["b", "c"], explanations=["sense2"]),
            Definition(domains=["c", "d"], explanations=["sense3"]),
        ]
        word = Word("myword", definitions=entries)
        expected_filtered = Word("myword", definitions=filtered_entries)

        filter = DomainFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
