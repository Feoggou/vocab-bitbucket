import unittest
from unittest.mock import patch, call

from vocabulary.word_repository import WordRepository
from vocabulary.word.word import Word
from vocabulary.word.saver import WordSaver
from vocabulary.word.iterator import WordIterator
from vocabulary.word.editor import WordEditor


class WordRepositoryTest(unittest.TestCase):
    def test_rename_parents(self):
        repository = WordRepository()
        what = "parents"

        words_in = [Word("word1_in"), Word("word2_in"), Word("word3_in")]
        words_out = [Word("word1_out"), Word("word2_out"), Word("word3_out")]
        expected_calls = [call(Word("word1_out")), call(Word("word2_out")), call(Word("word3_out"))]

        with patch.object(WordIterator, "__next__") as mock_next:
            mock_next.return_value = words_in
            with patch.object(WordEditor, "rename") as mock_rename:
                mock_rename.side_effect = words_out
                with patch.object(WordSaver, "save") as mock_save:

                    repository.rename(what, "old_name", "new_name")

        mock_rename.assert_called_with(what, "old_name", "new_name")
        mock_save.assert_has_calls(expected_calls)

    def test_rename_parents_ifNothingChanged_doNotSave(self):
        repository = WordRepository()
        what = "parents"

        words_in = [Word("word")]
        words_out = [Word("word")]

        with patch.object(WordIterator, "__next__") as mock_next:
            mock_next.return_value = words_in
            with patch.object(WordEditor, "rename") as mock_rename:
                mock_rename.side_effect = words_out
                with patch.object(WordSaver, "save") as mock_save:
                    repository.rename(what, "old_name", "new_name")

        mock_rename.assert_called_with(what, "old_name", "new_name")
        mock_save.assert_not_called()


if __name__ == '__main__':
    unittest.main()
