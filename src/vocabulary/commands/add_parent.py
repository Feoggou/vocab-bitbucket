from ..command import Command

from vocabulary.parent_catalog import ParentCatalog

from vocabulary.errors import *


class HierarchyItem:
    def __init__(self, item: str):
        self.parent_hierarchy = item

    @property
    def last_parent(self):
        return self.parent_hierarchy.split("/")[-1]


class AddParentCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def _ensure_parent_not_in(self, items: list):
        parent = HierarchyItem(self.target).last_parent

        for cur_item in items:
            existing_parent = HierarchyItem(cur_item).last_parent
            if parent == existing_parent:
                raise ItemAlreadyExistsError(self.target)

    def execute(self):
        catalog = ParentCatalog()
        items = catalog._read()

        self._ensure_parent_not_in(items)

        items.append(self.target)
        items = sorted(items)

        catalog._update(items)

        return None
