from vocabulary.commands.command import Command

from vocabulary.tag.parent_catalog import ParentCatalog
from vocabulary.word.word_repository import WordRepository

from vocabulary.commands.rename_parser import RenameCommandParser


class RenameParentCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        parser = RenameCommandParser()

        old, new = parser.parse_expression(self.target)

        catalog = ParentCatalog()
        catalog.rename_item(old, new)

        repository = WordRepository()
        repository.rename_tag("parents", old, new)
