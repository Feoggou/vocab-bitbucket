from .word import Word
from .word_loader import WordLoader
from .word_saver import WordSaver

from ..groups.def_group import DefGroup
from ..groups.idiom_group import IdiomGroup

from ..reader.structure_reader import StructureReader


class WordUpdater:
    def __init__(self, name):
        self._word_name = name

    def _create_group(self):
        raise NotImplementedError()

    def _load_word(self) -> Word:
        return WordLoader().load(self._word_name)

    def _save_word(self, word: Word):
        WordSaver().save(word)

    def _update_word(self, word: Word, group):
        raise NotImplementedError()

    def execute(self):
        word = self._load_word()
        group = self._create_group()

        self._update_word(word, group)
        self._save_word(word)

        return word


class WordDefUpdater(WordUpdater):
    def __init__(self, name):
        WordUpdater.__init__(self, name)

    def _create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def _update_word(self, word: Word, group):
        if word.def_groups is None:
            word.def_groups = [group]
        else:
            word.def_groups.append(group)


class WordIdiomsUpdater(WordUpdater):
    def __init__(self, name):
        WordUpdater.__init__(self, name)

    def _create_group(self) -> IdiomGroup:
        print("Adding Idiom group...")

        return StructureReader(IdiomGroup).read()

    def _update_word(self, word: Word, group):
        if word.idiom_groups is None:
            word.idiom_groups = [group]
        else:
            word.idiom_groups.append(group)