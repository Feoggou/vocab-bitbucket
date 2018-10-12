import unittest

from vocabulary.domain.entries.definition import Definition
from vocabulary.domain.word import Word

from vocabulary.app.search.filter.object import ObjectFilter


class ObjectFilterTest(unittest.TestCase):
    def test_objectFilter(self):
        definitions = [
            Definition(objects=["a", "b"], explanations=["explanation1"]),
            Definition(objects=["b", "c"], explanations=["explanation2"]),
            Definition(objects=["c", "d"], explanations=["explanation3"]),
        ]
        filtered_definitions = [
            Definition(objects=["b", "c"], explanations=["explanation2"]),
            Definition(objects=["c", "d"], explanations=["explanation3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = ObjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
