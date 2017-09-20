

class FoundInWord:
    def __init__(self, word_name: str, matching_defs: list):
        self._word_name = word_name
        self._matching_defs = matching_defs

    def __eq__(self, other):
        return self._word_name == other._word_name and \
               set(self._matching_defs) == set(other._matching_defs)


class SearchResult:
    def __init__(self, result_items: list):
        self._result_items = result_items

    def get_items(self):
        return self._result_items
