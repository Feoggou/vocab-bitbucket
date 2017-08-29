from src.commands.command import Command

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
from src.commands.cmd_quit import QuitCommand

from src.errors import CommandNotFoundError, BadlyFormattedCommand


class LineParser:
    def __init__(self, line: str):
        self._items = line.split(":")

    def have_too_many_colons(self) -> bool:
        return len(self._items) > 2

    def _have_item_object(self) -> bool:
        return len(self._items) > 1

    def _get_item(self, index: int):
        return self._items[index].strip()

    def get_command_name(self) -> str:
        return CommandWithOptionsParser(self._items[0]).get_command_name()

    def get_options(self):
        return CommandWithOptionsParser(self._items[0]).get_options()

    def get_object_name(self) -> str:
        if self._have_item_object():
            return self._get_item(1)

        return ""


class CommandWithOptionsParser:
    def __init__(self, line: str):
        self._cmd_with_options = line.split(" ")

    def get_command_name(self) -> str:
        cmd_name = self._cmd_with_options[0]

        return cmd_name

    def get_options(self):
        if len(self._cmd_with_options) > 1:
            option = self._cmd_with_options[1].split("=")
            return {option[0]: option[1]}

        return None


class CommandParser:

    def parse(self, text_line: str) -> Command:
        COMMAND_MAP = {
            "add": NewBareCommand,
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
            "help": HelpCommand,
            "quit": QuitCommand,
        }

        line = LineParser(text_line)

        if line.have_too_many_colons():
            raise BadlyFormattedCommand(msg="Too many colons")

        cmd_name = line.get_command_name()
        obj = line.get_object_name()
        options = line.get_options()

        if cmd_name not in COMMAND_MAP.keys():
            raise CommandNotFoundError(cmd_name)

        # TODO: what if we don't provide an object to a command that requires one, or inverse?
        if len(obj):
            if options is not None:
                cmd = COMMAND_MAP[cmd_name](obj, options)
            else:
                cmd = COMMAND_MAP[cmd_name](obj)
        else:
            cmd = COMMAND_MAP[cmd_name]()

        return cmd
