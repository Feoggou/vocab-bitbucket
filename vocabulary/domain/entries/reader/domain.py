from vocabulary.app.tag.domain_catalog import DomainCatalog
from vocabulary.domain.entries.reader.tag import TagReader


class DomainReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, DomainCatalog())
