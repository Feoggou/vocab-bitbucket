import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.style import StyleFilter


class StyleFilterTest(unittest.TestCase):
    def test_styleFilter(self):
        definitions = [
            Definition(styles=["a", "b"], explanations=["sense1"]),
            Definition(styles=["b", "c"], explanations=["sense2"]),
            Definition(styles=["c", "d"], explanations=["sense3"]),
        ]
        filtered_definitions = [
            Definition(styles=["b", "c"], explanations=["sense2"]),
            Definition(styles=["c", "d"], explanations=["sense3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = StyleFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
