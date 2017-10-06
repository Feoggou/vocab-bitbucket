from vocabulary.tag.add_tag import AddTag

from vocabulary.tag.categ_catalog import CategCatalog
from vocabulary.errors import *


class AddCategTag(AddTag):
    def _create_catalog(self):
        return CategCatalog()

    def _ensure_tag_not_in(self, catalog_items: list):
        if self._new_tag in catalog_items:
            raise ItemAlreadyExistsError(self._new_tag)
