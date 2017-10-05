from ..command import Command

from vocabulary.parent_catalog import ParentCatalog

from vocabulary.errors import *


class AddParentCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        catalog = ParentCatalog()
        items = catalog._read()

        parent = self.target.split("/")[-1]
        for hierarchy_item in items:
            existing_parent = hierarchy_item.split("/")[-1]
            if parent == existing_parent:
                raise ItemAlreadyExistsError(self.target)

        items.append(self.target)
        items = sorted(items)

        if len(items) > len(set(items)):
            raise ItemAlreadyExistsError(self.target)

        catalog._update(items)

        return None
