import unittest
from unittest.mock import patch, call

from vocabulary.reader.derived_forms_reader import DerivedFormsReader, ItemReader


class ReaderTest(unittest.TestCase):
    patcher_output = None

    @classmethod
    def setUpClass(cls):
        cls.patcher_output = patch("vocabulary.utilities.output", autospec=True)
        cls.patcher_output.start()

    @classmethod
    def tearDownClass(cls):
        cls.patcher_output.stop()

    def test_derivedForms_answers_yes(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "yes"

            result = reader.read()

        self.assertEqual(result, "yes")

    def test_derivedForms_answers_y(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "y"

            result = reader.read()

        self.assertEqual(result, "yes")

    def test_derivedForms_answers_no(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "no"

            result = reader.read()

        self.assertEqual(result, "no")

    def test_derivedForms_answers_n(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = "n"

            result = reader.read()

        self.assertEqual(result, "no")

    def test_derivedForms_answers_empty_understand_as_no(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.return_value = None

            result = reader.read()

        self.assertEqual(result, "no")

    def test_derivedForms_whenAnswerIsInvalid_readAgain(self):
        reader = DerivedFormsReader("Have noun")

        with patch.object(ItemReader, "read") as mock_read:
            mock_read.side_effect = ["invalid", "nope", "yup", "really?", "yes"]

            result = reader.read()

        mock_read.assert_has_calls([call(), call(), call(), call(), call()])
        self.assertEqual(result, "yes")


if __name__ == '__main__':
    unittest.main()
