from vocabulary.command import Command
from vocabulary.errors import *

from vocabulary.categ_catalog import CategCatalog


class AddCategCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def _ensure_item_not_in(self, items: list):
        if self.target in items:
            raise ItemAlreadyExistsError(self.target)

    def execute(self):
        catalog = CategCatalog()
        items = catalog.read()

        self._ensure_item_not_in(items)

        items.append(self.target)
        items = sorted(items)

        catalog.update(items)

        return None
