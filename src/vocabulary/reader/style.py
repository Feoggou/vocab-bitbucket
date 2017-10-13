from vocabulary.reader.line_list import LineListReader

from vocabulary.tag.style_catalog import StyleCatalog


class StyleReader(LineListReader):
    def __init__(self, msg):
        LineListReader.__init__(self, msg)

    @staticmethod
    def output_existing(valid_values: list):
        print("\nExisting items: ", ", ".join(valid_values))

    def read(self):
        catalog = StyleCatalog()
        existing_values = catalog.read()

        self.output_existing(existing_values)

        read_items = super().read()

        catalog.update_with(read_items)

        return read_items



