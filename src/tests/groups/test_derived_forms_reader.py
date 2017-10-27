import unittest
from unittest.mock import patch, call

from vocabulary.reader.derived_forms import DerivedFormsItemReader, ItemReaderWithSetOfPossibleValues


class DerivedFormsReaderTest(unittest.TestCase):
    patcher_output = None

    def setUp(self):
        self.reader = DerivedFormsItemReader("Have noun")

        self.patcher_output = patch.object(DerivedFormsItemReader, "output_valid")
        self.patcher_read = patch.object(ItemReaderWithSetOfPossibleValues, "read")

        self.mock_output = self.patcher_output.start()
        self.mock_read = self.patcher_read.start()

    def tearDown(self):
        self.patcher_output.stop()
        self.patcher_read.stop()

    def test_answerIs_yes(self):
        self.mock_read.return_value = "yes"

        result = self.reader.read()

        self.assertEqual(result, "yes")

    def test_whenAnswerIs_y_return_yes(self):
        self.mock_read.return_value = "y"

        result = self.reader.read()

        self.assertEqual(result, "yes")

    def test_answerIs_no(self):
        self.mock_read.return_value = "no"

        result = self.reader.read()

        self.assertEqual(result, "no")

    def test_whenAnswerIs_n_understand_no(self):
        self.mock_read.return_value = "n"

        result = self.reader.read()

        self.assertEqual(result, "no")

    def test_whenAnswerIsEmpty_understand_no(self):
        self.mock_read.return_value = None

        result = self.reader.read()

        self.assertEqual(result, "no")

    def test_whileAnswerIsInvalid_readAgain(self):
        self.mock_read.side_effect = ["invalid", "nope", "yup", "really?", "yes"]

        result = self.reader.read()

        self.mock_read.assert_has_calls([call(), call(), call(), call(), call()])
        self.assertEqual(result, "yes")


if __name__ == '__main__':
    unittest.main()
