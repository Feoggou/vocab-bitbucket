import unittest

from vocabulary.domain.entries.definition import Definition
from vocabulary.domain.word import Word

from vocabulary.app.search.filter.domain import DomainFilter


class DomainFilterTest(unittest.TestCase):
    def test_domainFilter(self):
        entries = [
            Definition(domains=["a", "b"], explanations=["explanation1"]),
            Definition(domains=["b", "c"], explanations=["explanation2"]),
            Definition(domains=["c", "d"], explanations=["explanation3"]),
        ]
        filtered_entries = [
            Definition(domains=["b", "c"], explanations=["explanation2"]),
            Definition(domains=["c", "d"], explanations=["explanation3"]),
        ]
        word = Word("myword", definitions=entries)
        expected_filtered = Word("myword", definitions=filtered_entries)

        filter = DomainFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
