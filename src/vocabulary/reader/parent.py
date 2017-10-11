from vocabulary.reader.line_list import LineListReader

from vocabulary.tag.parent_catalog import ParentCatalog


# TODO: 1. what if catalog does not exist?
#       2. what if read nothing?

class ParentReader(LineListReader):
    def __init__(self, msg):
        LineListReader.__init__(self, msg)

    @staticmethod
    def output_existing(valid_values: list):
        print("\nExisting items: ", ", ".join(valid_values))

    def read(self):
        catalog = ParentCatalog()
        existing_values = catalog.read()

        self.output_existing(existing_values)

        read_items = super().read()

        catalog.update_with(read_items)

        return read_items



