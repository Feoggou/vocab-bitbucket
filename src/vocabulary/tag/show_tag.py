from vocabulary.tag.tags_result import TagsResult


class ShowTag:
    def _create_catalog(self):
        raise NotImplementedError()

    def do(self):
        catalog = self._create_catalog()
        tag_list = catalog.read()

        return TagsResult(tag_list)
