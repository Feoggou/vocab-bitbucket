

class Application:
    def interpret(self):
        raise NotImplementedError()

    def execute(self):
        raise NotImplementedError()

    def display(self):
        raise NotImplementedError()

    def process(self, input_text: str):
        cmd_object = self.interpret(input_text)
        text_result =self.execute(cmd_object)
        self.display(text_result)
