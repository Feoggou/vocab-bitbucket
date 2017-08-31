import unittest
from unittest.mock import patch, call, ANY

from src.commands.cmd_search import SearchCommand
from src.word import Word
from src.word_loader import WordLoader
from src.word_matcher import DefContentMatcher
from src.word_forms_extractor import WordFormsExtractor

from src.errors import WordNotFoundError
from src.search_result import FoundInWord
from src.search_filter import *


class SearchCommandTest(unittest.TestCase):
    def test_searchWord_extractsWordForms_parseFiles_returnsResults(self):
        search_cmd = SearchCommand("<dummy_word>")
        word_forms = ["word_form1", "word_form2"]
        expected_results = ["r1", "r2", "r3"]

        with patch.object(WordFormsExtractor, "extract", autospec=True) as mock_extract:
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
            with patch.object(WordFormsExtractor, "extract", autospec=True) as mock_extract:
                mock_extract.return_value = None

                search_cmd.execute()

        self.assertEqual(error.exception.word_name, "myword")

    # TODO: consider removal
    @unittest.skip("")
    def test_searchFiles_getsWords_callsMatcher(self):
        cmd_search = SearchCommand("<dummy_word>")
        word_forms = ["eat", "ate", "eaten"]

        word1 = Word("word1")
        word2 = Word("word2")
        word3 = Word("word3")
        word4 = Word("word4")

        with patch("src.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3", "file4"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3, word4]
                with patch.object(DefContentMatcher, "find_matches") as mock_matches:
                    mock_matches.side_effect = [[], ["match_def1", "match_def2"], ["match_def3"], []]

                    result = cmd_search.search_files(word_forms)

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1"), call("file2"), call("file3"), call("file4")])
        mock_matches.assert_has_calls([call(), call(), call(), call()])
        self.assertEqual(result.get_items(), ["match_def1", "match_def2", "match_def3"])

    def test_searchFiles_getsWords_searchesInEachWord(self):
        cmd_search = SearchCommand("<dummy_word>")
        word_forms = ["eat", "ate", "eaten"]

        word1 = Word("word1")
        word2 = Word("word2")
        word3 = Word("word3")
        word4 = Word("word4")

        with patch("src.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3", "file4"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3, word4]
                with patch.object(cmd_search, "search_in_word", autospec=True) as mock_search:
                    cmd_search.search_files(word_forms)

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1"), call("file2"), call("file3"), call("file4")])
        mock_search.assert_has_calls([call(word1, word_forms), call(word2, word_forms), call(word3, word_forms),
                                      call(word4, word_forms)])

    def test_searchInWord_returns_resultInWord(self):
        cmd_search = SearchCommand("<dummy>")
        word_forms = ["eat", "ate", "eaten"]
        found_word = Word("word1")

        matching_definitions = ["dummy_def1", "dummy_def2"]
        expected = FoundInWord(found_word.root_word, matching_definitions)

        with patch.object(DefContentMatcher, "find_matches") as mock_matches:
            mock_matches.return_value = matching_definitions

            result = cmd_search.search_in_word(found_word, word_forms)

        self.assertEqual(result, expected)

    def test_noOptions_creates_noFilters(self):
        cmd_search = SearchCommand("<dummy>")

        filters = cmd_search.get_filters()

        self.assertEqual(len(filters), 0)

    def test_whenHaveOptions_calls_createFilters(self):
        expected_filters = ["filter1", "filter2", "filter3"]

        with patch.object(SearchCommand, "create_filters") as mock_create_filters:
            mock_create_filters.return_value = expected_filters

            cmd_search = SearchCommand("<dummyword> gram=vb categ=mycateg")

        mock_create_filters.assert_called_once()
        self.assertEqual(cmd_search.get_filters(), expected_filters)

    def test_createFilter(self):
        expected_filter = GramValueFilter("vb")

        filters = SearchCommand.create_filters({"gram": "vb"})

        self.assertEqual(len(filters), 1)
        self.assertEqual(filters[0], expected_filter)

    def test_searchInWord_useFilter_matches(self):
        cmd_search = SearchCommand("<dummy>")
        found_word = Word("word1", def_groups=["group_matched", "group_unmatched"])
        filtered_word = Word("word1", def_groups=["group_matched"])

        with patch.object(SearchCommand, "find_matches") as mock_matches:
            mock_matches.return_value = []
            with patch.object(SearchCommand, "apply_filters") as mock_apply_filters:
                mock_apply_filters.return_value = filtered_word

                cmd_search.search_in_word(found_word, ["dummy_word_forms"])

        mock_apply_filters.assert_called_once_with(found_word)
        mock_matches.assert_called_once_with(filtered_word, ANY)

if __name__ == "__main__":
    unittest.main()
