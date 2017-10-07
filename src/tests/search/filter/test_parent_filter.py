import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.parent import ParentFilter


class ParentFilterTest(unittest.TestCase):
    def test_parentFilter(self):
        groups = [
            DefGroup(parents=["a", "b"], definition="def1"),
            DefGroup(parents=["b", "c"], definition="def2"),
            DefGroup(parents=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(parents=["b", "c"], definition="def2"),
            DefGroup(parents=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = ParentFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
