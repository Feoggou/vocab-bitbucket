from vocabulary.app.tag.parent_catalog import ParentCatalog
from vocabulary.entries.reader.tag import TagReader


class ParentReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, ParentCatalog())
