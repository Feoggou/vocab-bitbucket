import unittest

from vocabulary.search_filter import *
from vocabulary.groups.derived_forms import DerivedForms


class GramSearchFilterTest(unittest.TestCase):
    def setUp(self):
        self.def_group_adj = DefGroup(gram_value="adj", definition="def1")
        self.def_group_adv = DefGroup(gram_value="adv", definition="def2")
        self.def_group_noun = DefGroup(gram_value="noun", definition="def3")
        self.def_group_verb = DefGroup(gram_value="vb", definition="def4")
        self.def_group_vt = DefGroup(gram_value="vt", definition="def5")
        self.def_group_vi = DefGroup(gram_value="vi", definition="def6")

        def_groups = [
            self.def_group_adj,
            self.def_group_adv,
            self.def_group_noun,
            self.def_group_verb,
            self.def_group_vt,
            self.def_group_vi
        ]

        self.input_word = Word("wordname", def_groups=def_groups)

    def test_filter_noun(self):
        expected_word = Word("wordname", def_groups=[self.def_group_noun])
        search_filter = GramValueFilter("noun")

        word = search_filter.do(self.input_word)

        self.assertEqual(word, expected_word)

    def test_filter_verb(self):
        expected_word = Word("wordname", def_groups=[self.def_group_verb, self.def_group_vt, self.def_group_vi])
        search_filter = GramValueFilter("vb")

        word = search_filter.do(self.input_word)

        self.assertEqual(word, expected_word)

    def test_filter_vt(self):
        expected_word = Word("wordname", def_groups=[self.def_group_verb, self.def_group_vt])
        search_filter = GramValueFilter("vt")

        word = search_filter.do(self.input_word)

        self.assertEqual(word, expected_word)

    def test_filter_vi(self):
        expected_word = Word("wordname", def_groups=[self.def_group_verb, self.def_group_vi])
        search_filter = GramValueFilter("vi")

        word = search_filter.do(self.input_word)

        self.assertEqual(word, expected_word)


class DerivedFormsSearchFilterTest(unittest.TestCase):
    def test_filter_noun_noMatchingGramValue(self):
        def_groups = [
            DefGroup(gram_value="adj", definition="def1"),
            DefGroup(gram_value="adv", definition="def2")
            ]

        search_filter = GramValueFilter("noun")

        input_word = Word("wordname", def_groups=def_groups, derived_forms=DerivedForms(noun="yes"))
        expected_word = Word("wordname", def_groups=def_groups, derived_forms=DerivedForms(noun="yes"))

        word = search_filter.do(input_word)

        self.assertEqual(word, expected_word, msg="actual=\n'{}'\n\nexpected=\n'{}'\n".format(
            str(word), str(expected_word)))

    def test_filter_noun_withMatchingGramValue(self):
        def_groups = [
            DefGroup(gram_value="adj", definition="def1"),
            DefGroup(gram_value="adv", definition="def2"),
            DefGroup(gram_value="noun", definition="def3")
            ]

        search_filter = GramValueFilter("noun")

        input_word = Word("wordname", def_groups=def_groups, derived_forms=DerivedForms(noun="yes"))
        expected_word = Word("wordname",
                             def_groups=[DefGroup(gram_value="noun", definition="def3")],
                             derived_forms=DerivedForms(noun="yes"))

        word = search_filter.do(input_word)

        self.assertEqual(word, expected_word, msg="actual=\n'{}'\n\nexpected=\n'{}'\n".format(
            str(word), str(expected_word)))

    def test_whenFindsNoMatch_defGroupBecomesEmpty_whenDerivedFormsIsNone(self):
        groups = [
            DefGroup(gram_value="noun", definition="def1"),
            DefGroup(gram_value="adj", definition="def2"),
            DefGroup(gram_value="vt", definition="def3"),
        ]
        word = Word("myword", def_groups=groups)
        expected_filtered = Word("myword", def_groups=[])

        filter = GramValueFilter("adv")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    def test_whenFindsNoMatch_defGroupBecomesEmpty_whenDerivedFormsHasItems(self):
        groups = [
            DefGroup(gram_value="noun", definition="def1"),
            DefGroup(gram_value="adj", definition="def2"),
            DefGroup(gram_value="vt", definition="def3"),
        ]
        word = Word("myword", def_groups=groups, derived_forms=DerivedForms(noun="yes"))
        expected_filtered = Word("myword", def_groups=[], derived_forms=DerivedForms(noun="yes"))

        filter = GramValueFilter("adv")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_filtered)

    # TODO: 1. Refactor; 2. Are Idioms tested also?

if __name__ == "__main__":
    unittest.main()
