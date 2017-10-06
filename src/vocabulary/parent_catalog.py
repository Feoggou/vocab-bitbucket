import os

from vocabulary.catalog import Catalog

from vocabulary import config


class ParentCatalog(Catalog):
    def __init__(self):
        # TODO: unit test ---- make sure ParentCatalog opens '.parent' file
        file_path = os.path.join(config.OUTPUT_JSON_DIR, ".parent")
        Catalog.__init__(self, file_path)

    def rename_item(self, old_name: str, new_name: str):
        items = self.read()

        new_items = [x if x != old_name else new_name for x in items]

        self.update(new_items)
