import unittest

from vocabulary.entries.definition import Definition
from vocabulary.word.word import Word

from vocabulary.search.filter.usefulness import UsefulnessFilter


class UsefulnessFilterTest(unittest.TestCase):
    def test_usefulnessFilter_seekUknown(self):
        groups = [
            Definition(usefulness="-1", sense="sense1"),
            Definition(usefulness="0", sense="sense2"),
            Definition(usefulness="1", sense="sense3"),
        ]
        filtered_groups = [
            Definition(usefulness="-1", sense="sense1"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = UsefulnessFilter("-1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_usefulnessFilter_seekUseless(self):
        groups = [
            Definition(usefulness="-1", sense="sense1"),
            Definition(usefulness="0", sense="sense2"),
            Definition(usefulness="1", sense="sense3"),
        ]
        filtered_groups = [
            Definition(usefulness="0", sense="sense2"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = UsefulnessFilter("0")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_usefulnessFilter_seekUseful(self):
        groups = [
            Definition(usefulness="-1", sense="sense1"),
            Definition(usefulness="2", sense="sense2"),
            Definition(usefulness="1", sense="sense3"),
        ]
        filtered_groups = [
            Definition(usefulness="2", sense="sense2"),
            Definition(usefulness="1", sense="sense3"),
        ]
        word = Word("myword", definitions=groups)
        expected_filtered = Word("myword", definitions=filtered_groups)

        filter = UsefulnessFilter("1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)


if __name__ == "__main__":
    unittest.main()
