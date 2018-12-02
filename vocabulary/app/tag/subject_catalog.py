import os

from vocabulary.app.tag.catalog import Catalog

from vocabulary.utils import config


# TODO: refactor & test
class SubjectCatalog(Catalog):
    def __init__(self):
        file_path = os.path.join(config.OUTPUT_JSON_DIR, ".subject")
        Catalog.__init__(self, file_path)
