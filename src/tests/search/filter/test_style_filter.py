import unittest

from vocabulary.groups.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.style import StyleFilter


class StyleFilterTest(unittest.TestCase):
    def test_styleFilter(self):
        groups = [
            Definition(styles=["a", "b"], sense="def1"),
            Definition(styles=["b", "c"], sense="def2"),
            Definition(styles=["c", "d"], sense="def3"),
        ]
        filtered_groups = [
            Definition(styles=["b", "c"], sense="def2"),
            Definition(styles=["c", "d"], sense="def3"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = StyleFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
