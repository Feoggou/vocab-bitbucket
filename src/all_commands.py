from src.cmd_new_def import NewDefCommand
from src.cmd_new_idiom import NewIdiomCommand
from src.cmd_add_def import AddDefCommand
from src.cmd_add_idioms import AddIdiomsCommand

from src.cmd_add_categ import AddCategCommand
from src.cmd_add_similar import AddSimilarCommand
from src.cmd_add_applies import AddAppliesCommand

from src.cmd_show_categ import ShowCategCommand
from src.cmd_show_similar import ShowSimilarCommand
from src.cmd_show_applies import ShowAppliesCommand

from src.cmd_display import DisplayCommand
from src.cmd_help import HelpCommand


ALL_COMMANDS = {
    "new def": NewDefCommand,
    "new idiom": NewIdiomCommand,
    "add def": AddDefCommand,
    "add idiom": AddIdiomsCommand,
    "add categ": AddCategCommand,
    "add similar": AddSimilarCommand,
    "add applies": AddAppliesCommand,
    "show categ": ShowCategCommand,
    "show similar": ShowSimilarCommand,
    "show applies": ShowAppliesCommand,
    "display": DisplayCommand,
    "help": HelpCommand
}
