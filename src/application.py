from src.command import Command
from src.cmd_add import AddCommand


class Application:
    def interpret(self, input_text: str):
        # TODO: We currently ignore input_text because we have only one command ATM
        return AddCommand()

    def execute(self, cmd_object: Command):
        # TODO: must return result or smth
        cmd_object.execute()

    def display(self, text_result):
        raise NotImplementedError()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        text_result = self.execute(cmd_object)
        self.display(text_result)
