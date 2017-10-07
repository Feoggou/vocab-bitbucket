import unittest
from unittest.mock import patch

from vocabulary.search.filter.filter import *

from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.groups.idiom_group import IdiomGroup
from vocabulary.groups.word_info import WordInfo

from vocabulary.search.filter.gram_value import GramValueFilter
from vocabulary.search.filter.categ import CategFilter
from vocabulary.search.filter.applies_to import AppliesToFilter
from vocabulary.search.filter.parent import ParentFilter
from vocabulary.search.filter.usefulness import UsefulnessFilter
from vocabulary.search.filter.frequency import FrequencyFilter
from vocabulary.search.filter.def_group import DefGroupFilter

from vocabulary.search.filter.def_groups_matcher import DefGroupsMatcher


class SearchFilterTest(unittest.TestCase):
    def test_gramValueFilter(self):
        input_word = Word("<name1>", def_groups=["def_groups_in"], idiom_groups=["idiom_groups_in"],
                          derived_forms=DerivedForms(noun="yes"))

        expected_word = Word("<name1>", def_groups=["output_def_group1", "output_def_group2"],
                             idiom_groups=["output_idiom_group1"], derived_forms=DerivedForms(noun="yes"))

        gram_filter = GramValueFilter("<dummy>")

        with patch.object(DefGroupsMatcher, "find_matches") as mock_find_matches:
            mock_find_matches.side_effect = [["output_def_group1", "output_def_group2"], ["output_idiom_group1"]]

            result = gram_filter.do(input_word)

        self.assertEqual(result, expected_word)

    def test_categoriesFilter(self):
        groups = [
            DefGroup(categories=["a", "b"], definition="def1"),
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(categories=["b", "c"], definition="def2"),
            DefGroup(categories=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = CategFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_appliesToFilter(self):
        groups = [
            DefGroup(applies_to=["a", "b"], definition="def1"),
            DefGroup(applies_to=["b", "c"], definition="def2"),
            DefGroup(applies_to=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(applies_to=["b", "c"], definition="def2"),
            DefGroup(applies_to=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = AppliesToFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_parentFilter(self):
        groups = [
            DefGroup(parents=["a", "b"], definition="def1"),
            DefGroup(parents=["b", "c"], definition="def2"),
            DefGroup(parents=["c", "d"], definition="def3"),
        ]
        filtered_groups = [
            DefGroup(parents=["b", "c"], definition="def2"),
            DefGroup(parents=["c", "d"], definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=filtered_groups)

        filter = ParentFilter("c")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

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

    def test_defGroupFilter_whenDefGroupsIsNotNone_returnsWord(self):
        def_groups = [DefGroup(definition="def1")]
        word = Word("<dummy>", def_groups=def_groups)

        filter = DefGroupFilter("4", lambda x: True)
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_defGroupFilter_whenDefGroupsAndIdiomGroups_areNone_returnsWord(self):
        word = Word("<dummy>", def_groups=None)

        filter = DefGroupFilter("4", lambda x: True)
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_defGroupFilter_whenIdiomsGroupsIsNotNone(self):
        idiom_groups = [IdiomGroup(definition="def1"), IdiomGroup(definition="def2")]
        word = Word("<dummy>", idiom_groups=idiom_groups)

        expected_word = Word("<dummy>", idiom_groups=[IdiomGroup(definition="def2")])

        filter = DefGroupFilter("4", lambda x: x.definition == "def2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)

    def test_defGroupFilter_whenDefGroupsAndIdiomGroups_areNotNone(self):
        def_groups = [DefGroup(gram_value="vt"), DefGroup(gram_value="noun")]
        idiom_groups = [IdiomGroup(gram_value="noun"), IdiomGroup(gram_value="vi")]
        word = Word("<dummy>", def_groups=def_groups, idiom_groups=idiom_groups)

        expected_word = Word("<dummy>", def_groups=[DefGroup(gram_value="noun")],
                             idiom_groups=[IdiomGroup(gram_value="noun")])

        filter = DefGroupFilter("4", lambda x: x.gram_value == "noun")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)


if __name__ == "__main__":
    unittest.main()
