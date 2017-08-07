from src.word import Word


class WordLoader:

    def read_file(self, word_name: str):
        raise NotImplementedError()

    def build(self, json_object: dict) -> Word:
        raise NotImplementedError()

    def load(self, word_name: str):
        json_object = self.read_file(word_name)
        word = self.build(json_object)

        return word
