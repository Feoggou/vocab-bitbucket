import unittest

from src.search_as_expression import SearchAsExpression


class SearchAsExpressionTest(unittest.TestCase):
    def test_simpleExpression_resultFound(self):
        search = SearchAsExpression("do smth")

        result = search._match("I want to do smth or perhaps.")

        self.assertEqual(result, "I want to {} or perhaps.".format(search._colored("do smth")))


if __name__ == "__main__":
    unittest.main()
