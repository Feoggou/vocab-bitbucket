from src.command import Command


class AddCommand(Command):
    def read_details(self):
        raise NotImplementedError()

    def save_json(self, details):
        raise NotImplementedError()

    def execute(self):
        details = self.read_details()
        self.save_json(details)

        return details
