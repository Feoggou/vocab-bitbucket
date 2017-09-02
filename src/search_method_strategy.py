import re

from src.search_by_wordforms import SearchByWordForms
from src.search_as_expression import SearchAsExpression
from src.search_as_regex import SearchAsRegex
from src.search_in import SearchIn
from src.search_without_word import SearchWithoutWord


class SearchMethodStrategy:
    def __init__(self, search_in: SearchIn):
        self._search_in = search_in

    def _pick_regex_or(self, word_or_expr: str, DefaultMethod):
        if re.match(r'^[a-zA-Z0-9 \-]+$', word_or_expr):
            return DefaultMethod(word_or_expr, self._search_in)

        return SearchAsRegex(word_or_expr, self._search_in)

    def pick_method_for(self, word_or_expr: str):
        assert not word_or_expr.startswith(" ")
        assert not word_or_expr.endswith(" ")

        if len(word_or_expr) == 0:
            return SearchWithoutWord(self._search_in)

        if word_or_expr.startswith('"') and word_or_expr.endswith('"'):
            return self._pick_regex_or(word_or_expr[1:-1], SearchAsExpression)

        if " " in word_or_expr:
            return self._pick_regex_or(word_or_expr, SearchAsExpression)

        if " " not in word_or_expr:
            return self._pick_regex_or(word_or_expr, SearchByWordForms)
