from src.commands.command import Command
from src.word_loader import WordLoader
from src.search_result import SearchResult, FoundInWord

from src.word_matcher import DefContentMatcher
from src.word import Word
from src.word_forms_extractor import WordFormsExtractor

from src.errors import WordNotFoundError

from src import utilities


class SearchOptions:
    def __init__(self, gram: str=None, applies_to: str=None, categ: str=None, similar: str=None):
        self._gram = gram
        self._applies_to = applies_to
        self._categ = categ
        self._similar = similar

    @property
    def gram_value(self):
        return self._gram

    @property
    def applies_to(self):
        return self._applies_to

    @property
    def category(self):
        return self._categ

    @property
    def similar_word(self):
        return self._similar


class SearchCommand(Command):
    def __init__(self, word: str, options: dict=None):
        Command.__init__(self, word)
        # TODO: word or expression
        self.word = word
        self.results = []

        self._options = None
        if options is not None:
            self._options = SearchOptions(**options)

    @staticmethod
    def search_in_word(found_word: Word, word_forms: list):
        matches = DefContentMatcher(found_word, word_forms).find_matches()
        if len(matches) == 0:
            return None

        new_item = FoundInWord(found_word.root_word, matches)
        return new_item

    def search_files(self, word_forms: list) -> SearchResult:
        results = []

        for f in utilities.get_vocab_words():
            found_word = WordLoader().load(f)

            new_item = self.search_in_word(found_word, word_forms)
            if new_item is not None:
                results.append(new_item)

        return SearchResult(results)

    def execute(self):
        word_forms = WordFormsExtractor(self.word).extract()

        if word_forms is None:
            raise WordNotFoundError(self.word)

        search_result = self.search_files(word_forms)

        return search_result
