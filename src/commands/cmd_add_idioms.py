from src.word_updater import WordIdiomsUpdater


class AddIdiomsCommand:
    def __init__(self, root_word):
        self.root_word = root_word
        self.updater = WordIdiomsUpdater(root_word)

    def execute(self):
        self.updater.execute()
