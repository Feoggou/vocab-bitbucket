from .command import Command

from vocabulary.app.tag.show_styles import ShowStyles


class ShowStylesCommand(Command):
    def execute(self):
        show = ShowStyles()
        return show.do()
