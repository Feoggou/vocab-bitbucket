
from ..commands.search import SearchCommand
from ..search.where import SearchInExplanations


class SearchExplanationCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInExplanations())
