from src.word_info import WordInfo


class WordReader:
    @staticmethod
    def read_input(prompt: str):
        return input(prompt)

    def read(self):
        word_info = WordInfo()

        for attr in word_info.__dict__.keys():
            self.read_attribute(word_info, attr)

        return word_info

    def read_attribute(self, word_info: WordInfo, attr: str):
        prompt_msg = word_info.get_prompt_msg(attr)
        value = self.read_input(prompt_msg)
        setattr(word_info, attr, value)
