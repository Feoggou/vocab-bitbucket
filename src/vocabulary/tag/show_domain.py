from vocabulary.tag.domain_catalog import DomainCatalog
from vocabulary.tag.show_tag import ShowTag


class ShowDomain(ShowTag):
    def _create_catalog(self):
        return DomainCatalog()
