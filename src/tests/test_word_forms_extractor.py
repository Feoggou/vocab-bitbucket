import unittest
from unittest.mock import patch, call

from vocabulary.word import Word
from vocabulary.word_loader import WordLoader
from vocabulary.groups.word_forms import WordForms
from vocabulary.word_forms_extractor import WordFormsExtractor


class WordFormsExtractorTest(unittest.TestCase):
    def test_extractWordForms_returnsForms_ofFirstFileThatMatches_inputWord(self):
        extractor = WordFormsExtractor("f3")

        word1 = Word("word1", word_forms=WordForms(noun=["f1"], verb=["f2"]))
        word2 = Word("word2", word_forms=WordForms(noun=["f3"], verb=["f4"]))
        word3 = Word("word3", word_forms=WordForms(noun=["f5"], verb=["f6"]))

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["wordfile1", "wordfile2", "wordfile3"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3]

                result = extractor.extract()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("wordfile1"), call("wordfile2")])
        self.assertEqual(set(result), {"f3", "f4"})

    def test_extractWordForms_ifWordHasDuplicateForms_returnUnique(self):
        extractor = WordFormsExtractor("f2")

        word = Word("word1", word_forms=WordForms(noun=["f1"], adj=["f2"], verb=["f2"], adv=["f1"]))

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word]

                result = extractor.extract()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1")])
        self.assertEqual(set(result), {"f1", "f2"})

    def test_extractWordForms_ignoreLaterFilesThatHave_matchingWordInfo(self):
        extractor = WordFormsExtractor("f2")

        word1 = Word("word1", word_forms=WordForms(noun=["f1"], verb=["f2"]))
        word2 = Word("word2", word_forms=WordForms(noun=["f2"], verb=["f3"]))
        word3 = Word("word3", word_forms=WordForms(noun=["f4"], verb=["f2"]))

        with patch("vocabulary.utilities.get_vocab_words", autospec=True) as mock_enum:
            mock_enum.return_value = ["file1", "file2", "file3"]
            with patch.object(WordLoader, "load") as mock_load:
                mock_load.side_effect = [word1, word2, word3]

                result = extractor.extract()

        mock_enum.assert_called_once()
        mock_load.assert_has_calls([call("file1")])
        self.assertEqual(set(result), {"f1", "f2"})

if __name__ == "__main__":
    unittest.main()
