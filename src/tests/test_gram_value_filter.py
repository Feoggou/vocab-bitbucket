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
    @staticmethod
    def build_word(gram_values: list, derived_form: str=None):
        def_groups = [DefGroup(gram_value=value) for value in gram_values]
        derived_forms = None if derived_form is None else DerivedForms(**{derived_form: "yes"})

        word = Word("wordname", def_groups=def_groups, derived_forms=derived_forms)
        return word

    def test_filter_noun_noMatchingGramValue(self):
        search_filter = GramValueFilter("noun")

        input_word = self.build_word(gram_values=["adj", "adv"], derived_form="noun")
        expected_word = self.build_word(gram_values=["adj", "adv"], derived_form="noun")

        word = search_filter.do(input_word)

        self.assertEqual(word, expected_word,
                         msg="actual=\n'{}'\n\nexpected=\n'{}'\n".format(str(word), str(expected_word)))

    def test_filter_noun_withMatchingGramValue(self):
        search_filter = GramValueFilter("noun")

        input_word = self.build_word(gram_values=["adj", "adv", "noun"], derived_form="noun")
        expected_word = self.build_word(gram_values=["noun"], derived_form="noun")

        word = search_filter.do(input_word)

        self.assertEqual(word, expected_word,
                         msg="actual=\n'{}'\n\nexpected=\n'{}'\n".format(str(word), str(expected_word)))

    def test_whenFindsNoMatchAndDerivedFormsIsNone_defGroupBecomesEmpty(self):
        input_word = self.build_word(gram_values=["noun", "adj", "vt"], derived_form=None)
        expected_word = self.build_word([], derived_form=None)

        filter = GramValueFilter("adv")
        filtered_word = filter.do(input_word)

        self.assertEqual(filtered_word, expected_word)

    def test_whenFindsNoMatch_defGroupBecomesEmpty_whenDerivedFormsHasItems(self):
        input_word = self.build_word(gram_values=["noun", "adj", "vt"], derived_form="noun")
        expected_word = self.build_word(gram_values=[], derived_form="noun")

        filter = GramValueFilter("adv")
        filtered_word = filter.do(input_word)

        self.assertEqual(filtered_word, expected_word)

    # TODO: 1. Refactor; 2. Are Idioms tested also?

if __name__ == "__main__":
    unittest.main()
