from vocabulary.app.tag.subject_catalog import SubjectCatalog
from vocabulary.domain.entries.reader.tag import TagReader


class SubjectReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, SubjectCatalog())
