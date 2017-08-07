from src.word_data import Word


class Command:
    def execute(self) -> Word:
        raise NotImplementedError()
