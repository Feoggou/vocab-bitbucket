from .command import Command

from vocabulary.app.tag.show_domains import ShowDomains


class ShowDomainsCommand(Command):
    def execute(self):
        show = ShowDomains()
        return show.do()
