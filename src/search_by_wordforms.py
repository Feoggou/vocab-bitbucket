from src.search_method import SearchMethod
from src.word_forms_extractor import WordFormsExtractor
from src.errors import *
from src.search_in import SearchIn


class SearchByWordForms(SearchMethod):
    def __init__(self, word_name: str, search_in: SearchIn):
        SearchMethod.__init__(self, word_name, search_in)
        self._word_forms = self._what_to_search_for(word_name)

    @staticmethod
    def _what_to_search_for(word_name: str):
        word_forms = WordFormsExtractor(word_name).extract()
        if word_forms is None:
            raise WordNotFoundError(word_name)

        return word_forms

    @staticmethod
    def _match_with(definition: str, word_form: str):
        if word_form not in definition:
            return None

        match_item = definition.replace(word_form, SearchByWordForms._colored(word_form))
        return match_item

    def match(self, definition: str):
        for form in self._word_forms:
            match_item = self._match_with(definition, form)
            if match_item is not None:
                return match_item

        return None

    def find_matches_in_groups(self, groups):
        matches = []

        new_matches = [self.match(group.definition) for group in groups]
        new_matches = [x for x in new_matches if x is not None]

        matches += new_matches

        return matches

    def find_matches_in_idiom_expression(self, groups):
        matches = [self.match(group.idiom) for group in groups]
        matches = [x for x in matches if x is not None]

        return matches
