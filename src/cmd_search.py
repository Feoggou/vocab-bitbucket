from src.command import Command


class SearchCommand(Command):
    def extract_word_forms(self):
        raise NotImplementedError()

    def search_files(self, word_forms: list):
        raise NotImplementedError()

    def execute(self):
        word_forms = self.extract_word_forms()
        results = self.search_files(word_forms)

        return results
