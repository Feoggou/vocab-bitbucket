from vocabulary.tag.parent_catalog import ParentCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowParent(ShowTag):
    def _create_catalog(self):
        return ParentCatalog()
