import unittest

from vocabulary.search.filter.def_groups_matcher import DefGroupsMatcher

from vocabulary.groups.derived_forms import DerivedForms
from vocabulary.groups.def_group import DefGroup


class DefGroupMatcherTest(unittest.TestCase):
    def setUp(self):
        self.def_group_adj = DefGroup(gram_value="adj", definition="def1")
        self.def_group_adv = DefGroup(gram_value="adv", definition="def2")
        self.def_group_noun = DefGroup(gram_value="noun", definition="def3")
        self.def_group_verb = DefGroup(gram_value="vb", definition="def4")
        self.def_group_vt = DefGroup(gram_value="vt", definition="def5")
        self.def_group_vi = DefGroup(gram_value="vi", definition="def6")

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
        def_groups = [DefGroup(gram_value=value) for value in gram_values]

        return def_groups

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
