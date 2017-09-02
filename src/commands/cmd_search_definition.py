
from src.commands.cmd_search import SearchCommand
from src.search_in import SearchInDefinition


class SearchDefinitionCommand(SearchCommand):
    def __init__(self, obj: str="", opts: dict=None):
        SearchCommand.__init__(self, obj, opts, SearchInDefinition())
