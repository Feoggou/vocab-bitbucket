from vocabulary.app.tag.object_catalog import ObjectCatalog
from vocabulary.app.tag.show_tag import ShowTag


# TODO: refactor & test
class ShowObjects(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, ObjectCatalog())
