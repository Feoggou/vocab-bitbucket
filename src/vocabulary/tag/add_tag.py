

# TODO: consider a ctor with "self, tag: str, cat: Catalog" - the latter, for testing purposes, can use NullCatalog
class AddTag:
    def __init__(self, tag: str):
        self._new_tag = tag

    def _create_catalog(self):
        raise NotImplementedError()

    def _ensure_tag_not_in(self, catalog_items: list):
        raise NotImplementedError()

    def do(self):
        catalog = self._create_catalog()
        items = catalog.read()

        self._ensure_tag_not_in(items)

        items.append(self._new_tag)
        items = sorted(items)

        catalog.update(items)
