from src.word_info import WordInfo


class WordReader:
    @staticmethod
    def read_input(prompt: str):
        return input(prompt)

    def read(self):
        word_info = WordInfo()

        self.read_attribute(word_info, "word", "Word name: ")
        self.read_attribute(word_info, "origin", "Origin: ")
        self.read_attribute(word_info, "frequency ", "Frequency: ")
        self.read_attribute(word_info, "groups", "Adding definition group... ")
        self.read_attribute(word_info, "idioms", "Adding idioms... ")

        return word_info

    def read_attribute(self, word_info: WordInfo, attr: str, prompt_msg: str):
        value = self.read_input(prompt_msg)
        setattr(word_info, attr, value)
