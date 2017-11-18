import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.object import ObjectFilter


class ObjectFilterTest(unittest.TestCase):
    def test_objectFilter(self):
        definitions = [
            Definition(objects=["a", "b"], explanations=["sense1"]),
            Definition(objects=["b", "c"], explanations=["sense2"]),
            Definition(objects=["c", "d"], explanations=["sense3"]),
        ]
        filtered_definitions = [
            Definition(objects=["b", "c"], explanations=["sense2"]),
            Definition(objects=["c", "d"], explanations=["sense3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = ObjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
