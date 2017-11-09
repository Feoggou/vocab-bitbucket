import unittest

from vocabulary.groups.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.object import ObjectFilter


class ObjectFilterTest(unittest.TestCase):
    def test_objectFilter(self):
        groups = [
            Definition(objects=["a", "b"], sense="def1"),
            Definition(objects=["b", "c"], sense="def2"),
            Definition(objects=["c", "d"], sense="def3"),
        ]
        filtered_groups = [
            Definition(objects=["b", "c"], sense="def2"),
            Definition(objects=["c", "d"], sense="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = ObjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
