
from ..commands.cmd_search import SearchCommand
from ..search.search_in import SearchInDefinition


class SearchDefinitionCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInDefinition())
