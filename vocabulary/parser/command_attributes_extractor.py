import re

from vocabulary.utils.errors import *


class CommandAttributesExtractor:
    """
    Class Kind: UseCase

    Responsibility: Extract components of a command (name, options, etc) from an input line

    A command has the following format:
        command name {option1=value option2=value2 ...}: target
    """

    def __init__(self, line: str):
        self._line = line
        self._items = line.split(":")
        self._command = None
        self._options = None

    def _line_has_too_many_colons(self) -> bool:
        return len(self._items) > 2

    def parse(self):
        if self._line_has_too_many_colons():
            raise BadlyFormattedCommand(msg="Too many colons")

        self._options = {}
        command_with_options = self._command_with_options()

        self._command = self._parse_command(command_with_options)
        if len(self._command) == 0:
            raise BadlyFormattedCommand()

        options_text = self._line_without_command_name(command_with_options)
        self._options = self._parse_options(options_text)

    @property
    def command(self) -> str:
        return self._command

    @property
    def options(self):
        return {} if self._options is None else self._options

    @property
    def target_name(self) -> str:
        if self._have_item_target():
            return self._get_item(1)

        return ""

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

    @staticmethod
    def _next_option(options_text: str) -> str:
        text = options_text

        while len(text):
            if " " not in text:
                yield text
                return
            else:
                idx = CommandAttributesExtractor._index_of_next_option(text)
                yield text[:idx]
                text = text[idx + 1:]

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

    def _line_without_command_name(self, text: str):
        return text[len(self._command):]

    def _parse_command(self, text: str) -> str:
        if not self._have_option_in(text):
            return text

        items = text.split(" ")
        cmd = ""

        for item in items:
            if self._have_option_in(item):
                break

            cmd += item

        return cmd

    @staticmethod
    def _have_option_in(item: str):
        return "=" in item

    def _command_with_options(self):
        # the first item is always the command (potentially with options)
        return self._items[0]

    def _have_item_target(self) -> bool:
        return len(self._items) > 1

    def _get_item(self, index: int):
        return self._items[index].strip()
