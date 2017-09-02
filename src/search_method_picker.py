from src.search_by_wordforms import SearchByWordForms
from src.search_as_expression import SearchAsExpression


class SearchMethodPicker:
    def pick_method_for(self, word_or_expr: str):
        assert not word_or_expr.startswith(" ")
        assert not word_or_expr.endswith(" ")

        if word_or_expr.startswith('"') and word_or_expr.endswith('"'):
            return SearchAsExpression(word_or_expr[1:-1])

        if " " in word_or_expr:
            return SearchAsExpression(word_or_expr)

        if " " not in word_or_expr:
            return SearchByWordForms(word_or_expr)
