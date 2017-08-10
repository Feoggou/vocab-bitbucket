from src.command import Command

from src.all_commands import ALL_COMMANDS
from src.word_displayer import WordDisplayer
from src.word import Word


class Application:
    def interpret(self, input_text: str):
        cmd_name = input_text.split(":")[0].strip()
        word_name = input_text.split(":")[1].strip()

        return ALL_COMMANDS[cmd_name](word_name) if len(word_name) else ALL_COMMANDS[cmd_name]()

    def execute(self, cmd_object: Command):
        return cmd_object.execute()

    def display(self, word: Word):
        displayer = WordDisplayer(word)
        displayer()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        word = self.execute(cmd_object)

        if word is not None:
            self.display(word)
