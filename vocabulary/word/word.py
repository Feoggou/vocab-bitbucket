from ..entries.metadata import Metadata
from ..entries.derived_forms import DerivedForms

from vocabulary import config

import copy
import os
import json


class Word:
    def __init__(self, root_word: str, metadata: Metadata=None, derived_forms: DerivedForms=None,
                 definitions: list=None, idioms: list=None):
        self.root_word = root_word
        self.metadata = metadata
        self.derived_forms = derived_forms
        self.definitions = definitions
        self.idioms = idioms

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)

    @property
    def word_name(self):
        return self.root_word

    def _to_json(self):
        return copy.deepcopy(vars(self))

    def _save_json(self, json_object):
        file_name = self.word_name + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def save(self):
        json_object = self._to_json()
        self._save_json(json_object)
