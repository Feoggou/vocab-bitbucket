from src.commands.command import Command
from src.word_loader import WordLoader
from src.search_result import SearchResult

from src.word_matcher import WordMatcher
from src.word_forms_extractor import WordFormsExtractor

from src.word_not_found import WordNotFoundError

from src import utilities


class SearchCommand(Command):
    def __init__(self, word: str):
        # TODO: word or expression
        self.word = word

    def search_files(self, word_forms: list) -> SearchResult:
        results = []

        for f in utilities.get_vocab_words():
            found_word = WordLoader().load(f)

            matches = WordMatcher(found_word, word_forms).find_matches()
            if len(matches):
                results += matches

        return SearchResult(results)

    def execute(self):
        word_forms = WordFormsExtractor(self.word).extract()

        if word_forms is None:
            raise WordNotFoundError(self.word)

        search_result = self.search_files(word_forms)

        return search_result
