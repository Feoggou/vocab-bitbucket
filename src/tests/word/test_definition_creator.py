import unittest
from unittest.mock import patch

from vocabulary.word.creator import DefinitionCreator
from vocabulary.word.word import Word

from vocabulary.entries.word_info import Metadata
from vocabulary.entries.definition import Definition
from vocabulary.entries.derived_forms import DerivedForms

from vocabulary.utilities import Printer


class DefinitionCreatorTest(unittest.TestCase):
    @patch.object(Definition, "read")
    @patch.object(Metadata, "read")
    @patch.object(DerivedForms, "read")
    def test_readDetails_calls_wordReaderFor_allDefinitions_and_returnsTheObjects(self,
                                                                             mock_derived_forms,
                                                                             mock_word_info,
                                                                             mock_definition_reader):
        root_word = "<dummy>"
        cmd_new = DefinitionCreator(root_word)
        expected_word = Word(name=root_word, word_info=Metadata(), derived_forms=DerivedForms(), definitions=[Definition()])

        mock_definition_reader.return_value = expected_word.definitions[0]
        mock_word_info.return_value = expected_word.word_info
        mock_derived_forms.return_value = expected_word.derived_forms

        with patch.object(Printer, "output_message"):
            word = cmd_new._read_details()

        self.assertEqual(word.word_info, expected_word.word_info)
        self.assertEqual(word.definitions, expected_word.definitions)
        self.assertEqual(word.derived_forms, expected_word.derived_forms)


if __name__ == '__main__':
    unittest.main()
