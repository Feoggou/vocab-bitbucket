from src.word_info import WordInfo
from src.reader import Reader


class WordReader(Reader):

    def read(self):
        word_info = WordInfo()

        for attr in word_info.__dict__.keys():
            self.read_attribute(word_info, attr)

        return word_info

    def read_attribute(self, word_info: WordInfo, attr: str):
        reader = word_info.create_reader(attr)
        value = reader.read()

        setattr(word_info, attr, value)
