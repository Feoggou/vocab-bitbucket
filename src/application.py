from src.command import Command
from src.cmd_add import AddCommand


class Application:
    def interpret(self, input_text: str):
        return AddCommand()

    def execute(self, cmd_object: Command):
        raise NotImplementedError()

    def display(self, text_result):
        raise NotImplementedError()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        text_result =self.execute(cmd_object)
        self.display(text_result)
