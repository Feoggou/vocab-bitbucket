from .command import Command
from .rename_parser import RenameCommandParser

from vocabulary.app.tag.parent_catalog import ParentCatalog
from vocabulary.app.word.word_repository import WordRepository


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
