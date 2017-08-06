from src.command import Command
from src.cmd_add_def import AddDefCommand
from src.cmd_add_idiom import AddIdiomCommand
from src.cmd_update_def import UpdateDefCommand
from src.cmd_display import DisplayCommand

from src.word_displayer import WordDisplayer
from src.word_data import WordData


class Application:
    def interpret(self, input_text: str):
        cmd_name = input_text.split(":")[0].strip()
        cmd_arg = input_text.split(":")[1].strip()

        switch = {
            "add def": AddDefCommand,
            "add idiom": AddIdiomCommand,
            "update def": UpdateDefCommand,
            "display": DisplayCommand
        }

        return switch[cmd_name](cmd_arg) if len(cmd_arg) else switch[cmd_name]()

    def execute(self, cmd_object: Command):
        return cmd_object.execute()

    def display(self, word_data: WordData):
        displayer = WordDisplayer(word_data)
        displayer()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        word_data = self.execute(cmd_object)
        self.display(word_data)
