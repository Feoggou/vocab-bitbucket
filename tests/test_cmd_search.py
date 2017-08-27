import unittest
from unittest.mock import patch, call

from src.cmd_search import SearchCommand
from src.word import Word
from src.def_group import DefGroup
from src.idiom_group import IdiomGroup
from src.word_loader import WordLoader
from src.word_forms import WordForms

from src.word_not_found import WordNotFoundError

from src import config


class SearchCommandTest(unittest.TestCase):
    def test_searchWord_extractsWordForms_parseFiles_returnsResults(self):
        search_cmd = SearchCommand("<dummy_word>")
        word_forms = ["word_form1", "word_form2"]
        expected_results = ["r1", "r2", "r3"]

        with patch.object(search_cmd, "extract_word_forms", autospec=True) as mock_extract:
            mock_extract.return_value = word_forms
            with patch.object(search_cmd, "search_files", autospec=True) as mock_search_files:
                mock_search_files.return_value = expected_results

                results = search_cmd.execute()

        mock_extract.assert_called_once()
        mock_search_files.assert_called_once_with(word_forms)
        self.assertEqual(results, expected_results)

    def test_whenExtractWordsReturnsEmpty_searchWord_raisesException(self):
        search_cmd = SearchCommand("myword")

        with self.assertRaises(WordNotFoundError) as error:
            with patch.object(search_cmd, "extract_word_forms", autospec=True) as mock_extract:
                mock_extract.return_value = None

                search_cmd.execute()

        self.assertEqual(error.exception.word_name, "myword")

    def test_extractWordForms_returnsForms_ofFirstFileThatMatches_inputWord(self):
        search_cmd = SearchCommand("f3")

        word1 = Word("word1", word_forms=WordForms(noun=["f1"], verb=["f2"]))
        word2 = Word("word2", word_forms=WordForms(noun=["f3"], verb=["f4"]))
        word3 = Word("word3", word_forms=WordForms(noun=["f5"], verb=["f6"]))

        with patch.object(search_cmd, "get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["wordfile1", "wordfile2", "wordfile3"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3]

                result = search_cmd.extract_word_forms()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("wordfile1"), call("wordfile2")])
        self.assertEqual(set(result), {"f3", "f4"})

    def test_extractWordForms_ifWordHasDuplicateForms_returnUnique(self):
        search_cmd = SearchCommand("f2")

        word = Word("word1", word_forms=WordForms(noun=["f1"], adj=["f2"], verb=["f2"], adv=["f1"]))

        with patch.object(search_cmd, "get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word]

                result = search_cmd.extract_word_forms()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1")])
        self.assertEqual(set(result), {"f1", "f2"})

    def test_extractWordForms_ignoreLaterFilesThatHave_matchingWordInfo(self):
        search_cmd = SearchCommand("f2")

        word1 = Word("word1", word_forms=WordForms(noun=["f1"], verb=["f2"]))
        word2 = Word("word2", word_forms=WordForms(noun=["f2"], verb=["f3"]))
        word3 = Word("word3", word_forms=WordForms(noun=["f4"], verb=["f2"]))

        with patch.object(search_cmd, "get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3]

                result = search_cmd.extract_word_forms()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1")])
        self.assertEqual(set(result), {"f1", "f2"})

    def test_getVocabWords_returnsWordsOrdered(self):
        search_cmd = SearchCommand("<dummy>")

        with patch("os.listdir") as mock_list:
            mock_list.return_value = ["myword2.word", "myword3.word", "myword1.word"]

            found_files = search_cmd.get_vocab_words()

        mock_list.assert_called_once_with(config.OUTPUT_JSON_DIR)
        self.assertEqual(found_files, ["myword1", "myword2", "myword3"])

    def test_getVocabWords_returnsWords_onlyForVocabFiles(self):
        search_cmd = SearchCommand("<dummy>")

        with patch("os.listdir") as mock_list:
            mock_list.return_value = ["a.word", "b.txt", ".files", "c.word"]

            found_files = search_cmd.get_vocab_words()

        mock_list.assert_called_once_with(config.OUTPUT_JSON_DIR)
        self.assertEqual(found_files, ["a", "c"])

    def test_searchFiles_findsDefs_matchingEitherWordForm(self):
        cmd_search = SearchCommand("<dummy_word>")
        word_forms = ["eat", "ate", "eaten"]

        word1 = Word("word1")
        word2 = Word("word2")
        word3 = Word("word3")
        word4 = Word("word4")

        with patch.object(cmd_search, "get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3", "file4"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3, word4]
                with patch.object(cmd_search, "match_word", autospec=True) as mock_match:
                    mock_match.side_effect = [[], ["match_def1", "match_def2"], ["match_def3"], []]

                    result = cmd_search.search_files(word_forms)

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1"), call("file2"), call("file3"), call("file4")])
        mock_match.assert_has_calls([call(word1, word_forms), call(word2, word_forms), call(word3, word_forms),
                                     call(word4, word_forms)])
        self.assertEqual(result.get_items(), ["match_def1", "match_def2", "match_def3"])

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
