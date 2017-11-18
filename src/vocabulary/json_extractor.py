import copy

from .word.word import Word


# TODO: REVIEW
# TODO: use "metadata" the same as you use derived forms or definitions.
# TODO: Also, could put extractor methods in specific classes.
class JsonExtractor:
    def __init__(self, word: Word):
        self._json_object = {"root_word": word.word_name}
        self._word = word

    def extract_metadata(self):
        self._json_object.update(self._word.metadata.__dict__)

    def extract_forms(self):
        # TODO: try "{}.update"
        self._json_object["derived_forms"] = copy.deepcopy(self._word.derived_forms.__dict__)

    def extract_definitions(self):
        if self._word.definitions is not None:
            self._json_object["definitions"] = [copy.deepcopy(x.__dict__) for x in self._word.definitions]

    def extract_idioms(self):
        if self._word.idioms is not None:
            self._json_object["idioms"] = [copy.deepcopy(x.__dict__) for x in self._word.idioms]

    def fetch_result(self):
        return self._json_object
