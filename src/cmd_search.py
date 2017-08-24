from src.command import Command


class SearchCommand(Command):
    def __init__(self, word: str):
        # TODO: word or expression
        self.word = word

    def enumerate_files(self):
        raise NotImplementedError()

    def read_file(self, file: str):
        raise NotImplementedError()

    def extract_word_forms(self):
        found_files = self.enumerate_files()

        for f in found_files:
            word = self.read_file(f)

            if self.word in word.word_forms:
                return set(word.word_forms)

    def search_files(self, word_forms: list):
        raise NotImplementedError()

    def execute(self):
        word_forms = self.extract_word_forms()
        results = self.search_files(word_forms)

        return results
