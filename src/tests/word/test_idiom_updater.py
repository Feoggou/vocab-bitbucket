import unittest
from unittest.mock import patch

from vocabulary.word.updater import WordIdiomsUpdater
from vocabulary.word.word import Word


class WordIdiomsUpdaterTest(unittest.TestCase):

    def setUp(self):
        self.my_idiom_group = "<my_idioms_group>"

        self.patcher_create_group = patch.object(WordIdiomsUpdater, "_create_group", autospec=True)
        self.mock_create_group = self.patcher_create_group.start()
        self.mock_create_group.return_value = self.my_idiom_group

        self.patcher_save_word = patch.object(WordIdiomsUpdater, "_save_word", autospec=True)
        self.mock_save_word = self.patcher_save_word.start()

        self.word_name = "myword"
        self.add_cmd = WordIdiomsUpdater(self.word_name)

    def tearDown(self):
        self.patcher_create_group.stop()
        self.patcher_save_word.stop()

    def test_addDefinition_createsIdiomGroup_loadsJsonFile_updatesJson_andSavesFile(self):
        old_word = Word(self.word_name)
        new_word = Word(self.word_name, idiom_groups=[self.my_idiom_group])

        with patch.object(WordIdiomsUpdater, "_load_word", autospec=True) as mock_load:
            mock_load.return_value = old_word

            self.add_cmd.execute()

        self.mock_create_group.assert_called_once()
        mock_load.assert_called_once()
        self.mock_save_word.assert_called_once_with(self.add_cmd, new_word)

    def test_addIdiom_whenOneItemExisted(self):
        old_word = Word(self.word_name, idiom_groups=["dummy_group"])
        new_word = Word(self.word_name, idiom_groups=["dummy_group", self.my_idiom_group])

        with patch.object(WordIdiomsUpdater, "_load_word", autospec=True) as mock_load:
            mock_load.return_value = old_word

            self.add_cmd.execute()

        self.mock_save_word.assert_called_once_with(self.add_cmd, new_word)

    def test_addIdiom_hadNoDefinition_returns_wordDataObject(self):
        old_word = Word(self.word_name)
        new_word = Word(self.word_name, idiom_groups=[self.my_idiom_group])

        with patch.object(WordIdiomsUpdater, "_load_word", autospec=True) as mock_load:
            mock_load.return_value = old_word

            result = self.add_cmd.execute()

        self.assertEqual(result, new_word, msg="\n\nActual={}\nExpected={}\n".format(result, new_word))


if __name__ == "__main__":
    unittest.main()
