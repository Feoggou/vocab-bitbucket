from vocabulary.tag.subject_catalog import SubjectCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowSubjects(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, SubjectCatalog())
