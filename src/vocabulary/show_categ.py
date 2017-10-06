from vocabulary.tags_result import TagsResult
from vocabulary.categ_catalog import CategCatalog


class ShowCateg:
    def do(self):
        catalog = CategCatalog()
        tag_list = catalog.read()

        return TagsResult(tag_list)
