from src import config


class SearchMethod:
    def __init__(self, what):
        self._what = what

    def match(self, definition: str):
        raise NotImplementedError()

    @property
    def what(self):
        return self._what

    # TODO: move to utilities
    @staticmethod
    def _colored(text: str):
        return config.COLOR_BOLDRED + text + config.COLOR_RESET

    def find_matches_in_groups(self, groups):
        raise NotImplementedError()


class NoSearchMethod(SearchMethod):
    def find_matches_in_groups(self, groups):
        return None

    def match(self, definition: str):
        return None
