from src.word import Word
from src.word_loader import WordLoader
from src.word_saver import WordSaver

from src.groups.def_group import DefGroup
from src.groups.idiom_group import IdiomGroup
from src.reader.structure_reader import StructureReader


class WordUpdater:
    def __init__(self, root_word):
        self.root_word = root_word

    def create_group(self):
        raise NotImplementedError()

    def load_word(self) -> Word:
        return WordLoader().load(self.root_word)

    def save_word(self, word: Word):
        WordSaver().save(word)

    def update_word(self, word: Word, group):
        raise NotImplementedError()

    def execute(self):
        word = self.load_word()
        group = self.create_group()

        self.update_word(word, group)
        self.save_word(word)

        return word


class WordDefUpdater(WordUpdater):
    def __init__(self, root_word):
        WordUpdater.__init__(self, root_word)

    def create_group(self) -> DefGroup:
        print("Adding Definition group...")

        return StructureReader(DefGroup).read()

    def update_word(self, word: Word, group):
        if word.def_groups is None:
            word.def_groups = [group]
        else:
            word.def_groups.append(group)


class WordIdiomsUpdater(WordUpdater):
    def __init__(self, root_word):
        WordUpdater.__init__(self, root_word)

    def create_group(self) -> IdiomGroup:
        print("Adding Idiom group...")

        return StructureReader(IdiomGroup).read()

    def update_word(self, word: Word, group):
        if word.idiom_groups is None:
            word.idiom_groups = [group]
        else:
            word.idiom_groups.append(group)