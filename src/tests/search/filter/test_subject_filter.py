import unittest

from vocabulary.groups.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.subject import SubjectFilter


class SubjectFilterTest(unittest.TestCase):
    def test_subjectFilter(self):
        groups = [
            Definition(subjects=["a", "b"], sense="def1"),
            Definition(subjects=["b", "c"], sense="def2"),
            Definition(subjects=["c", "d"], sense="def3"),
        ]
        filtered_groups = [
            Definition(subjects=["b", "c"], sense="def2"),
            Definition(subjects=["c", "d"], sense="def3"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = SubjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
