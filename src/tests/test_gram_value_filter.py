import unittest

from vocabulary.search_filter import DefGroupsMatcher, DefGroup
from vocabulary.groups.derived_forms import DerivedForms


class DefGroupMatcherTest(unittest.TestCase):
    def setUp(self):
        self.def_group_adj = DefGroup(gram_value="adj", definition="def1")
        self.def_group_adv = DefGroup(gram_value="adv", definition="def2")
        self.def_group_noun = DefGroup(gram_value="noun", definition="def3")
        self.def_group_verb = DefGroup(gram_value="vb", definition="def4")
        self.def_group_vt = DefGroup(gram_value="vt", definition="def5")
        self.def_group_vi = DefGroup(gram_value="vi", definition="def6")

        self.def_groups = [
            self.def_group_adj,
            self.def_group_adv,
            self.def_group_noun,
            self.def_group_verb,
            self.def_group_vt,
            self.def_group_vi
        ]

    def create_matcher(self, gram_value: str):
        return DefGroupsMatcher(gram_value, self.def_groups)

    def test_filter_noun(self):
        expected_groups = [self.def_group_noun]
        matcher = self.create_matcher("noun")

        result = matcher.find_matches()

        self.assertListEqual(result, expected_groups)

    def test_filter_verb(self):
        expected_groups = [self.def_group_verb, self.def_group_vt, self.def_group_vi]
        matcher = self.create_matcher("vb")

        result = matcher.find_matches()

        self.assertListEqual(result, expected_groups)

    def test_filter_vt(self):
        expected_groups = [self.def_group_verb, self.def_group_vt]
        matcher = self.create_matcher("vt")

        result = matcher.find_matches()

        self.assertListEqual(result, expected_groups)

    def test_filter_vi(self):
        expected_groups = [self.def_group_verb, self.def_group_vi]
        matcher = self.create_matcher("vi")

        result = matcher.find_matches()

        self.assertListEqual(result, expected_groups)


class DerivedFormsSearchFilterTest(unittest.TestCase):
    @staticmethod
    def build_def_groups(gram_values: list):
        def_groups = [DefGroup(gram_value=value) for value in gram_values]

        return def_groups

    def test_filter_noun_noMatchingGramValue(self):
        matcher = DefGroupsMatcher("noun", self.build_def_groups(["adj", "adv"]))
        expected_groups = self.build_def_groups(["adj", "adv"])

        result = matcher.find_matches(DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

    def test_filter_noun_withMatchingGramValue(self):
        matcher = DefGroupsMatcher("noun", self.build_def_groups(["adj", "adv", "noun"]))
        expected_groups = self.build_def_groups(["noun"])

        result = matcher.find_matches(DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

    def test_whenWeFindNoMatchAndDerivedFormsIsNone_defGroupBecomesEmpty(self):
        matcher = DefGroupsMatcher("adv", self.build_def_groups(["noun", "adj", "vt"]))
        expected_groups = self.build_def_groups([])

        result = matcher.find_matches(forms=None)

        self.assertListEqual(result, expected_groups)

    def test_whenWeFindNoMatchAndDerivedFormsHasItems_defGroupBecomesEmpty(self):
        matcher = DefGroupsMatcher("adv", self.build_def_groups(["noun", "adj", "vt"]))
        expected_groups = self.build_def_groups([])

        result = matcher.find_matches(DerivedForms(noun="yes"))

        self.assertListEqual(result, expected_groups)

if __name__ == "__main__":
    unittest.main()
