from ..entries.metadata import Metadata
from ..entries.derived_forms import DerivedForms
from vocabulary.entries.definition import Definition
from ..entries.idiom import Idiom


# TODO: move each method to its specific class
# TODO: Add unit tests?
class WordBuilder:
    def build_metadata(self, json_object: dict):
        json_meta = json_object["metadata"]
        metadata = Metadata(**json_meta)
        return metadata

    def build_forms(self, json_object: dict):
        json_forms = json_object["derived_forms"]
        derived_forms = DerivedForms(**json_forms)
        return derived_forms

    def build_definitions(self, json_object: dict):
        if "definitions" not in json_object.keys():
            return None

        definitions_json = json_object["definitions"]
        definitions = [Definition(**item) for item in definitions_json]
        return definitions

    def build_idioms(self, json_object: dict):
        if "idioms" not in json_object.keys():
            return None

        idioms_json = json_object["idioms"]
        idioms = [Idiom(**item) for item in idioms_json]
        return idioms
