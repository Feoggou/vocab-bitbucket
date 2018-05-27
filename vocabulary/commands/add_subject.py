from vocabulary.commands.command import Command

from vocabulary.tag.add_subject_tag import AddSubjectTag


class AddSubjectCommand(Command):
    def __init__(self, target: str, opts: dict=None):
        Command.__init__(self, target, opts)

    def execute(self):
        adder = AddSubjectTag(tag=self.target)

        adder.do()

        return None
