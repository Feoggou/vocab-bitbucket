from vocabulary.app.tag.style_catalog import StyleCatalog
from vocabulary.domain.entries.reader.tag import TagReader


# TODO: refactor & test
class StyleReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, StyleCatalog())
