from src.commands.command import Command

from src.commands.cmd_new_def import NewDefCommand
from src.commands.cmd_new_idiom import NewIdiomCommand
from src.commands.cmd_new_bare import NewBareCommand
from src.commands.cmd_add_def import AddDefCommand
from src.commands.cmd_add_idioms import AddIdiomsCommand

from src.commands.cmd_add_categ import AddCategCommand
from src.commands.cmd_add_similar import AddSimilarCommand
from src.commands.cmd_add_applies import AddAppliesCommand

from src.commands.cmd_search import SearchCommand

from src.commands.cmd_show_categ import ShowCategCommand
from src.commands.cmd_show_similar import ShowSimilarCommand
from src.commands.cmd_show_applies import ShowAppliesCommand

from src.commands.cmd_display import DisplayCommand
from src.commands.cmd_help import HelpCommand

from src.word import Word
from src.word_displayer import WordDisplayer
from src.search_result import SearchResult
from src.search_result_displayer import SearchResultDisplayer

from src.invalid_command import InvalidCommandError


class Application:
    def interpret(self, input_text: str):
        cmd_name = input_text.split(":")[0].strip()
        word_name = input_text.split(":")[1].strip()

        COMMAND_MAP = {
            "new": NewBareCommand,
            "new def": NewDefCommand,
            "new idiom": NewIdiomCommand,
            "add def": AddDefCommand,
            "add idiom": AddIdiomsCommand,
            "add categ": AddCategCommand,
            "add similar": AddSimilarCommand,
            "add applies": AddAppliesCommand,
            "search": SearchCommand,
            "show categ": ShowCategCommand,
            "show similar": ShowSimilarCommand,
            "show applies": ShowAppliesCommand,
            "display": DisplayCommand,
            "help": HelpCommand
        }

        if cmd_name not in COMMAND_MAP.keys():
            raise InvalidCommandError(cmd_name)

        return COMMAND_MAP[cmd_name](word_name) if len(word_name) else COMMAND_MAP[cmd_name]()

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
