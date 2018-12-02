
from ..commands.search import SearchCommand

from vocabulary.app.search.where import SearchInExamples


# TODO: refactor
class UsageCommand(SearchCommand):
    def __init__(self, target: str="", opts: dict=None):
        SearchCommand.__init__(self, target, opts, SearchInExamples())
