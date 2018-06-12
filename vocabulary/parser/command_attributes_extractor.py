from vocabulary.parser.command_with_options_parser import CommandWithOptionsParser


class CommandAttributesExtractor:
    """
    Class Kind: UseCase

    Responsibility: Extract components of a command (name, options, etc) from an input line
    """

    def __init__(self, line: str):
        self._items = line.split(":")

    def line_has_too_many_colons(self) -> bool:
        return len(self._items) > 2

    @property
    def command_name(self) -> str:
        parser = CommandWithOptionsParser(self._items[0])
        parser.parse()

        return parser.command

    @property
    def options(self):
        parser = CommandWithOptionsParser(self._items[0])
        parser.parse()

        return {} if parser.options is None else parser.options

    @property
    def target_name(self) -> str:
        if self._have_item_target():
            return self._get_item(1)

        return ""

    def _have_item_target(self) -> bool:
        return len(self._items) > 1

    def _get_item(self, index: int):
        return self._items[index].strip()
