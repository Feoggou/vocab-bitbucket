from vocabulary.tag.domain_catalog import CategCatalog
from vocabulary.reader.tag import TagReader


class DomainReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, CategCatalog())
