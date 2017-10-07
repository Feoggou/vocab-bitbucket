from vocabulary.tag.style_catalog import StyleCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowStyles(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, StyleCatalog())
