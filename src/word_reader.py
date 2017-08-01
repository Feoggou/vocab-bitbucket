from src.word_info import WordInfo


class WordReader:
    @staticmethod
    def read_input(prompt: str):
        return input(prompt)

    def read(self):
        word_info = WordInfo()

        self.read_attribute(word_info, "word")
        self.read_attribute(word_info, "origin")
        self.read_attribute(word_info, "frequency ")
        self.read_attribute(word_info, "groups")
        self.read_attribute(word_info, "idioms")

        return word_info

    def read_attribute(self, word_info: WordInfo, attr: str):
        prompt_msg = word_info.get_prompt_msg(attr)
        value = self.read_input(prompt_msg)
        setattr(word_info, attr, value)
