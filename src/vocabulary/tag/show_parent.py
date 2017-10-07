from vocabulary.tag.parent_catalog import ParentCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowParent(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, ParentCatalog())
