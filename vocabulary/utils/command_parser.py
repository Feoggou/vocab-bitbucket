from vocabulary.utils.errors import CommandNotFoundError, BadlyFormattedCommand

from vocabulary.commands.command import Command

from vocabulary.commands.new_bare import NewBareCommand
from vocabulary.commands.add_definition import AddDefinitionCommand
from vocabulary.commands.add_idioms import AddIdiomCommand

from vocabulary.commands.add_domain import AddDomainCommand
from vocabulary.commands.add_style import AddStyleCommand
from vocabulary.commands.add_object import AddObjectCommand
from vocabulary.commands.add_parent import AddParentCommand
from vocabulary.commands.add_subject import AddSubjectCommand

from vocabulary.commands.search_explanation import SearchExplanationCommand
from vocabulary.commands.usage import UsageCommand

from vocabulary.commands.show_domains import ShowDomainsCommand
from vocabulary.commands.show_styles import ShowStylesCommand
from vocabulary.commands.show_parents import ShowParentCommand
from vocabulary.commands.show_subjects import ShowSubjectsCommand
from vocabulary.commands.show_objects import ShowObjectsCommand

from vocabulary.commands.rename_parent import RenameParentCommand

from vocabulary.commands.display import DisplayCommand
from vocabulary.commands.help import HelpCommand
from vocabulary.commands.quit import QuitCommand
from vocabulary.commands.list import ListCommand

from vocabulary.commands.vim import VimCommand
from vocabulary.commands.line_parser import LineParser


class CommandParser:

    def parse(self, text_line: str) -> Command:
        COMMAND_MAP = {
            "add": NewBareCommand,
            "add def": AddDefinitionCommand,
            "add idiom": AddIdiomCommand,
            "add domain": AddDomainCommand,
            "add style": AddStyleCommand,
            "add object": AddObjectCommand,
            "add parent": AddParentCommand,
            "add subject": AddSubjectCommand,
            "search": SearchExplanationCommand,
            "usage": UsageCommand,
            "show domains": ShowDomainsCommand,
            "show styles": ShowStylesCommand,
            "show parents": ShowParentCommand,
            "show subjects": ShowSubjectsCommand,
            "show objects": ShowObjectsCommand,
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
