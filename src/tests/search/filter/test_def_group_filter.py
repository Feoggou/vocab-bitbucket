import unittest

from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.idiom_group import IdiomGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.def_group import DefGroupFilter


class DefGroupFilterTest(unittest.TestCase):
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
