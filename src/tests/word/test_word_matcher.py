import unittest
from unittest.mock import patch

from vocabulary.word.matcher import DefinitionContentMatcher
from vocabulary.word.word import Word

from vocabulary.search.as_expression import SearchAsExpression, SearchMethod
from vocabulary.search.where import SearchNowhere, SearchInSense

from vocabulary.groups.definition import Definition
from vocabulary.groups.idiom_group import IdiomGroup


def not_colored_text(text: str):
    return text


class WordMatcherTest(unittest.TestCase):
    def test_whenHaveDefinitions_returnMatchingDefinitions(self):
        definitions = [
                Definition(sense="I will just eat my breakfast"),
                Definition(sense="this will be ignored"),
                Definition(sense="I will eat you!"),
                Definition(sense="Ignore me!"),
                Definition(sense="I have been eaten alive."),
                Definition(sense="have you ignored me?"),
        ]

        found_word = Word("<root>", definitions=definitions)

        with patch.object(SearchMethod, "_colored", new=not_colored_text):
            matcher = DefinitionContentMatcher(found_word, SearchAsExpression("eat", SearchInSense()))
            matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I will just eat my breakfast",
            "I will eat you!"
        })

    def test_whenHaveIdiomGroups_returnMatchingIdiomGroups(self):
        idiom_groups = [
            IdiomGroup(expression="dummy", sense="I will just eat my breakfast"),
            IdiomGroup(expression="dummy", sense="this will be ignored"),
            IdiomGroup(expression="dummy", sense="I will eat you!"),
            IdiomGroup(expression="dummy", sense="Ignore me!"),
            IdiomGroup(expression="dummy", sense="I have been eaten alive."),
            IdiomGroup(expression="dummy", sense="have you ignored me?"),
        ]

        found_word = Word("<root>", idiom_groups=idiom_groups)

        with patch.object(DefinitionContentMatcher, "_find_matches_in_idiom_expression") as mock_idiom_expr:
            mock_idiom_expr.return_value = []
            with patch.object(SearchMethod, "_colored", new=not_colored_text):
                matcher = DefinitionContentMatcher(found_word, SearchAsExpression("eat", SearchInSense()))
                matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I will just eat my breakfast",
            "I will eat you!"
        })

    def test_whenWordIsBare_returnsEmptyList(self):
        found_word = Word("<root_word>")

        matcher = DefinitionContentMatcher(found_word, SearchAsExpression("eat", SearchNowhere()))
        matches = matcher.find_matches()

        self.assertEqual(matches, [])

if __name__ == "__main__":
    unittest.main()
