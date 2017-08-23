import unittest
from unittest.mock import patch

from src.cmd_search import SearchCommand


class SearchCommandTest(unittest.TestCase):
    def test_searchWord_extractsWordForms_parseFiles_returnsResults(self):
        search_cmd = SearchCommand()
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

    def test_extractWordForms_from_inputWord(self):
        # 1. search for first file that has input_word in word_forms
        # 2. read Word object
        # 3. return word_forms as set()
        search_cmd = SearchCommand()

        result = search_cmd.extract_word_forms()

        self.assertEqual(result, ["word_form1", "word_form2"])


if __name__ == "__main__":
    unittest.main()
