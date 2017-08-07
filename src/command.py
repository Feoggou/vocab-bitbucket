from src.word import Word


class Command:
    def execute(self) -> Word:
        raise NotImplementedError()
