
from ..commands.search import SearchCommand
from ..search.where import SearchInExamples


class UsageCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInExamples())
