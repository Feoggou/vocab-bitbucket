from .command import Command

from vocabulary.app.tag.show_subjects import ShowSubjects


class ShowSubjectsCommand(Command):
    def execute(self):
        show = ShowSubjects()
        return show.do()
