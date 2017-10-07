from vocabulary.tag.add_tag import AddTag

from vocabulary.tag.style_catalog import StyleCatalog
from vocabulary.errors import *


class AddStyleTag(AddTag):
    def _create_catalog(self):
        return StyleCatalog()

    def _ensure_tag_not_in(self, catalog_items: list):
        if self._new_tag in catalog_items:
            raise ItemAlreadyExistsError(self._new_tag)
