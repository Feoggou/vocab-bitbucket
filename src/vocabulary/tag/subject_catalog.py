import os

from vocabulary.tag.catalog import Catalog

from vocabulary import config


class AppliesCatalog(Catalog):
    def __init__(self):
        file_path = os.path.join(config.OUTPUT_JSON_DIR, ".applies")
        Catalog.__init__(self, file_path)
