import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.subject import SubjectFilter


class SubjectFilterTest(unittest.TestCase):
    def test_subjectFilter(self):
        definitions = [
            Definition(subjects=["a", "b"], explanations=["sense1"]),
            Definition(subjects=["b", "c"], explanations=["sense2"]),
            Definition(subjects=["c", "d"], explanations=["sense3"]),
        ]
        filtered_definitions = [
            Definition(subjects=["b", "c"], explanations=["sense2"]),
            Definition(subjects=["c", "d"], explanations=["sense3"]),
        ]
        word = Word("myword", definitions=definitions)
        expected_filtered = Word("myword", definitions=filtered_definitions)

        filter = SubjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
