from vocabulary.commands.command import Command

from vocabulary.tag.show_domains import ShowDomains


class ShowDomainsCommand(Command):
    def execute(self):
        show = ShowDomains()
        return show.do()
