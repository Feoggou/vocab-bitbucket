import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.style import StyleFilter


class StyleFilterTest(unittest.TestCase):
    def test_styleFilter(self):
        groups = [
            DefGroup(styles=["a", "b"], definition="def1"),
            DefGroup(styles=["b", "c"], definition="def2"),
            DefGroup(styles=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(styles=["b", "c"], definition="def2"),
            DefGroup(styles=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = StyleFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
