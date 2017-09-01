from src import config


class SearchMethod:
    def __init__(self, word_name):
        self._word_name = word_name

    # TODO: move to utilities
    @staticmethod
    def _colored(text: str):
        return config.COLOR_BOLDRED + text + config.COLOR_RESET

    def find_matches_in_groups(self, groups):
        raise NotImplementedError()


class NoSearchMethod:
    pass
