import unittest

from vocabulary.domain.entries.definition import Definition
from vocabulary.domain.word import Word

from vocabulary.app.search.filter.subject import SubjectFilter


class SubjectFilterTest(unittest.TestCase):
    def test_subjectFilter(self):
        definitions = [
            Definition(subjects=["a", "b"], explanations=["explanation1"]),
            Definition(subjects=["b", "c"], explanations=["explanation2"]),
            Definition(subjects=["c", "d"], explanations=["explanation3"]),
        ]
        filtered_definitions = [
            Definition(subjects=["b", "c"], explanations=["explanation2"]),
            Definition(subjects=["c", "d"], explanations=["explanation3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = SubjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
