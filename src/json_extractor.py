import copy

from src.word import Word


class JsonExtractor:
    def __init__(self, word: Word):
        self.json_object = {"root_word": word.root_word}
        self.word = word

    def extract_info(self):
        self.json_object.update(self.word.word_info.__dict__)

    def extract_forms(self):
        # TODO: try "{}.update"
        self.json_object["word_forms"] = copy.deepcopy(self.word.word_forms.__dict__)

    def extract_def_groups(self):
        # TODO: rename "word.def_group" -> "word.def_groups"
        if self.word.def_group is not None:
            self.json_object["def_groups"] = [copy.deepcopy(x.__dict__) for x in self.word.def_group]

    def extract_idiom_groups(self):
        if self.word.idiom_group is not None:
            self.json_object["idiom_groups"] = [copy.deepcopy(x.__dict__) for x in self.word.idiom_group]

    def fetch_result(self):
        return self.json_object
