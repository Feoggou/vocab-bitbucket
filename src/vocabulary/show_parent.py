from vocabulary.tags_result import TagsResult
from vocabulary.parent_catalog import ParentCatalog


class ShowParent:
    def do(self):
        catalog = ParentCatalog()
        tag_list = catalog.read()

        return TagsResult(tag_list)
