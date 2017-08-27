

class ResultInWord:
    def __init__(self, word_name: str, matching_defs: list):
        self.word_name = word_name
        self.matching_defs = matching_defs

    def __eq__(self, other):
        return self.word_name == other.word_name and \
               set(self.matching_defs) == set(other.matching_defs)


class SearchResult:
    def __init__(self, result_items: list):
        self.result_items = result_items

    def get_items(self):
        return self.result_items
