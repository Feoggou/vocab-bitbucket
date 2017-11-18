from .word import Word
from .loader import WordLoader
from .saver import WordSaver

from vocabulary.entries.definition import Definition
from ..entries.idiom import Idiom

from vocabulary.utilities import Printer


class WordUpdater:
    def __init__(self, name):
        self._word_name = name

    def _create_entry(self):
        raise NotImplementedError()

    def _load_word(self) -> Word:
        return WordLoader().load(self._word_name)

    def _save_word(self, word: Word):
        WordSaver().save(word)

    def _update_word(self, word: Word, entry):
        raise NotImplementedError()

    def execute(self):
        word = self._load_word()
        entry = self._create_entry()

        self._update_word(word, entry)
        self._save_word(word)

        return word


class DefinitionUpdater(WordUpdater):
    def __init__(self, name):
        WordUpdater.__init__(self, name)

    def _create_entry(self) -> Definition:
        Printer.output_message("Adding Definition...")
        return Definition.read()

    def _update_word(self, word: Word, entry):
        if word.definitions is None:
            word.definitions = [entry]
        else:
            word.definitions.append(entry)


class IdiomUpdater(WordUpdater):
    def __init__(self, name):
        WordUpdater.__init__(self, name)

    def _create_entry(self) -> Idiom:
        Printer.output_message("Adding Idiom...")

        return Idiom.read()

    def _update_word(self, word: Word, entry):
        if word.idioms is None:
            word.idioms = [entry]
        else:
            word.idioms.append(entry)