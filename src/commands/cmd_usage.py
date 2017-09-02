
from src.commands.cmd_search import SearchCommand
from src.search_in import SearchInExamples


class UsageCommand(SearchCommand):
    def __init__(self, word: str, options: dict=None):
        SearchCommand.__init__(self, word, options, SearchInExamples())
