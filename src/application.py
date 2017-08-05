from src.command import Command
from src.cmd_add import AddCommand
from src.cmd_display import DisplayCommand

from src.word_displayer import WordDisplayer


class Application:
    def interpret(self, input_text: str):
        cmd_name = input_text.split(":")[0].strip()
        cmd_arg = input_text.split(":")[1].strip()

        switch = {
            "add": AddCommand,
            "display": DisplayCommand
        }

        return switch[cmd_name](cmd_arg) if len(cmd_arg) else switch[cmd_name]()

    def execute(self, cmd_object: Command):
        return cmd_object.execute()

    def display(self, text_result):
        displayer = WordDisplayer(text_result)
        displayer()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        text_result = self.execute(cmd_object)
        self.display(text_result)
