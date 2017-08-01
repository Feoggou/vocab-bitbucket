from src.word_info import WordInfo


class WordReader:
    @staticmethod
    def read_input(prompt: str):
        return input(prompt)

    def read(self):
        word_info = WordInfo()

        word_info.word = self.read_input("Word name: ")
        word_info.origin = self.read_input("Origin: ")
        word_info.frequency = self.read_input("Frequency")
        word_info.groups = self.read_input("Adding definition group... ")
        word_info.idioms = self.read_input("Adding idioms: ")

        return word_info
