from vocabulary.app.tag.style_catalog import StyleCatalog
from vocabulary.app.tag.show_tag import ShowTag


# TODO: refactor & test
class ShowStyles(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, StyleCatalog())
