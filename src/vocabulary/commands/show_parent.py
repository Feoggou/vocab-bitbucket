from vocabulary.command import Command

from vocabulary.tag.show_parent import ShowParent


class ShowParentCommand(Command):
    def execute(self):
        show = ShowParent()
        return show.do()
