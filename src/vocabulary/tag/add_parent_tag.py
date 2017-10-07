from vocabulary.tag.add_tag import AddTag

from vocabulary.tag.parent_catalog import ParentCatalog, HierarchyItem
from vocabulary.errors import *


class AddParentTag(AddTag):
    def _create_catalog(self):
        return ParentCatalog()

    def _ensure_tag_not_in(self, catalog_items: list):
        parent = HierarchyItem(self._new_tag).last_parent

        for cur_item in catalog_items:
            existing_parent = HierarchyItem(cur_item).last_parent
            if parent == existing_parent:
                raise ItemAlreadyExistsError(self._new_tag)
