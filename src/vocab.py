#!/usr/bin/python3

import sys
import os

from src import config
from src.application import Application
from src.word_not_found import WordNotFoundError
from src.invalid_command import InvalidCommandError

sys.path.append(config.PROJECT_PATH)

############

if not os.path.exists(config.OUTPUT_JSON_DIR):
    os.mkdir(config.OUTPUT_JSON_DIR)

input_text = input("vocab> ")
app = Application()

try:
    app.process(input_text)
except WordNotFoundError as e:
    print("Sorry, word '{}' was not found. You should add it.".format(e.word_name))
except InvalidCommandError as e:
    print("Unknown command: '{}'.".format(e.cmd_name))

