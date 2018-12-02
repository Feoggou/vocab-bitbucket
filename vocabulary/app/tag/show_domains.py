from vocabulary.app.tag.domain_catalog import DomainCatalog
from vocabulary.app.tag.show_tag import ShowTag


# TODO: refactor & test
class ShowDomains(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, DomainCatalog())
