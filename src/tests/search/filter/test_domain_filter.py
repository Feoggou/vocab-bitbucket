import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.domain import CategFilter


class CategFilterTest(unittest.TestCase):
    def test_categoriesFilter(self):
        groups = [
            DefGroup(categories=["a", "b"], definition="def1"),
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = CategFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
