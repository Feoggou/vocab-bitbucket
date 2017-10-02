from vocabulary.text_file import TextFile


class ParentCatalog:
    def _read_catalog(self):
        file = TextFile()

        text = file.read()

        return [x for x in text.split("\n") if x is not ""]

    def _update_catalog(self, new_items: list):
        file = TextFile()

        text = "\n".join(new_items)

        file.write(text)

    def rename_item(self, old_name: str, new_name: str):
        items = self._read_catalog()

        new_items = [x if x != old_name else new_name for x in items]

        self._update_catalog(new_items)
