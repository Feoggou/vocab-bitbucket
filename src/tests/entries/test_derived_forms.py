import unittest
from unittest.mock import patch

from vocabulary.entries.derived_forms import DerivedForms
from vocabulary.reader.derived_forms_item_reader import DerivedFormsItemReader


class DerivedFormsTest(unittest.TestCase):
    @patch.object(DerivedFormsItemReader, "read")
    def test_derived_forms(self, mock_derived_forms):
        expected_group = DerivedForms(noun="1-noun", adj="2-adj", verb="3-verb", adv="4-adv", others="5-oth")
        mock_derived_forms.side_effect = ["1-noun", "2-adj", "3-verb", "4-adv", "5-oth"]

        forms = DerivedForms.read()

        self.assertEqual(forms, expected_group)


if __name__ == '__main__':
    unittest.main()
