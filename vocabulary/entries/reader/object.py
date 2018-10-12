from vocabulary.app.tag.object_catalog import ObjectCatalog
from vocabulary.entries.reader.tag import TagReader


class ObjectReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, ObjectCatalog())
