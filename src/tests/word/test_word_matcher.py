import unittest
from unittest.mock import patch

from vocabulary.word.matcher import DefContentMatcher
from vocabulary.word.word import Word

from vocabulary.search.as_expression import SearchAsExpression, SearchMethod
from vocabulary.search.where import SearchNowhere, SearchInDefinition

from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.idiom_group import IdiomGroup


def not_colored_text(text: str):
    return text


class WordMatcherTest(unittest.TestCase):
    def test_whenHaveDefGroups_returnMatchingDefGroups(self):
        def_groups = [
                DefGroup(definition="I will just eat my breakfast"),
                DefGroup(definition="this will be ignored"),
                DefGroup(definition="I will eat you!"),
                DefGroup(definition="Ignore me!"),
                DefGroup(definition="I have been eaten alive."),
                DefGroup(definition="have you ignored me?"),
        ]

        found_word = Word("<root>", def_groups=def_groups)

        with patch.object(SearchMethod, "_colored", new=not_colored_text):
            matcher = DefContentMatcher(found_word, SearchAsExpression("eat", SearchInDefinition()))
            matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I will just eat my breakfast",
            "I will eat you!"
        })

    def test_whenHaveIdiomGroups_returnMatchingIdiomGroups(self):
        idiom_groups = [
            IdiomGroup(idiom="dummy", definition="I will just eat my breakfast"),
            IdiomGroup(idiom="dummy", definition="this will be ignored"),
            IdiomGroup(idiom="dummy", definition="I will eat you!"),
            IdiomGroup(idiom="dummy", definition="Ignore me!"),
            IdiomGroup(idiom="dummy", definition="I have been eaten alive."),
            IdiomGroup(idiom="dummy", definition="have you ignored me?"),
        ]

        found_word = Word("<root>", idiom_groups=idiom_groups)

        with patch.object(DefContentMatcher, "_find_matches_in_idiom_expression") as mock_idiom_expr:
            mock_idiom_expr.return_value = []
            with patch.object(SearchMethod, "_colored", new=not_colored_text):
                matcher = DefContentMatcher(found_word, SearchAsExpression("eat", SearchInDefinition()))
                matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I will just eat my breakfast",
            "I will eat you!"
        })

    def test_whenWordIsBare_returnsEmptyList(self):
        found_word = Word("<root_word>")

        matcher = DefContentMatcher(found_word, SearchAsExpression("eat", SearchNowhere()))
        matches = matcher.find_matches()

        self.assertEqual(matches, [])

if __name__ == "__main__":
    unittest.main()
