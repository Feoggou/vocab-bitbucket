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

from src.errors import CommandNotFoundError


class CommandParser:
    def parse(self, line: str) -> Command:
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

        items = line.split(":")
        cmd_name = items[0]
        obj = ""

        if len(items) > 1:
            obj = items[1].strip()
        # TODO: badly formatted command? e.g. no ":" or too many?

        if cmd_name not in COMMAND_MAP.keys():
            raise CommandNotFoundError(cmd_name)

        if len(obj):
            cmd = COMMAND_MAP[cmd_name](obj)
        else:
            cmd = COMMAND_MAP[cmd_name]()

        return cmd
