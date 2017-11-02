from vocabulary.tag.subject_catalog import AppliesCatalog
from vocabulary.reader.tag import TagReader


class SubjectReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, AppliesCatalog())
