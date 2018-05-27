from vocabulary.commands.command import Command

from vocabulary.tag.show_parents import ShowParent


class ShowParentCommand(Command):
    def execute(self):
        show = ShowParent()
        return show.do()
