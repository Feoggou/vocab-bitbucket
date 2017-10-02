

class ParentCatalog:
    def _read_catalog(self):
        raise NotImplementedError()

    def _update_catalog(self, new_items: list):
        raise NotImplementedError()

    def rename_item(self, old_name: str, new_name: str):
        items = self._read_catalog()

        new_items = [x if x != old_name else new_name for x in items]

        self._update_catalog(new_items)
