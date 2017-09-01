

class SearchMethod:
    def __init__(self, word_name):
        self._word_name = word_name

    def find_matches_in_groups(self, groups):
        raise NotImplementedError()


class NoSearchMethod:
    pass
