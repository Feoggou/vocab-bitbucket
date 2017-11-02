from vocabulary.tag.object_catalog import ObjectCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowObjects(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, ObjectCatalog())
