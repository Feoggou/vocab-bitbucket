from vocabulary.tag.applies_catalog import AppliesCatalog
from vocabulary.reader.tag import TagReader


class AppliesReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, AppliesCatalog())
