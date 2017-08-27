import unittest

from src.cmd_search import SearchCommand
from src.word import Word
from src.def_group import DefGroup
from src.idiom_group import IdiomGroup


class WordMatcherTest(unittest.TestCase):
    def test_match_word_returnDefGroups(self):
        cmd_search = SearchCommand("<dummy_word>")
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

        match = cmd_search.match_word(found_word, word_forms)

        self.assertEqual(set(match), {
            "I just ate my breakfast",
            "I will eat you!",
            "I have been eaten alive."
        })

    def test_matchWord_returnIdiomGroups(self):
        cmd_search = SearchCommand("<dummy_word>")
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

        match = cmd_search.match_word(found_word, word_forms)

        self.assertEqual(set(match), {
            "I just ate my breakfast",
            "I will eat you!",
            "I have been eaten alive."
        })

    def test_matchWord_whenWordIsBare_returnsEmpty(self):
        cmd_search = SearchCommand("<dummy_word>")
        word_forms = ["eat", "ate", "eaten"]
        found_word = Word("<root_word>")

        matches = cmd_search.match_word(found_word, word_forms)
        self.assertEqual(matches, [])

if __name__ == "__main__":
    unittest.main()
