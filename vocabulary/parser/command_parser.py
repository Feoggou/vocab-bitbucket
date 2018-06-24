from vocabulary.utils.errors import CommandNotFoundError, BadlyFormattedCommand

from vocabulary.commands import *
from vocabulary.parser.command_attributes_extractor import CommandAttributesExtractor


class CommandParser:
    """ Class Kind: UseCase / Entity
        Critical Business Rule: Can't have a CLI for this application without a Command Parser
        But... it feels more like Application Specific, rather than Business specific.

        Responsibility: Construct a Command object, based on the input text.

    """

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

    def parse(self, text_line: str) -> Command:
        extractor = CommandAttributesExtractor(text_line)

        if extractor.line_has_too_many_colons():
            raise BadlyFormattedCommand(msg="Too many colons")

        extractor.parse()

        cmd_name = extractor.command
        target = extractor.target_name
        options = extractor.options

        if cmd_name not in self.COMMAND_MAP.keys():
            raise CommandNotFoundError(cmd_name)

        # NOTE: if we don't provide a target to a command that requires one, or inverse, then that will be set to empty.
        cmd = self.COMMAND_MAP[cmd_name](target=target, opts=options)

        return cmd
