import re

from vocabulary.utils.errors import *


# TODO: REVIEW
class CommandWithOptionsParser:
    """
    Responsibility: Given an input line, extract attributes: command name & options
    """

    def __init__(self, line: str):
        self._line = line
        self._options = None
        self._command = None

    def parse(self):
        self._options = {}

        self._command = self._parse_command()
        if len(self._command) == 0:
            raise BadlyFormattedCommand()

        options_text = self._line_without_command_name()
        self._options = self._parse_options(options_text)

    @property
    def command(self) -> str:
        return self._command

    @property
    def options(self) -> dict:
        return self._options

    def _line_without_command_name(self):
        return self._line[len(self._command):]

    @staticmethod
    def _have_option_in(item: str):
        return "=" in item

    def _parse_command(self) -> str:
        if not self._have_option_in(self._line):
            return self._line

        items = self._line.split(" ")
        cmd = ""

        for item in items:
            if self._have_option_in(item):
                break

            cmd += item

        return cmd

    @staticmethod
    def _index_of_next_option(text: str) -> int:
        m = re.search(r'[ "]', text)
        assert m is not None

        idx = m.start()
        if text[idx] == " ":
            return idx

        if '"' not in text[idx + 1:]:
            # todo
            raise LookupError()

        opening_quotes = text.index('"')
        ending_quotes = text.index('"', opening_quotes + 1)

        return ending_quotes + 1

    @staticmethod
    def _next_option(options_text: str) -> str:
        text = options_text

        while len(text):
            if " " not in text:
                yield text
                return
            else:
                idx = CommandWithOptionsParser._index_of_next_option(text)
                yield text[:idx]
                text = text[idx + 1:]

    def _parse_options(self, options_text: str) -> [dict, None]:
        options_text = options_text.strip()

        if len(options_text) == 0:
            return None

        opts = {}

        for option in self._next_option(options_text):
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
