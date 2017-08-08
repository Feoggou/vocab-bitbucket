import os
import json
import copy

from src import config
from src.command import Command
from src.structure_reader import StructureReader
from src.word_info import WordInfo
from src.word_forms import WordForms
from src.word_saver import WordSaver

from src.word import Word


class AddCommand(Command):
    def __init__(self, root_word: str):
        self.root_word = root_word

    def _read_details(self, word):
        raise NotImplementedError()

    def read_details(self):
        word = Word(self.root_word)

        word.word_info = StructureReader(WordInfo).read()
        self._read_details(word)

        print("Word Forms...")
        word.word_forms = StructureReader(WordForms).read()

        return word

    def _build_json_for_specific_item(self, json_object: dict, word: Word):
        raise NotImplementedError()

    def save_json(self, word: Word):
        # TODO: I want to save root_word in the json file also
        saver = WordSaver()
        saver.save(word)

    def execute(self):
        word = self.read_details()
        self.save_json(word)

        return word
