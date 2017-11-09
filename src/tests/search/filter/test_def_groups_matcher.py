import unittest

from vocabulary.search.filter.def_groups_matcher import DefGroupsMatcher

from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.groups.definition import Definition


class DefGroupMatcherTest(unittest.TestCase):
    def setUp(self):
        self.def_group_adj = Definition(gram_value="adj", sense="def1")
        self.def_group_adv = Definition(gram_value="adv", sense="def2")
        self.def_group_noun = Definition(gram_value="noun", sense="def3")
        self.def_group_verb = Definition(gram_value="vb", sense="def4")
        self.def_group_vt = Definition(gram_value="vt", sense="def5")
        self.def_group_vi = Definition(gram_value="vi", sense="def6")

        self.full_def_groups = [
            self.def_group_adj,
            self.def_group_adv,
            self.def_group_noun,
            self.def_group_verb,
            self.def_group_vt,
            self.def_group_vi
        ]

    def test_filter_noun(self):
        expected_groups = [self.def_group_noun]
        matcher = DefGroupsMatcher(self.full_def_groups)

        result = matcher.find_matches("noun")

        self.assertListEqual(result, expected_groups)

    def test_filter_verb(self):
        expected_groups = [self.def_group_verb, self.def_group_vt, self.def_group_vi]
        matcher = DefGroupsMatcher(self.full_def_groups)

        result = matcher.find_matches("vb")

        self.assertListEqual(result, expected_groups)

    def test_filter_vt(self):
        expected_groups = [self.def_group_verb, self.def_group_vt]
        matcher = DefGroupsMatcher(self.full_def_groups)

        result = matcher.find_matches("vt")

        self.assertListEqual(result, expected_groups)

    def test_filter_vi(self):
        expected_groups = [self.def_group_verb, self.def_group_vi]
        matcher = DefGroupsMatcher(self.full_def_groups)

        result = matcher.find_matches("vi")

        self.assertListEqual(result, expected_groups)


class DefGroupMatcherWithDerivedFormsTest(unittest.TestCase):
    @staticmethod
    def build_def_groups(gram_values: list):
        definitions = [Definition(gram_value=value) for value in gram_values]

        return definitions

    def test_filter_noun_noMatchingGramValue(self):
        expected_groups = self.build_def_groups(["adj", "adv"])
        matcher = DefGroupsMatcher(self.build_def_groups(["adj", "adv"]))

        result = matcher.find_matches("noun", DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

    def test_filter_noun_withMatchingGramValue(self):
        expected_groups = self.build_def_groups(["noun"])
        matcher = DefGroupsMatcher(self.build_def_groups(["adj", "adv", "noun"]))

        result = matcher.find_matches("noun", DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

    def test_whenWeFindNoMatchAndDerivedFormsIsNone_defGroupBecomesEmpty(self):
        expected_groups = self.build_def_groups([])
        matcher = DefGroupsMatcher(self.build_def_groups(["noun", "adj", "vt"]))

        result = matcher.find_matches("adv", forms=None)

        self.assertListEqual(result, expected_groups)

    def test_whenWeFindNoMatchAndDerivedFormsHasItems_defGroupBecomesEmpty(self):
        expected_groups = self.build_def_groups([])
        matcher = DefGroupsMatcher(self.build_def_groups(["noun", "adj", "vt"]))

        result = matcher.find_matches("adv", DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

if __name__ == "__main__":
    unittest.main()
