import os

from vocabulary.text_file import TextFile
from vocabulary import config


class Catalog:
    def __init__(self, file_path: str):
        self.file = TextFile(file_path)

    def _read(self):
        text = self.file.read()

        return [x for x in text.split("\n") if x is not ""]

    def _update(self, new_items: list):
        text = "\n".join(new_items)

        self.file.write(text)


class ParentCatalog(Catalog):
    def __init__(self):
        # TODO: unit test ---- make sure ParentCatalog opens '.parent' file
        file_path = os.path.join(config.OUTPUT_JSON_DIR, ".parent")
        Catalog.__init__(self, file_path)

    def rename_item(self, old_name: str, new_name: str):
        items = self._read()

        new_items = [x if x != old_name else new_name for x in items]

        self._update(new_items)
