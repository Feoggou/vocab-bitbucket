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
        self.json_object["def_groups"] = [copy.deepcopy(word.def_group.__dict__)]

    def extract_idiom_groups(self, word: Word):
        self.json_object["idiom_groups"] = [copy.deepcopy(word.idiom_group.__dict__)]

    def fetch_result(self):
        return self.json_object
