from vocabulary.text_file import TextFile


class Catalog:
    def _read(self):
        file = TextFile()

        text = file.read()

        return [x for x in text.split("\n") if x is not ""]

    def _update(self, new_items: list):
        file = TextFile()

        text = "\n".join(new_items)

        file.write(text)


class ParentCatalog(Catalog):
    def rename_item(self, old_name: str, new_name: str):
        items = self._read()

        new_items = [x if x != old_name else new_name for x in items]

        self._update(new_items)
