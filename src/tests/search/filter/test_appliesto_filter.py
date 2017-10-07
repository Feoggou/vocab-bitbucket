import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.applies_to import AppliesToFilter


class AppliesToFilterTest(unittest.TestCase):
    def test_appliesToFilter(self):
        groups = [
            DefGroup(applies_to=["a", "b"], definition="def1"),
            DefGroup(applies_to=["b", "c"], definition="def2"),
            DefGroup(applies_to=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(applies_to=["b", "c"], definition="def2"),
            DefGroup(applies_to=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = AppliesToFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
