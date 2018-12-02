from vocabulary.app.tag.subject_catalog import SubjectCatalog
from vocabulary.domain.entries.reader.tag import TagReader


# TODO: refactor & test
class SubjectReader(TagReader):
    def __init__(self, msg):
        TagReader.__init__(self, msg, SubjectCatalog())
