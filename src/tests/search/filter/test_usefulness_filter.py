import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.usefulness import UsefulnessFilter


class UsefulnessFilterTest(unittest.TestCase):
    def test_usefulnessFilter_seekUknown(self):
        groups = [
            DefGroup(usefulness="-1", definition="def1"),
            DefGroup(usefulness="0", definition="def2"),
            DefGroup(usefulness="1", definition="def3"),
        ]
        filtered_groups = [
            DefGroup(usefulness="-1", definition="def1"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = UsefulnessFilter("-1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_usefulnessFilter_seekUseless(self):
        groups = [
            DefGroup(usefulness="-1", definition="def1"),
            DefGroup(usefulness="0", definition="def2"),
            DefGroup(usefulness="1", definition="def3"),
        ]
        filtered_groups = [
            DefGroup(usefulness="0", definition="def2"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = UsefulnessFilter("0")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_usefulnessFilter_seekUseful(self):
        groups = [
            DefGroup(usefulness="-1", definition="def1"),
            DefGroup(usefulness="2", definition="def2"),
            DefGroup(usefulness="1", definition="def3"),
        ]
        filtered_groups = [
            DefGroup(usefulness="2", definition="def2"),
            DefGroup(usefulness="1", definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = UsefulnessFilter("1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
