from src.word_updater import WordDefUpdater


class AddDefCommand:
    def __init__(self, root_word):
        self.root_word = root_word
        self.updater = WordDefUpdater(root_word)

    def execute(self):
        self.updater.execute()
