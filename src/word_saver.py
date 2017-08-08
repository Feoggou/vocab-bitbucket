from src.word import Word
from src.json_extractor import WordExtractor


class WordSaver:
    def extract_json(self, word: Word) -> dict:
        extractor = WordExtractor()

        extractor.extract_info(word)
        extractor.extract_forms(word)
        extractor.extract_def_groups(word)
        extractor.extract_idiom_groups(word)

        return extractor.fetch_result()

    def save_file(self, json_object: dict):
        raise NotImplementedError()

    def save(self, word: Word):
        json_object = self.extract_json(word)
        self.save_file(json_object)
