import unittest
from unittest.mock import patch, call

from src.commands.cmd_search import Search
from src.word_loader import WordLoader
from src.word_matcher import DefContentMatcher

from src.errors import WordNotFoundError
from src.search_result import FoundInWord
from src.search_filter import *

from src.search_by_wordforms import SearchByWordForms


class SearchCommandTest(unittest.TestCase):
    def test_searchWord_extractsWordForms_parseFiles_returnsResults(self):
        search_cmd = Search("<dummy_word>", filters=[])
        expected_results = ["r1", "r2", "r3"]

        with patch.object(search_cmd, "search_files", autospec=True) as mock_search_files:
            mock_search_files.return_value = expected_results

            results = search_cmd.execute()

        mock_search_files.assert_called_once()
        self.assertEqual(results, expected_results)

    # TODO: move to different class
    def test_whenExtractWordsReturnsEmpty_searchWord_raisesException(self):
        with self.assertRaises(WordNotFoundError) as error:
            SearchByWordForms("myword")

        self.assertEqual(error.exception.word_name, "myword")

    # TODO: consider removal
    def test_searchFiles_getsWords_callsMatcher(self):
        cmd_search = Search("<dummy_word>", filters=[])

        word1 = Word("word1")
        word2 = Word("word2")
        word3 = Word("word3")
        word4 = Word("word4")

        with patch("src.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3", "file4"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3, word4]
                with patch.object(Search, "search_in_word") as mock_search_in_word:
                    mock_search_in_word.side_effect = [None, "match_def1", "match_def2", "match_def3", None]

                    result = cmd_search.search_files()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1"), call("file2"), call("file3"), call("file4")])
        mock_search_in_word.assert_has_calls([call(word1), call(word2), call(word3), call(word4)])
        self.assertEqual(result.get_items(), ["match_def1", "match_def2", "match_def3"])

    def test_searchFiles_getsWords_searchesInEachWord(self):
        cmd_search = Search("<dummy_word>", filters=[])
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
                    cmd_search.search_files()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1"), call("file2"), call("file3"), call("file4")])
        mock_search.assert_has_calls([call(word1), call(word2), call(word3), call(word4)])

    def test_searchInWord_returns_resultInWord(self):
        cmd_search = Search("<dummy>", filters=[])
        found_word = Word("word1")

        matching_definitions = ["dummy_def1", "dummy_def2"]
        expected = FoundInWord(found_word.root_word, matching_definitions)

        with patch.object(DefContentMatcher, "find_matches") as mock_matches:
            mock_matches.return_value = matching_definitions

            result = cmd_search.search_in_word(found_word)

        self.assertEqual(result, expected)

    def test_noOptions_creates_noFilters(self):
        cmd_search = Search("<dummy>", filters=[])

        filters = cmd_search.get_filters()

        self.assertEqual(len(filters), 0)

    @unittest.skip("")
    def test_whenHaveOptions_calls_createFilters(self):
        expected_filters = ["filter1", "filter2", "filter3"]

        with patch.object(Search, "create_filters") as mock_create_filters:
            mock_create_filters.return_value = expected_filters

            cmd_search = Search("<dummyword> gram=vb categ=mycateg", filters=[])

        mock_create_filters.assert_called_once()
        self.assertEqual(cmd_search.get_filters(), expected_filters)

    @unittest.skip("")
    def test_createFilter(self):
        expected_filter = GramValueFilter("vb")

        filters = Search.create_filters({"gram": "vb"})

        self.assertEqual(len(filters), 1)
        self.assertEqual(filters[0], expected_filter)

    def test_searchInWord_useFilter_matches(self):
        cmd_search = Search("<dummy>", filters=[])
        found_word = Word("word1", def_groups=["group_matched", "group_unmatched"])
        filtered_word = Word("word1", def_groups=["group_matched"])

        with patch.object(Search, "find_matches") as mock_matches:
            mock_matches.return_value = []
            with patch.object(Search, "apply_filters") as mock_apply_filters:
                mock_apply_filters.return_value = filtered_word

                cmd_search.search_in_word(found_word)

        mock_apply_filters.assert_called_once_with(found_word)
        mock_matches.assert_called_once_with(filtered_word)

if __name__ == "__main__":
    unittest.main()
