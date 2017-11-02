import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.applies_to import SubjectFilter


class SubjectFilterTest(unittest.TestCase):
    def test_subjectFilter(self):
        groups = [
            DefGroup(subjects=["a", "b"], definition="def1"),
            DefGroup(subjects=["b", "c"], definition="def2"),
            DefGroup(subjects=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(subjects=["b", "c"], definition="def2"),
            DefGroup(subjects=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = SubjectFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
