from vocabulary.commands.command import Command

from vocabulary.tag.show_subjects import ShowSubjects


class ShowSubjectsCommand(Command):
    def execute(self):
        show = ShowSubjects()
        return show.do()
