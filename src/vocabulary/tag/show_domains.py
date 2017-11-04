from vocabulary.tag.domain_catalog import DomainCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowDomains(ShowTag):
    def __init__(self):
        ShowTag.__init__(self, DomainCatalog())
