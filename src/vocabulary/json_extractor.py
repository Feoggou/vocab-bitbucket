import copy

from .word.word import Word


# TODO: REVIEW
class JsonExtractor:
    def __init__(self, word: Word):
        self._json_object = {"root_word": word.word_name}
        self._word = word

    def extract_info(self):
        self._json_object.update(self._word.word_info.__dict__)

    def extract_forms(self):
        # TODO: try "{}.update"
        self._json_object["derived_forms"] = copy.deepcopy(self._word.derived_forms.__dict__)

    def extract_definitions(self):
        if self._word.definitions is not None:
            self._json_object["definitions"] = [copy.deepcopy(x.__dict__) for x in self._word.definitions]

    def extract_idiom_groups(self):
        if self._word.idiom_groups is not None:
            self._json_object["idiom_groups"] = [copy.deepcopy(x.__dict__) for x in self._word.idiom_groups]

    def fetch_result(self):
        return self._json_object
