from src.word_data import WordData


class Command:
    def execute(self) -> WordData:
        raise NotImplementedError()
