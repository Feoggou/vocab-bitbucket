from vocabulary.tag.add_basic_tag import AddBasicTag

from vocabulary.tag.domain_catalog import CategCatalog
from vocabulary.errors import *


class AddDomainTag(AddBasicTag):
    def __init__(self, tag: str):
        AddBasicTag.__init__(self, tag, CategCatalog())

    def _ensure_tag_not_in(self, catalog_items: list):
        if self._new_tag in catalog_items:
            raise ItemAlreadyExistsError(self._new_tag)
