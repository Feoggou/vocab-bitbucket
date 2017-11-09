import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.object import ObjectFilter


class ObjectFilterTest(unittest.TestCase):
    def test_objectFilter(self):
        groups = [
            Definition(objects=["a", "b"], sense="sense1"),
            Definition(objects=["b", "c"], sense="sense2"),
            Definition(objects=["c", "d"], sense="sense3"),
        ]
        filtered_groups = [
            Definition(objects=["b", "c"], sense="sense2"),
            Definition(objects=["c", "d"], sense="sense3"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = ObjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
