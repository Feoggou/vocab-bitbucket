from vocabulary.tag.domain_catalog import CategCatalog
from vocabulary.reader.tag import TagReader


class CategoryReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, CategCatalog())
