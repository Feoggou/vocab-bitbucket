from src.word import Word


class WordExtractor:
    def extract_info(self, word: Word):
        raise NotImplementedError()

    def extract_forms(self, word: Word):
        raise NotImplementedError()

    def extract_def_groups(self, word: Word):
        raise NotImplementedError()

    def extract_idiom_groups(self, word: Word):
        raise NotImplementedError()

    def fetch_result(self):
        raise NotImplementedError()
