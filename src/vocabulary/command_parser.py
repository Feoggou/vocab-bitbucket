from .errors import CommandNotFoundError, BadlyFormattedCommand

from .command import Command

from .commands.new_bare import NewBareCommand
from .commands.add_def import AddDefCommand
from .commands.add_idioms import AddIdiomsCommand

from .commands.add_categ import AddCategCommand
from .commands.add_parent import AddParentCommand
from .commands.add_applies import AddAppliesCommand

from .commands.search_definition import SearchDefinitionCommand
from .commands.usage import UsageCommand

from .commands.show_categ import ShowCategCommand
from .commands.show_parent import ShowParentCommand
from .commands.show_applies import ShowAppliesCommand

from .commands.rename_parent import RenameParentCommand

from .commands.display import DisplayCommand
from .commands.help import HelpCommand
from .commands.quit import QuitCommand
from .commands.list import ListCommand

from .commands.vim import VimCommand
from .commands.line_parser import LineParser


class CommandParser:

    def parse(self, text_line: str) -> Command:
        COMMAND_MAP = {
            "add": NewBareCommand,
            "add def": AddDefCommand,
            "add idiom": AddIdiomsCommand,
            "add categ": AddCategCommand,
            "add parent": AddParentCommand,
            "add applies": AddAppliesCommand,
            "search": SearchDefinitionCommand,
            "usage": UsageCommand,
            "show categ": ShowCategCommand,
            "show parents": ShowParentCommand,
            "show applies": ShowAppliesCommand,
            "rename parent": RenameParentCommand,
            "display": DisplayCommand,
            "print": DisplayCommand,
            "p": DisplayCommand,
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
