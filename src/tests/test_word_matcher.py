import unittest
from unittest.mock import patch

from vocabulary.word_matcher import DefContentMatcher
from vocabulary.word import Word
from vocabulary.groups.def_group import DefGroup
from vocabulary.groups.idiom_group import IdiomGroup

from vocabulary.search_by_wordforms import SearchByWordForms
from vocabulary.search_in import SearchNowhere, SearchInDefinition


def not_colored_text(text: str):
    return text


class WordMatcherTest(unittest.TestCase):
    def test_whenHaveDefGroups_returnMatchingDefGroups(self):
        word_forms = ["eat", "ate", "eaten"]

        def_groups = [
                DefGroup(definition="I just ate my breakfast"),
                DefGroup(definition="this will be ignored"),
                DefGroup(definition="I will eat you!"),
                DefGroup(definition="Ignore me!"),
                DefGroup(definition="I have been eaten alive."),
                DefGroup(definition="have you ignored me?"),
        ]

        found_word = Word("<root>", def_groups=def_groups)

        with patch.object(SearchByWordForms, "_what_to_search_for") as mock_word_forms:
            mock_word_forms.return_value = word_forms
            with patch.object(SearchByWordForms, "_colored", new=not_colored_text):
                matcher = DefContentMatcher(found_word, SearchByWordForms("<dummy_root_word>", SearchInDefinition()))
                matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I just ate my breakfast",
            "I will eat you!",
            "I have been eaten alive."
        })

    def test_whenHaveIdiomGroups_returnMatchingIdiomGroups(self):
        word_forms = ["eat", "ate", "eaten"]

        idiom_groups = [
            IdiomGroup(definition="I just ate my breakfast"),
            IdiomGroup(definition="this will be ignored"),
            IdiomGroup(definition="I will eat you!"),
            IdiomGroup(definition="Ignore me!"),
            IdiomGroup(definition="I have been eaten alive."),
            IdiomGroup(definition="have you ignored me?"),
        ]

        found_word = Word("<root>", idiom_groups=idiom_groups)

        with patch.object(SearchByWordForms, "_what_to_search_for") as mock_word_forms:
            mock_word_forms.return_value = word_forms
            with patch.object(DefContentMatcher, "_find_matches_in_idiom_expression") as mock_idiom_expr:
                mock_idiom_expr.return_value = []
                with patch.object(SearchByWordForms, "_colored", new=not_colored_text):
                    matcher = DefContentMatcher(found_word, SearchByWordForms("<dummy>", SearchInDefinition()))
                    matches = matcher.find_matches()

        self.assertEqual(set(matches), {
            "I just ate my breakfast",
            "I will eat you!",
            "I have been eaten alive."
        })

    def test_whenWordIsBare_returnsEmptyList(self):
        word_forms = ["eat", "ate", "eaten"]
        found_word = Word("<root_word>")

        with patch.object(SearchByWordForms, "_what_to_search_for") as mock_word_forms:
            mock_word_forms.return_value = word_forms

            matcher = DefContentMatcher(found_word, SearchByWordForms("<dummy>", SearchNowhere()))
            matches = matcher.find_matches()

        self.assertEqual(matches, [])

if __name__ == "__main__":
    unittest.main()
