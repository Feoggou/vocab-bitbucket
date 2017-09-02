from src.commands.command import Command

from src.commands.cmd_new_bare import NewBareCommand
from src.commands.cmd_add_def import AddDefCommand
from src.commands.cmd_add_idioms import AddIdiomsCommand

from src.commands.cmd_add_categ import AddCategCommand
from src.commands.cmd_add_similar import AddSimilarCommand
from src.commands.cmd_add_applies import AddAppliesCommand

from src.commands.cmd_search_definition import SearchDefinitionCommand
from src.commands.cmd_usage import UsageCommand

from src.commands.cmd_show_categ import ShowCategCommand
from src.commands.cmd_show_similar import ShowSimilarCommand
from src.commands.cmd_show_applies import ShowAppliesCommand

from src.commands.cmd_display import DisplayCommand
from src.commands.cmd_help import HelpCommand
from src.commands.cmd_quit import QuitCommand

from src.errors import CommandNotFoundError, BadlyFormattedCommand

from src.commands.line_parser import LineParser


class CommandParser:

    def parse(self, text_line: str) -> Command:
        COMMAND_MAP = {
            "add": NewBareCommand,
            "add def": AddDefCommand,
            "add idiom": AddIdiomsCommand,
            "add categ": AddCategCommand,
            "add similar": AddSimilarCommand,
            "add applies": AddAppliesCommand,
            "search": SearchDefinitionCommand,
            "usage": UsageCommand,
            "show categ": ShowCategCommand,
            "show similar": ShowSimilarCommand,
            "show applies": ShowAppliesCommand,
            "display": DisplayCommand,
            "help": HelpCommand,
            "quit": QuitCommand,
            "exit": QuitCommand,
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
