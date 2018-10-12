from vocabulary.app.tag.parent_catalog import ParentCatalog
from vocabulary.app.tag.show_tag import ShowTag


class ShowParent(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, ParentCatalog())
