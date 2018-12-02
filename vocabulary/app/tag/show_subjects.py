from vocabulary.app.tag.subject_catalog import SubjectCatalog
from vocabulary.app.tag.show_tag import ShowTag


# TODO: refactor & test
class ShowSubjects(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, SubjectCatalog())
