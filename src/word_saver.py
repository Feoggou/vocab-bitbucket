from src.word import Word


class WordSaver:
    def extract_json(self, word: Word):
        raise NotImplementedError()

    def save_file(self, json_object: dict):
        raise NotImplementedError()

    def save(self, word: Word):
        json_object = self.extract_json(word)
        self.save_file(json_object)
