from vocabulary.word.word import Word
from vocabulary.word.displayer import WordDisplayer

from vocabulary.search.result import SearchResult
from vocabulary.search.result_displayer import SearchResultDisplayer

from vocabulary.command_parser import CommandParser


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
