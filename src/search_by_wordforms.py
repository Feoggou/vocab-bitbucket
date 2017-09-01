from src import config

from src.word_forms_extractor import WordFormsExtractor
from src.errors import *


class SearchByWordForms:
    def __init__(self, word_name: str):
        self._word_name = word_name

    def what_to_search_for(self):
        word_forms = WordFormsExtractor(self._word_name).extract()
        if word_forms is None:
            raise WordNotFoundError(self._word_name)

        return word_forms

    @staticmethod
    def _colored(text: str):
        return config.COLOR_BOLDRED + text + config.COLOR_RESET

    @staticmethod
    def _match(definition: str, word_form: str):
        if word_form not in definition:
            return None

        match_item = definition.replace(word_form, SearchByWordForms._colored(word_form))
        return match_item

    def find_matches_in_groups(self, word_forms: list, groups):
        matches = []

        for form in word_forms:
            new_matches = [self._match(group.definition, form) for group in groups]
            new_matches = [x for x in new_matches if x is not None]

            matches += new_matches

        return matches
