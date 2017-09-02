import unittest

from src.search_method_picker import SearchMethodPicker
from src.search_as_expression import SearchAsExpression
from src.search_by_wordforms import SearchByWordForms


class SearchMethodPickerTest(unittest.TestCase):
    def test_whenHaveSingleWord_pickSearchByWordForms(self):
        picker = SearchMethodPicker()

        result = picker.pick_method_for("eat")

        self.assertIsInstance(result, SearchByWordForms)

    def test_whenHaveMultipleWords_pickSearchAsExpression(self):
        picker = SearchMethodPicker()

        result = picker.pick_method_for("eat dust")

        self.assertIsInstance(result, SearchAsExpression)

    def test_whenHaveQuotedText_pickSearchAsExpression_andRemovesQuotes(self):
        picker = SearchMethodPicker()

        result = picker.pick_method_for('"eat dust"')

        self.assertIsInstance(result, SearchAsExpression)
        self.assertEqual(result.what, 'eat dust')

    def test_whenHaveQuotedWord_pickSearchAsExpression_andRemovesQuotes(self):
        picker = SearchMethodPicker()

        result = picker.pick_method_for('"eat"')

        self.assertIsInstance(result, SearchAsExpression)
        self.assertEqual(result.what, 'eat')


if __name__ == "__main__":
    unittest.main()
