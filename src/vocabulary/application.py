from vocabulary.word.word import Word
from vocabulary.word.displayer import WordDisplayer

from vocabulary.search.result import SearchResult
from vocabulary.search.result_displayer import SearchResultDisplayer

from vocabulary.tag.tags_result import TagsResult
from vocabulary.tag.tags_result_displayer import TagsResultDisplayer

from vocabulary.command_parser import CommandParser


class Application:
    @staticmethod
    def _display(result):
        displayer = None

        if isinstance(result, Word):
            displayer = WordDisplayer(result)
        elif isinstance(result, SearchResult):
            displayer = SearchResultDisplayer(result)
        elif isinstance(result, TagsResult):
            displayer = TagsResultDisplayer(result)

        displayer()

    def process(self, input_text: str):
        cmd_object = CommandParser().parse(input_text)
        result = cmd_object.execute()

        if result is not None:
            self._display(result)
