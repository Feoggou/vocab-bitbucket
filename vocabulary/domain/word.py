from vocabulary.domain.entries.metadata import Metadata
from vocabulary.domain.entries.derived_forms import DerivedForms

from vocabulary.domain.entries.definition import Definition
from vocabulary.domain.entries.idiom import Idiom
from vocabulary.app.word.file import WordFile

from vocabulary.utils import config

import copy
import os
import json


# TODO: refactor & test
class DefinitionList:
    def __init__(self, definitions: list):
        self._definitions = definitions

    def rename_tags(self, what: str, old_parent: str, new_parent: str) -> list:
        if self._definitions is None:
            return []

        new_definitions = [definition.rename_tags(what, old_parent, new_parent) for definition in self._definitions]
        return new_definitions


# TODO: refactor & test
class Word:
    def __init__(self, root_word: str, metadata: Metadata=None, derived_forms: DerivedForms=None,
                 definitions: list=None, idioms: list=None):
        self.root_word = root_word
        self.metadata = metadata
        self.derived_forms = derived_forms
        self.definitions = definitions
        self.idioms = idioms

        if self.definitions is None:
            self.definitions = []

        if self.idioms is None:
            self.idioms = []

    def __eq__(self, other):
        return other is not None and self.__dict__ == other.__dict__

    def __str__(self):
        return str(self.__dict__)

    @property
    def word_name(self):
        return self.root_word

    def _to_json(self):
        json_object = {
            "root_word": self.word_name,
            "metadata": copy.deepcopy(vars(self.metadata)),
            "derived_forms": copy.deepcopy(vars(self.derived_forms)),
            "definitions": [copy.deepcopy(vars(x)) for x in self.definitions],
            "idioms": [copy.deepcopy(x.__dict__) for x in self.idioms]
        }

        return json_object

    def _save_json(self, json_object):
        file_name = self.word_name + ".word"
        full_name = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        with open(full_name, "w", encoding="utf-8") as f:
            json.dump(json_object, f, indent=4, sort_keys=True, ensure_ascii=False)

    def save(self):
        json_object = self._to_json()
        self._save_json(json_object)

    @staticmethod
    def _from_json(json_object: dict):
        return Word(
            root_word=json_object["root_word"],
            metadata=Metadata(**json_object["metadata"]),
            derived_forms=DerivedForms(**json_object["derived_forms"]),
            definitions=[Definition(**item) for item in json_object.get("definitions", [])],
            idioms=[Idiom(**item) for item in json_object.get("idioms", [])]
        )

    @staticmethod
    def compute_path(word_name):
        file_name = word_name + ".word"
        file_path = os.path.join(config.OUTPUT_JSON_DIR, file_name)

        return file_path

    @staticmethod
    def load(word_name: str):
        file_path = Word.compute_path(word_name)

        json_object = WordFile(file_path).read()

        return Word._from_json(json_object)

    def rename_tags(self, what: str, old_name: str, new_name: str):
        new_word = copy.deepcopy(self)

        definition_list = DefinitionList(self.definitions)
        idiom_list = DefinitionList(self.idioms)

        new_word.definitions = definition_list.rename_tags(what, old_name, new_name)
        new_word.idioms = idiom_list.rename_tags(what, old_name, new_name)
