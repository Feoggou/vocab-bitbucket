from src.commands.command import Command

from src.word import Word
from src.word_displayer import WordDisplayer
from src.search_result import SearchResult
from src.search_result_displayer import SearchResultDisplayer

from src.commands.command_parser import CommandParser


class Application:
    def interpret(self, input_text: str):
        return CommandParser().parse(input_text)

    def execute(self, cmd_object: Command):
        return cmd_object.execute()

    def display(self, result):
        displayer = None

        if isinstance(result, Word):
            displayer = WordDisplayer(result)
        elif isinstance(result, SearchResult):
            displayer = SearchResultDisplayer(result)

        displayer()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        result = self.execute(cmd_object)

        if result is not None:
            self.display(result)
