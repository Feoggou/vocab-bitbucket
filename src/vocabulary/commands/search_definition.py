
from ..commands.search import SearchCommand
from ..search.where import SearchInDefinition


class SearchDefinitionCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInDefinition())
