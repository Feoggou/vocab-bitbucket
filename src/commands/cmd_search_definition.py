
from src.commands.cmd_search import SearchCommand
from src.search_in import SearchInDefinition


class SearchDefinitionCommand(SearchCommand):
    def __init__(self, word: str, options: dict=None):
        SearchCommand.__init__(self, word, options, SearchInDefinition())
