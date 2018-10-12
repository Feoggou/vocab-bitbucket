from .command import Command

from vocabulary.app.tag.show_objects import ShowObjects


class ShowObjectsCommand(Command):
    def execute(self):
        show = ShowObjects()
        return show.do()
