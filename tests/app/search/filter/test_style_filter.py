import unittest

from vocabulary.domain.entries.definition import Definition
from vocabulary.domain.word import Word

from vocabulary.app.search.filter.style import StyleFilter


class StyleFilterTest(unittest.TestCase):
    def test_styleFilter(self):
        definitions = [
            Definition(styles=["a", "b"], explanations=["explanation1"]),
            Definition(styles=["b", "c"], explanations=["explanation2"]),
            Definition(styles=["c", "d"], explanations=["explanation3"]),
        ]
        filtered_definitions = [
            Definition(styles=["b", "c"], explanations=["explanation2"]),
            Definition(styles=["c", "d"], explanations=["explanation3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = StyleFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
