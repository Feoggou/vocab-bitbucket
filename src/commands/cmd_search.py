from src.commands.command import Command
from src.word_loader import WordLoader
from src.search_result import SearchResult, ResultInWord

from src.word_matcher import WordMatcher
from src.word import Word
from src.word_forms_extractor import WordFormsExtractor

from src.errors import WordNotFoundError

from src import utilities


class Options:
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
    def __init__(self, word: str, options: Options=None):
        Command.__init__(self, word)
        # TODO: word or expression
        self.word = word
        self._options = options
        self.results = []

    def search_in_word(self, found_word: Word, word_forms: list):
        matches = WordMatcher(found_word, word_forms).find_matches()
        if len(matches):
            new_item = ResultInWord(found_word.root_word, matches)
            self.results.append(new_item)

    def search_files(self, word_forms: list) -> SearchResult:
        self.results = []

        for f in utilities.get_vocab_words():
            found_word = WordLoader().load(f)

            self.search_in_word(found_word, word_forms)

        return SearchResult(self.results)

    def execute(self):
        word_forms = WordFormsExtractor(self.word).extract()

        if word_forms is None:
            raise WordNotFoundError(self.word)

        search_result = self.search_files(word_forms)

        return search_result
