from src.command import Command
from src.cmd_new_def import AddDefCommand
from src.cmd_new_idiom import AddIdiomCommand
from src.cmd_update_def import UpdateDefCommand
from src.cmd_update_idioms import UpdateIdiomsCommand
from src.cmd_display import DisplayCommand

from src.word_displayer import WordDisplayer
from src.word import Word


class Application:
    def interpret(self, input_text: str):
        cmd_name = input_text.split(":")[0].strip()
        word_name = input_text.split(":")[1].strip()

        # TODO: Rename "add" -> "new" and "update" -> "add"
        switch = {
            "add def": AddDefCommand,
            "add idiom": AddIdiomCommand,
            "update def": UpdateDefCommand,
            "update idiom": UpdateIdiomsCommand,
            "display": DisplayCommand
        }

        return switch[cmd_name](word_name) if len(word_name) else switch[cmd_name]()

    def execute(self, cmd_object: Command):
        return cmd_object.execute()

    def display(self, word: Word):
        displayer = WordDisplayer(word)
        displayer()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        word = self.execute(cmd_object)
        self.display(word)
