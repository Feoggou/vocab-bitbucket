import unittest
from unittest.mock import patch

from vocabulary.reader.structure_reader import StructureReader
from vocabulary.reader.derived_forms_reader import DerivedFormsReader
from vocabulary.groups.derived_forms import DerivedForms


class DerivedFormsReaderTest(unittest.TestCase):

    @patch.object(DerivedFormsReader, "read", autospec=True)
    def test_readAttribute_defGroup(self, mock_list):
        mock_list.side_effect = ["yes", "no", "yes", "yes", "no"]

        reader = StructureReader(DerivedForms, "Derived Forms")
        expected_word_forms = DerivedForms(noun="yes", adj="no", verb="yes", adv="yes", others="no")

        with patch.object(StructureReader, "print_msg"):
            group = reader.read()

        self.assertEqual(group, expected_word_forms,
                         "\nactual={}\nexpected={}\n\n".format(str(group), str(expected_word_forms)))


if __name__ == '__main__':
    unittest.main()
