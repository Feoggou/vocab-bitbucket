from vocabulary.text_file import TextFile


class Catalog:
    def __init__(self, file_path: str):
        self.file = TextFile(file_path)

    def read(self):
        text = self.file.read()

        return [x for x in text.split("\n") if x is not ""]

    def update(self, new_items: list):
        text = "\n".join(new_items)

        self.file.write(text)
