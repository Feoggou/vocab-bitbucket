from ..commands.command import Command

from ..commands.cmd_new_bare import NewBareCommand
from ..commands.cmd_add_def import AddDefCommand
from ..commands.cmd_add_idioms import AddIdiomsCommand

from ..commands.cmd_add_categ import AddCategCommand
from ..commands.cmd_add_similar import AddSimilarCommand
from ..commands.cmd_add_applies import AddAppliesCommand

from ..commands.cmd_search_definition import SearchDefinitionCommand
from ..commands.cmd_usage import UsageCommand

from ..commands.cmd_show_categ import ShowCategCommand
from ..commands.cmd_show_similar import ShowSimilarCommand
from ..commands.cmd_show_applies import ShowAppliesCommand

from ..commands.cmd_display import DisplayCommand
from ..commands.cmd_help import HelpCommand
from ..commands.cmd_quit import QuitCommand
from ..commands.cmd_list import ListCommand

from ..commands.cmd_vim import VimCommand

from ..errors import CommandNotFoundError, BadlyFormattedCommand

from ..commands.line_parser import LineParser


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
            "list": ListCommand,
            "quit": QuitCommand,
            "exit": QuitCommand,
            "vim": VimCommand,
        }

        line = LineParser(text_line)

        if line.have_too_many_colons():
            raise BadlyFormattedCommand(msg="Too many colons")

        cmd_name = line.get_command_name()
        target = line.get_object_name()
        options = line.get_options()

        if cmd_name not in COMMAND_MAP.keys():
            raise CommandNotFoundError(cmd_name)

        # TODO: what if we don't provide a target to a command that requires one, or inverse?
        cmd = COMMAND_MAP[cmd_name](target=target, opts=options)

        return cmd
