from ..commands.command import Command

COMMAND_HELP = {
            "new def": "Creates a new dictionary file, named by the root word, where it writes one definition.\n"
                       "\t\t\tNOTE: It assumes the file does not already exist.",
            "new idiom": "Creates a new dictionary file, named by the root word, where it writes one idiom.\n"
                         "\t\t\tNOTE: It assumes the file does not already exist.",
            "add def": "Adds one definition to an existing file, named by the root word",
            "add idiom": "Adds one idiom to an existing file, named by the root word",
            "add categ": "Appends a Category word in the category file. \n"
                         "\t\t\tCategory = e.g. Parent (or, architecture, medicine, etc.)",
            "add similar": "Appends a Similar word in the category file = e.g. Synonym",
            "add applies": "Appends an Applies To word in the category file",
            "show categ": "Show what Categories we have available\n"
                          "\t\t\tCategory = e.g. Parent (or, architecture, medicine, etc.)",
            "show similar": "Show what Similars we have available = e.g. Synonym",
            "show applies": "Show what Applies To-s we have available",
            "display": "Displays contents of a definitions file, as colored text",
            "list": "Lists all available words, or only words matching regex",
            "help": "Shows this help"
        }


class HelpCommand(Command):
    def execute(self):
        text_items = ["{:20}{}".format(cmd, COMMAND_HELP[cmd]) for cmd in COMMAND_HELP.keys()]

        print("\n".join(text_items) + "\n")

        return None
