from vocabulary.categ_catalog import CategCatalog
from vocabulary.show_tag import ShowTag


class ShowCateg(ShowTag):
    def _create_catalog(self):
        return CategCatalog()
