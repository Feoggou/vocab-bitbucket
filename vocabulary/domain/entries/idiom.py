from dataclasses import dataclass, asdict

from vocabulary.domain.entries.reader.not_empty_item import NotEmptyItemReader

from ..entries.definition import Definition, DefinitionReader


@dataclass
class Idiom(Definition):
    expression: str


class IdiomReader:
    @staticmethod
    def read() -> Idiom:
        # TODO: Idiom should take a Definition as argument
        definition = DefinitionReader.read()
        kwargs = asdict(definition)
        return Idiom(
            expression=NotEmptyItemReader("Expression").read(),
            **kwargs,
        )
