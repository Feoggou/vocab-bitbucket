import unittest
from unittest.mock import patch, call

from vocabulary.groups.definition import Definition
from vocabulary.groups.idiom_group import IdiomGroup
from vocabulary.word.word import Word

from vocabulary.search.filter.definition import DefinitionFilter


class DefinitionFilterTest(unittest.TestCase):
    def test_callsFilterGroups_forDefinitionsAndIdioms(self):
        definitions = [Definition(gram_value="vb")]
        idiom_groups = [IdiomGroup(expression="my expression")]

        word = Word("<dummy name>", definitions=definitions, idiom_groups=idiom_groups)
        filter = DefinitionFilter("<dummy value>", lambda x: True)

        with patch.object(DefinitionFilter, "_filter_groups") as mock_filter:
            filter.do(word)

        mock_filter.assert_has_calls([call(definitions), call(idiom_groups)])

    def test_filterGroups_filtersOnEachElement_ofGroups(self):
        filter = DefinitionFilter("<dummy value>", lambda x: x % 2 == 0)

        groups = [0, 1, 2, 3, 4, 5]
        expected = [0, 2, 4]

        result = filter._filter_groups(groups)

        self.assertListEqual(result, expected)

    def test_whenGroupsIsNone_filterGroupsReturnsNone(self):
        filter = DefinitionFilter("<dummy value>", lambda x: True)

        result = filter._filter_groups(groups=None)

        self.assertIsNone(result)

    def test_definitionFilter_whenDefinitions_isNotNone_returnsWord(self):
        definitions = [Definition(sense="sense1")]
        word = Word("<dummy>", definitions=definitions)

        filter = DefinitionFilter("4", lambda x: True)
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_definitionFilter_whenDefinitionsAndIdiomGroups_areNone_returnsWord(self):
        word = Word("<dummy>", definitions=None)

        filter = DefinitionFilter("4", lambda x: True)
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, word)

    def test_definitionFilter_whenIdiomsGroupsIsNotNone(self):
        idiom_groups = [IdiomGroup(expression="dummy", sense="sense1"), IdiomGroup(expression="dummy", sense="sense2")]
        word = Word("<dummy>", idiom_groups=idiom_groups)

        expected_word = Word("<dummy>", idiom_groups=[IdiomGroup(expression="dummy", sense="sense2")])

        filter = DefinitionFilter("4", lambda x: x.sense == "sense2")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)

    def test_definitionFilter_whenDefinitionsAndIdiomGroups_areNotNone(self):
        definitions = [Definition(gram_value="vt"), Definition(gram_value="noun")]
        idiom_groups = [IdiomGroup(expression="dummy", gram_value="noun"), IdiomGroup(expression="dummy", gram_value="vi")]
        word = Word("<dummy>", definitions=definitions, idiom_groups=idiom_groups)

        expected_word = Word("<dummy>", definitions=[Definition(gram_value="noun")],
                             idiom_groups=[IdiomGroup(expression="dummy", gram_value="noun")])

        filter = DefinitionFilter("4", lambda x: x.gram_value == "noun")
        filtered_word = filter.do(word)

        self.assertEqual(filtered_word, expected_word)


if __name__ == "__main__":
    unittest.main()
