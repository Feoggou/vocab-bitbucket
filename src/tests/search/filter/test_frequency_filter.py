import unittest

from vocabulary.search.filter.filter import *

from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.word_info import WordInfo

from vocabulary.search.filter.frequency import FrequencyFilter


class FrequencyFilterTest(unittest.TestCase):
    def test_frequencyFilter_seekUknown_haveUnknown(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="-1"))

        filter = FrequencyFilter("-1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_frequencyFilter_seekUknown_haveUseless(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="0"))
        expected_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="0"))

        filter = FrequencyFilter("-1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)

    def test_frequencyFilter_seekUknown_haveGreaterThanZero(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="3"))
        expected_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="3"))

        filter = FrequencyFilter("-1")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)

    def test_frequencyFilter_seekUseless_haveUnknown(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="-1"))
        expected_filtered_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="-1"))

        filter = FrequencyFilter("0")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered_word)

    def test_frequencyFilter_seekUseless_haveUseless(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="0"))

        filter = FrequencyFilter("0")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_frequencyFilter_seekUseless_haveGreaterThanZero(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="3"))
        expected_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="3"))

        filter = FrequencyFilter("0")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)

    def test_frequencyFilter_seekUseful_haveUnknown(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="-1"))
        expected_filtered_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="-1"))

        filter = FrequencyFilter("2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered_word)

    def test_frequencyFilter_seekUsefull_haveSmaller(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="1"))
        expected_filtered_word = Word("<dummy>", def_groups=[], word_info=WordInfo(frequency="1"))

        filter = FrequencyFilter("2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered_word)

    def test_frequencyFilter_seekUsefull_haveEqual(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="2"))

        filter = FrequencyFilter("2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_frequencyFilter_seekUsefull_haveGreater(self):
        def_groups = [DefGroup(definition="def1"), DefGroup(definition="def2")]

        word = Word("<dummy>", def_groups=def_groups, word_info=WordInfo(frequency="4"))

        filter = FrequencyFilter("2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)


if __name__ == "__main__":
    unittest.main()
