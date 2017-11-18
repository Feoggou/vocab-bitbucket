
from ..commands.search import SearchCommand
from ..search.where import SearchInSense


class SearchSenseCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInSense())
