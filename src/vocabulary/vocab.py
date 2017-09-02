#!/usr/bin/python3

import sys
import os

from vocabulary import config
from vocabulary.application import Application
from vocabulary.errors import *

sys.path.append(config.PROJECT_PATH)

############

if not os.path.exists(config.OUTPUT_JSON_DIR):
    os.mkdir(config.OUTPUT_JSON_DIR)

app = Application()

try:
    while True:
        try:
            input_text = input("vocab> ")
            app.process(input_text)
        except WordNotFoundError as e:
            print("Sorry, word '{}' was not found. You should add it.".format(e.word_name))
        except CommandNotFoundError as e:
            print("Unknown command: '{}'.".format(e.cmd_name))

except QuitException:
    print("\nBye-bye!")

