from vocabulary.app.tag.parent_catalog import ParentCatalog
from vocabulary.domain.entries.reader.tag import TagReader


# TODO: refactor & test
class ParentReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, ParentCatalog())
