from .word.word import Word
from .word.word_displayer import WordDisplayer

from .search.search_result import SearchResult
from .search.search_result_displayer import SearchResultDisplayer

from .commands.command_parser import CommandParser


class Application:
    @staticmethod
    def _display(result):
        displayer = None

        if isinstance(result, Word):
            displayer = WordDisplayer(result)
        elif isinstance(result, SearchResult):
            displayer = SearchResultDisplayer(result)

        displayer()

    def process(self, input_text: str):
        cmd_object = CommandParser().parse(input_text)
        result = cmd_object.execute()

        if result is not None:
            self._display(result)
