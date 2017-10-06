from vocabulary.text_file import TextFile


class Catalog:
    def __init__(self, file_path: str):
        self._file = TextFile(file_path)

    def _safe_read(self):
        try:
            text = self._file.read()
        except FileNotFoundError:
            return ""

        return text

    def read(self):
        text = self._safe_read()

        return [x for x in text.split("\n") if x is not ""]

    def update(self, new_items: list):
        text = "\n".join(new_items)

        self._file.write(text)
