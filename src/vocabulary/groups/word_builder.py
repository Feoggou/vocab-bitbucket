from ..groups.word_info import WordInfo
from ..groups.derived_forms import DerivedForms
from vocabulary.groups.definition import Definition
from ..groups.idiom_group import IdiomGroup


# TODO: Add unit tests?
class WordBuilder:
    def build_info(self, json_object: dict):
        word_info = WordInfo(**json_object)
        return word_info

    def build_forms(self, json_object: dict):
        json_forms = json_object["derived_forms"]
        derived_forms = DerivedForms(**json_forms)
        return derived_forms

    def build_def_groups(self, json_object: dict):
        if "def_groups" not in json_object.keys():
            return None

        def_groups_json = json_object["def_groups"]
        def_groups = [Definition(**item) for item in def_groups_json]
        return def_groups

    def build_idiom_groups(self, json_object: dict):
        if "idiom_groups" not in json_object.keys():
            return None

        idiom_groups_json = json_object["idiom_groups"]
        idiom_groups = [IdiomGroup(**item) for item in idiom_groups_json]
        return idiom_groups
