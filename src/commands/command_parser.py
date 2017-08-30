import re


from src.commands.command import Command

from src.commands.cmd_new_bare import NewBareCommand
from src.commands.cmd_add_def import AddDefCommand
from src.commands.cmd_add_idioms import AddIdiomsCommand

from src.commands.cmd_add_categ import AddCategCommand
from src.commands.cmd_add_similar import AddSimilarCommand
from src.commands.cmd_add_applies import AddAppliesCommand

from src.commands.cmd_search import SearchCommand

from src.commands.cmd_show_categ import ShowCategCommand
from src.commands.cmd_show_similar import ShowSimilarCommand
from src.commands.cmd_show_applies import ShowAppliesCommand

from src.commands.cmd_display import DisplayCommand
from src.commands.cmd_help import HelpCommand
from src.commands.cmd_quit import QuitCommand

from src.errors import CommandNotFoundError, BadlyFormattedCommand


class LineParser:
    def __init__(self, line: str):
        self._items = line.split(":")

    def have_too_many_colons(self) -> bool:
        return len(self._items) > 2

    def _have_item_object(self) -> bool:
        return len(self._items) > 1

    def _get_item(self, index: int):
        return self._items[index].strip()

    def get_command_name(self) -> str:
        parser = CommandWithOptionsParser(self._items[0])
        parser.parse()

        return parser.command

    def get_options(self):
        parser = CommandWithOptionsParser(self._items[0])
        parser.parse()

        return parser.options

    def get_object_name(self) -> str:
        if self._have_item_object():
            return self._get_item(1)

        return ""


class CommandWithOptionsParser:
    def __init__(self, line: str):
        self.line = line
        self._options = None
        self._command = None

    @staticmethod
    def _have_option_in(text: str):
        return "=" in text

    def _parse_command(self):
        if not self._have_option_in(self.line):
            return self.line

        items = self.line.split(" ")
        cmd = ""

        for item in items:
            if self._have_option_in(item):
                break

            cmd += item

        return cmd

    @staticmethod
    def index_of_next_option(text: str):
        m = re.search(r'[ "]', text)
        assert m is not None

        idx = m.start()
        if text[idx] == " ":
            return idx

        if '"' not in text[idx+1:]:
            # todo
            raise LookupError()

        opening_quotes = text.index('"')
        ending_quotes = text.index('"', opening_quotes + 1)

        return ending_quotes + 1

    @staticmethod
    def next_option(options_text: str):
        text = options_text

        while len(text):
            if " " not in text:
                yield text
                return
            else:
                idx = CommandWithOptionsParser.index_of_next_option(text)
                yield text[:idx]
                text = text[idx+1:]

    def _parse_options(self, options_text: str):
        options_text = options_text.strip()

        if len(options_text) == 0:
            return None

        opts = {}

        for option in self.next_option(options_text):
            pair = option.split("=")
            key = pair[0]
            value = pair[1]

            if len(key) == 0 or len(value) == 0:
                raise BadlyFormattedCommand()

            value = value.replace('"', '')
            opts.update({key: value})

        if len(opts) == 0:
            opts = None

        return opts

    def parse(self):
        self._options = {}

        self._command = self._parse_command()
        if len(self._command) == 0:
            raise BadlyFormattedCommand()

        options_text = self.line[len(self._command):]
        self._options = self._parse_options(options_text)

    @property
    def command(self) -> str:
        return self._command

    @property
    def options(self) -> dict:
        return self._options


class CommandParser:

    def parse(self, text_line: str) -> Command:
        COMMAND_MAP = {
            "add": NewBareCommand,
            "add def": AddDefCommand,
            "add idiom": AddIdiomsCommand,
            "add categ": AddCategCommand,
            "add similar": AddSimilarCommand,
            "add applies": AddAppliesCommand,
            "search": SearchCommand,
            "show categ": ShowCategCommand,
            "show similar": ShowSimilarCommand,
            "show applies": ShowAppliesCommand,
            "display": DisplayCommand,
            "help": HelpCommand,
            "quit": QuitCommand,
        }

        line = LineParser(text_line)

        if line.have_too_many_colons():
            raise BadlyFormattedCommand(msg="Too many colons")

        cmd_name = line.get_command_name()
        obj = line.get_object_name()
        options = line.get_options()

        if cmd_name not in COMMAND_MAP.keys():
            raise CommandNotFoundError(cmd_name)

        # TODO: what if we don't provide an object to a command that requires one, or inverse?
        if len(obj):
            if options is not None:
                cmd = COMMAND_MAP[cmd_name](obj, options)
            else:
                cmd = COMMAND_MAP[cmd_name](obj)
        else:
            cmd = COMMAND_MAP[cmd_name]()

        return cmd
