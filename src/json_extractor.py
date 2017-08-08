import copy

from src.word import Word


class JsonExtractor:
    def __init__(self):
        self.json_object = None

    def extract_info(self, word: Word):
        self.json_object = copy.deepcopy(word.word_info.__dict__)

    def extract_forms(self, word: Word):
        # TODO: try "{}.update"
        self.json_object["word_forms"] = copy.deepcopy(word.word_forms.__dict__)

    def extract_def_groups(self, word: Word):
        # TODO: rename "word.def_group" -> "word.def_groups"
        if word.def_group is not None:
            self.json_object["def_groups"] = [copy.deepcopy(x.__dict__) for x in word.def_group]

    def extract_idiom_groups(self, word: Word):
        if word.idiom_group is not None:
            self.json_object["idiom_groups"] = [copy.deepcopy(x.__dict__) for x in word.idiom_group]

    def fetch_result(self):
        return self.json_object
